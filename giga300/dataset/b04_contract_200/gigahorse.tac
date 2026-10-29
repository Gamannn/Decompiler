// ---- Gigahorse recovered facts ----
// Contract: b04_contract_200
// Public functions (23):
//   BuyToken(address,uint256,string)  [0x321de1d4]
//   DestroyToken(uint256)  [0x5daf8a71]
//   FoundationTransfer(address,uint256,uint256)  [0x730a322]
//   IsOwner(address)  [0xdd0860a8]
//   IsTradeable()  [0x8aa99826]
//   LockAccount(address)  [0x2e42b012]
//   MintToken(uint256)  [0x5297781]
//   SetTradeable(bool)  [0x8e3bd6fa]
//   Terminate()  [0x9445eb3a]
//   TransferOwner(address)  [0x858ac4d8]
//   UnlockAccount(address)  [0xb9c97a44]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   fallback()  [0x00000000]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (6 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x0, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x0_20_20]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (9):
//   BuyToken(address,uint256,string) guarded by stor0x0_0_19 [owner/access-guarded]
//   DestroyToken(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   LockAccount(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   MintToken(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   SetTradeable(bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   Terminate() guarded by stor0x0_0_19 [owner/access-guarded]
//   TransferOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   UnlockAccount(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   decreaseApproval(address,uint256) guarded by 0x3
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x41b52]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x33552: v33552(0x41b52) = CONST 
    0x33572: JUMPI v33552(0x41b52), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x42552]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x5297781) = CONST 
    0x3b: v3b = EQ v34, v35(0x5297781)
    0x33f52: v33f52(0x42552) = CONST 
    0x33f72: JUMPI v33f52(0x42552), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x42f52]
    =================================
    0x41: v41(0x6fdde03) = CONST 
    0x46: v46 = EQ v41(0x6fdde03), v34
    0x34952: v34952(0x42f52) = CONST 
    0x34972: JUMPI v34952(0x42f52), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x43952]
    =================================
    0x4c: v4c(0x730a322) = CONST 
    0x51: v51 = EQ v4c(0x730a322), v34
    0x35352: v35352(0x43952) = CONST 
    0x35372: JUMPI v35352(0x43952), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x44352]
    =================================
    0x57: v57(0x95ea7b3) = CONST 
    0x5c: v5c = EQ v57(0x95ea7b3), v34
    0x35d52: v35d52(0x44352) = CONST 
    0x35d72: JUMPI v35d52(0x44352), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x44d52]
    =================================
    0x62: v62(0x18160ddd) = CONST 
    0x67: v67 = EQ v62(0x18160ddd), v34
    0x36752: v36752(0x44d52) = CONST 
    0x36772: JUMPI v36752(0x44d52), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x45752]
    =================================
    0x6d: v6d(0x23b872dd) = CONST 
    0x72: v72 = EQ v6d(0x23b872dd), v34
    0x37152: v37152(0x45752) = CONST 
    0x37172: JUMPI v37152(0x45752), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x46152]
    =================================
    0x78: v78(0x2e42b012) = CONST 
    0x7d: v7d = EQ v78(0x2e42b012), v34
    0x37b52: v37b52(0x46152) = CONST 
    0x37b72: JUMPI v37b52(0x46152), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x46b52]
    =================================
    0x83: v83(0x313ce567) = CONST 
    0x88: v88 = EQ v83(0x313ce567), v34
    0x38552: v38552(0x46b52) = CONST 
    0x38572: JUMPI v38552(0x46b52), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x47552]
    =================================
    0x8e: v8e(0x321de1d4) = CONST 
    0x93: v93 = EQ v8e(0x321de1d4), v34
    0x38f52: v38f52(0x47552) = CONST 
    0x38f72: JUMPI v38f52(0x47552), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x47f52]
    =================================
    0x99: v99(0x5daf8a71) = CONST 
    0x9e: v9e = EQ v99(0x5daf8a71), v34
    0x39952: v39952(0x47f52) = CONST 
    0x39972: JUMPI v39952(0x47f52), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x48952]
    =================================
    0xa4: va4(0x66188463) = CONST 
    0xa9: va9 = EQ va4(0x66188463), v34
    0x3a352: v3a352(0x48952) = CONST 
    0x3a372: JUMPI v3a352(0x48952), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x49352]
    =================================
    0xaf: vaf(0x70a08231) = CONST 
    0xb4: vb4 = EQ vaf(0x70a08231), v34
    0x3ad52: v3ad52(0x49352) = CONST 
    0x3ad72: JUMPI v3ad52(0x49352), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x49d52]
    =================================
    0xba: vba(0x858ac4d8) = CONST 
    0xbf: vbf = EQ vba(0x858ac4d8), v34
    0x3b752: v3b752(0x49d52) = CONST 
    0x3b772: JUMPI v3b752(0x49d52), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x4a752]
    =================================
    0xc5: vc5(0x8aa99826) = CONST 
    0xca: vca = EQ vc5(0x8aa99826), v34
    0x3c152: v3c152(0x4a752) = CONST 
    0x3c172: JUMPI v3c152(0x4a752), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x4b152]
    =================================
    0xd0: vd0(0x8e3bd6fa) = CONST 
    0xd5: vd5 = EQ vd0(0x8e3bd6fa), v34
    0x3cb52: v3cb52(0x4b152) = CONST 
    0x3cb72: JUMPI v3cb52(0x4b152), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x4bb52]
    =================================
    0xdb: vdb(0x9445eb3a) = CONST 
    0xe0: ve0 = EQ vdb(0x9445eb3a), v34
    0x3d552: v3d552(0x4bb52) = CONST 
    0x3d572: JUMPI v3d552(0x4bb52), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x4c552]
    =================================
    0xe6: ve6(0x95d89b41) = CONST 
    0xeb: veb = EQ ve6(0x95d89b41), v34
    0x3df52: v3df52(0x4c552) = CONST 
    0x3df72: JUMPI v3df52(0x4c552), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x4cf52]
    =================================
    0xf1: vf1(0xa9059cbb) = CONST 
    0xf6: vf6 = EQ vf1(0xa9059cbb), v34
    0x3e952: v3e952(0x4cf52) = CONST 
    0x3e972: JUMPI v3e952(0x4cf52), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x4d952]
    =================================
    0xfc: vfc(0xb9c97a44) = CONST 
    0x101: v101 = EQ vfc(0xb9c97a44), v34
    0x3f352: v3f352(0x4d952) = CONST 
    0x3f372: JUMPI v3f352(0x4d952), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x4e352]
    =================================
    0x107: v107(0xd73dd623) = CONST 
    0x10c: v10c = EQ v107(0xd73dd623), v34
    0x3fd52: v3fd52(0x4e352) = CONST 
    0x3fd72: JUMPI v3fd52(0x4e352), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x4ed52]
    =================================
    0x112: v112(0xdd0860a8) = CONST 
    0x117: v117 = EQ v112(0xdd0860a8), v34
    0x40752: v40752(0x4ed52) = CONST 
    0x40772: JUMPI v40752(0x4ed52), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x41b52, 0x4f752]
    =================================
    0x11d: v11d(0xdd62ed3e) = CONST 
    0x122: v122 = EQ v11d(0xdd62ed3e), v34
    0x41152: v41152(0x4f752) = CONST 
    0x41172: JUMPI v41152(0x4f752), v122

    Begin block 0x41b52
    prev=[0x0, 0x11c], succ=[]
    =================================
    0x41b72: v41b72(0x127) = CONST 
    0x41b92: CALLPRIVATE v41b72(0x127)

    Begin block 0x4f752
    prev=[0x11c], succ=[]
    =================================
    0x4f772: v4f772(0x490) = CONST 
    0x4f792: CALLPRIVATE v4f772(0x490)

    Begin block 0x4ed52
    prev=[0x111], succ=[]
    =================================
    0x4ed72: v4ed72(0x471) = CONST 
    0x4ed92: CALLPRIVATE v4ed72(0x471)

    Begin block 0x4e352
    prev=[0x106], succ=[]
    =================================
    0x4e372: v4e372(0x44f) = CONST 
    0x4e392: CALLPRIVATE v4e372(0x44f)

    Begin block 0x4d952
    prev=[0xfb], succ=[]
    =================================
    0x4d972: v4d972(0x430) = CONST 
    0x4d992: CALLPRIVATE v4d972(0x430)

    Begin block 0x4cf52
    prev=[0xf0], succ=[]
    =================================
    0x4cf72: v4cf72(0x40e) = CONST 
    0x4cf92: CALLPRIVATE v4cf72(0x40e)

    Begin block 0x4c552
    prev=[0xe5], succ=[]
    =================================
    0x4c572: v4c572(0x3fb) = CONST 
    0x4c592: CALLPRIVATE v4c572(0x3fb)

    Begin block 0x4bb52
    prev=[0xda], succ=[]
    =================================
    0x4bb72: v4bb72(0x3e8) = CONST 
    0x4bb92: CALLPRIVATE v4bb72(0x3e8)

    Begin block 0x4b152
    prev=[0xcf], succ=[]
    =================================
    0x4b172: v4b172(0x3d0) = CONST 
    0x4b192: CALLPRIVATE v4b172(0x3d0)

    Begin block 0x4a752
    prev=[0xc4], succ=[]
    =================================
    0x4a772: v4a772(0x3bd) = CONST 
    0x4a792: CALLPRIVATE v4a772(0x3bd)

    Begin block 0x49d52
    prev=[0xb9], succ=[]
    =================================
    0x49d72: v49d72(0x39e) = CONST 
    0x49d92: CALLPRIVATE v49d72(0x39e)

    Begin block 0x49352
    prev=[0xae], succ=[]
    =================================
    0x49372: v49372(0x37f) = CONST 
    0x49392: CALLPRIVATE v49372(0x37f)

    Begin block 0x48952
    prev=[0xa3], succ=[]
    =================================
    0x48972: v48972(0x35d) = CONST 
    0x48992: CALLPRIVATE v48972(0x35d)

    Begin block 0x47f52
    prev=[0x98], succ=[]
    =================================
    0x47f72: v47f72(0x347) = CONST 
    0x47f92: CALLPRIVATE v47f72(0x347)

    Begin block 0x47552
    prev=[0x8d], succ=[]
    =================================
    0x47572: v47572(0x2e2) = CONST 
    0x47592: CALLPRIVATE v47572(0x2e2)

    Begin block 0x46b52
    prev=[0x82], succ=[]
    =================================
    0x46b72: v46b72(0x2cf) = CONST 
    0x46b92: CALLPRIVATE v46b72(0x2cf)

    Begin block 0x46152
    prev=[0x77], succ=[]
    =================================
    0x46172: v46172(0x2b0) = CONST 
    0x46192: CALLPRIVATE v46172(0x2b0)

    Begin block 0x45752
    prev=[0x6c], succ=[]
    =================================
    0x45772: v45772(0x288) = CONST 
    0x45792: CALLPRIVATE v45772(0x288)

    Begin block 0x44d52
    prev=[0x61], succ=[]
    =================================
    0x44d72: v44d72(0x263) = CONST 
    0x44d92: CALLPRIVATE v44d72(0x263)

    Begin block 0x44352
    prev=[0x56], succ=[]
    =================================
    0x44372: v44372(0x22d) = CONST 
    0x44392: CALLPRIVATE v44372(0x22d)

    Begin block 0x43952
    prev=[0x4b], succ=[]
    =================================
    0x43972: v43972(0x208) = CONST 
    0x43992: CALLPRIVATE v43972(0x208)

    Begin block 0x42f52
    prev=[0x40], succ=[]
    =================================
    0x42f72: v42f72(0x17e) = CONST 
    0x42f92: CALLPRIVATE v42f72(0x17e)

    Begin block 0x42552
    prev=[0xd], succ=[]
    =================================
    0x42572: v42572(0x166) = CONST 
    0x42592: CALLPRIVATE v42572(0x166)

}

function fallback()() public {
    Begin block 0x127
    prev=[], succ=[]
    =================================
    0x128: v128 = CALLER 
    0x129: v129(0x1) = CONST 
    0x12b: v12b(0xa0) = CONST 
    0x12d: v12d(0x2) = CONST 
    0x12f: v12f(0x10000000000000000000000000000000000000000) = EXP v12d(0x2), v12b(0xa0)
    0x130: v130(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12f(0x10000000000000000000000000000000000000000), v129(0x1)
    0x131: v131 = AND v130(0xffffffffffffffffffffffffffffffffffffffff), v128
    0x132: v132(0x52a6cdf67c40ce333b3d846e4e143db87f71dd7935612a4cafcf6ba76047ca1f) = CONST 
    0x153: v153 = CALLVALUE 
    0x154: v154(0x40) = CONST 
    0x156: v156 = MLOAD v154(0x40)
    0x159: MSTORE v156, v153
    0x15a: v15a(0x20) = CONST 
    0x15c: v15c = ADD v15a(0x20), v156
    0x15d: v15d(0x40) = CONST 
    0x15f: v15f = MLOAD v15d(0x40)
    0x162: v162 = SUB v15c, v15f
    0x164: LOG2 v15f, v162, v132(0x52a6cdf67c40ce333b3d846e4e143db87f71dd7935612a4cafcf6ba76047ca1f), v131
    0x165: STOP 

}

function MintToken(uint256)() public {
    Begin block 0x166
    prev=[], succ=[0x16d, 0x171]
    =================================
    0x167: v167 = CALLVALUE 
    0x168: v168 = ISZERO v167
    0x169: v169(0x171) = CONST 
    0x16c: JUMPI v169(0x171), v168

    Begin block 0x16d
    prev=[0x166], succ=[]
    =================================
    0x16d: v16d(0x0) = CONST 
    0x170: REVERT v16d(0x0), v16d(0x0)

    Begin block 0x171
    prev=[0x166], succ=[0x4b5]
    =================================
    0x172: v172(0x158a0) = CONST 
    0x175: v175(0x4) = CONST 
    0x177: v177 = CALLDATALOAD v175(0x4)
    0x178: v178(0x4b5) = CONST 
    0x17b: JUMP v178(0x4b5)

    Begin block 0x4b5
    prev=[0x171], succ=[0x4cc, 0x4d0]
    =================================
    0x4b6: v4b6(0x0) = CONST 
    0x4b8: v4b8 = SLOAD v4b6(0x0)
    0x4b9: v4b9 = CALLER 
    0x4ba: v4ba(0x1) = CONST 
    0x4bc: v4bc(0xa0) = CONST 
    0x4be: v4be(0x2) = CONST 
    0x4c0: v4c0(0x10000000000000000000000000000000000000000) = EXP v4be(0x2), v4bc(0xa0)
    0x4c1: v4c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c0(0x10000000000000000000000000000000000000000), v4ba(0x1)
    0x4c4: v4c4 = AND v4c1(0xffffffffffffffffffffffffffffffffffffffff), v4b9
    0x4c6: v4c6 = AND v4b8, v4c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c7: v4c7 = EQ v4c6, v4c4
    0x4c8: v4c8(0x4d0) = CONST 
    0x4cb: JUMPI v4c8(0x4d0), v4c7

    Begin block 0x4cc
    prev=[0x4b5], succ=[]
    =================================
    0x4cc: v4cc(0x0) = CONST 
    0x4cf: REVERT v4cc(0x0), v4cc(0x0)

    Begin block 0x4d0
    prev=[0x4b5], succ=[0x4f3, 0x4f7]
    =================================
    0x4d1: v4d1(0x1) = CONST 
    0x4d3: v4d3(0xa0) = CONST 
    0x4d5: v4d5(0x2) = CONST 
    0x4d7: v4d7(0x10000000000000000000000000000000000000000) = EXP v4d5(0x2), v4d3(0xa0)
    0x4d8: v4d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d7(0x10000000000000000000000000000000000000000), v4d1(0x1)
    0x4d9: v4d9 = ADDRESS 
    0x4da: v4da = AND v4d9, v4d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x4db: v4db(0x0) = CONST 
    0x4df: MSTORE v4db(0x0), v4da
    0x4e0: v4e0(0x2) = CONST 
    0x4e2: v4e2(0x20) = CONST 
    0x4e4: MSTORE v4e2(0x20), v4e0(0x2)
    0x4e5: v4e5(0x40) = CONST 
    0x4e8: v4e8 = SHA3 v4db(0x0), v4e5(0x40)
    0x4e9: v4e9 = SLOAD v4e8
    0x4ec: v4ec = ADD v4e9, v177
    0x4ed: v4ed = LT v4ec, v4e9
    0x4ee: v4ee = ISZERO v4ed
    0x4ef: v4ef(0x4f7) = CONST 
    0x4f2: JUMPI v4ef(0x4f7), v4ee

    Begin block 0x4f3
    prev=[0x4d0], succ=[]
    =================================
    0x4f3: v4f3(0x0) = CONST 
    0x4f6: REVERT v4f3(0x0), v4f3(0x0)

    Begin block 0x4f7
    prev=[0x4d0], succ=[0x158a0]
    =================================
    0x4f8: v4f8(0x1) = CONST 
    0x4fb: v4fb = SLOAD v4f8(0x1)
    0x4fd: v4fd = ADD v177, v4fb
    0x4ff: SSTORE v4f8(0x1), v4fd
    0x500: v500(0x1) = CONST 
    0x502: v502(0xa0) = CONST 
    0x504: v504(0x2) = CONST 
    0x506: v506(0x10000000000000000000000000000000000000000) = EXP v504(0x2), v502(0xa0)
    0x507: v507(0xffffffffffffffffffffffffffffffffffffffff) = SUB v506(0x10000000000000000000000000000000000000000), v500(0x1)
    0x508: v508 = ADDRESS 
    0x509: v509 = AND v508, v507(0xffffffffffffffffffffffffffffffffffffffff)
    0x50a: v50a(0x0) = CONST 
    0x50e: MSTORE v50a(0x0), v509
    0x50f: v50f(0x2) = CONST 
    0x511: v511(0x20) = CONST 
    0x513: MSTORE v511(0x20), v50f(0x2)
    0x514: v514(0x40) = CONST 
    0x518: v518 = SHA3 v50a(0x0), v514(0x40)
    0x51a: v51a = SLOAD v518
    0x51c: v51c = ADD v177, v51a
    0x51e: SSTORE v518, v51c
    0x51f: v51f(0x0) = CONST 
    0x522: v522 = MLOAD v51f(0x0)
    0x523: v523(0x20) = CONST 
    0x525: v525(0xfb6) = CONST 
    0x52d: MSTORE v51f(0x0), v522
    0x531: v531 = MLOAD v514(0x40)
    0x534: MSTORE v531, v177
    0x535: v535(0x20) = CONST 
    0x537: v537 = ADD v535(0x20), v531
    0x538: v538(0x40) = CONST 
    0x53a: v53a = MLOAD v538(0x40)
    0x53d: v53d = SUB v537, v53a
    0x53f: LOG3 v53a, v53d, v50b72(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v50a(0x0), v509
    0x541: JUMP v172(0x158a0)
    0x50b72: v50b72(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x158a0
    prev=[0x4f7], succ=[]
    =================================
    0x158a1: STOP 

}

function name()() public {
    Begin block 0x17e
    prev=[], succ=[0x185, 0x189]
    =================================
    0x17f: v17f = CALLVALUE 
    0x180: v180 = ISZERO v17f
    0x181: v181(0x189) = CONST 
    0x184: JUMPI v181(0x189), v180

    Begin block 0x185
    prev=[0x17e], succ=[]
    =================================
    0x185: v185(0x0) = CONST 
    0x188: REVERT v185(0x0), v185(0x0)

    Begin block 0x189
    prev=[0x17e], succ=[0x542]
    =================================
    0x18a: v18a(0x158c1) = CONST 
    0x18d: v18d(0x542) = CONST 
    0x190: JUMP v18d(0x542)

    Begin block 0x542
    prev=[0x189], succ=[0x158c1]
    =================================
    0x543: v543(0x40) = CONST 
    0x546: v546 = MLOAD v543(0x40)
    0x549: v549 = ADD v546, v543(0x40)
    0x54a: v54a(0x40) = CONST 
    0x54c: MSTORE v54a(0x40), v549
    0x54d: v54d(0xd) = CONST 
    0x550: MSTORE v546, v54d(0xd)
    0x551: v551(0x656d706f7772206f72616e676500000000000000000000000000000000000000) = CONST 
    0x572: v572(0x20) = CONST 
    0x575: v575 = ADD v546, v572(0x20)
    0x576: MSTORE v575, v551(0x656d706f7772206f72616e676500000000000000000000000000000000000000)
    0x578: JUMP v18a(0x158c1)

    Begin block 0x158c1
    prev=[0x542], succ=[0x1b50x17e]
    =================================
    0x158c2: v158c2(0x40) = CONST 
    0x158c4: v158c4 = MLOAD v158c2(0x40)
    0x158c5: v158c5(0x20) = CONST 
    0x158c9: MSTORE v158c4, v158c5(0x20)
    0x158cd: v158cd = ADD v158c4, v158c5(0x20)
    0x158d1: v158d1 = MLOAD v546
    0x158d3: MSTORE v158cd, v158d1
    0x158d4: v158d4(0x20) = CONST 
    0x158d6: v158d6 = ADD v158d4(0x20), v158cd
    0x158da: v158da = MLOAD v546
    0x158dc: v158dc(0x20) = CONST 
    0x158de: v158de = ADD v158dc(0x20), v546
    0x158e3: v158e3(0x0) = CONST 
    0x17750: v17750(0x1b5) = CONST 
    0x17770: JUMP v17750(0x1b5)

    Begin block 0x1b50x17e
    prev=[0x158c1, 0x1be0x17e], succ=[0x1be0x17e, 0x1cd0x17e]
    =================================
    0x1b50x17e_0x0: v1b517e_0 = PHI v158e3(0x0), v17e1c8
    0x1b80x17e: v17e1b8 = LT v1b517e_0, v158da
    0x1b90x17e: v17e1b9 = ISZERO v17e1b8
    0x1ba0x17e: v17e1ba(0x1cd) = CONST 
    0x1bd0x17e: JUMPI v17e1ba(0x1cd), v17e1b9

    Begin block 0x1be0x17e
    prev=[0x1b50x17e], succ=[0x1b50x17e]
    =================================
    0x1be0x17e_0x0: v1be17e_0 = PHI v158e3(0x0), v17e1c8
    0x1c00x17e: v17e1c0 = ADD v158de, v1be17e_0
    0x1c10x17e: v17e1c1 = MLOAD v17e1c0
    0x1c40x17e: v17e1c4 = ADD v1be17e_0, v158d6
    0x1c50x17e: MSTORE v17e1c4, v17e1c1
    0x1c60x17e: v17e1c6(0x20) = CONST 
    0x1c80x17e: v17e1c8 = ADD v17e1c6(0x20), v1be17e_0
    0x1c90x17e: v17e1c9(0x1b5) = CONST 
    0x1cc0x17e: JUMP v17e1c9(0x1b5)

    Begin block 0x1cd0x17e
    prev=[0x1b50x17e], succ=[0x1e10x17e, 0x1fa0x17e]
    =================================
    0x1d60x17e: v17e1d6 = ADD v158da, v158d6
    0x1d80x17e: v17e1d8(0x1f) = CONST 
    0x1da0x17e: v17e1da = AND v17e1d8(0x1f), v158da
    0x1dc0x17e: v17e1dc = ISZERO v17e1da
    0x1dd0x17e: v17e1dd(0x1fa) = CONST 
    0x1e00x17e: JUMPI v17e1dd(0x1fa), v17e1dc

    Begin block 0x1e10x17e
    prev=[0x1cd0x17e], succ=[0x1fa0x17e]
    =================================
    0x1e30x17e: v17e1e3 = SUB v17e1d6, v17e1da
    0x1e50x17e: v17e1e5 = MLOAD v17e1e3
    0x1e60x17e: v17e1e6(0x1) = CONST 
    0x1e90x17e: v17e1e9(0x20) = CONST 
    0x1eb0x17e: v17e1eb = SUB v17e1e9(0x20), v17e1da
    0x1ec0x17e: v17e1ec(0x100) = CONST 
    0x1ef0x17e: v17e1ef = EXP v17e1ec(0x100), v17e1eb
    0x1f00x17e: v17e1f0 = SUB v17e1ef, v17e1e6(0x1)
    0x1f10x17e: v17e1f1 = NOT v17e1f0
    0x1f20x17e: v17e1f2 = AND v17e1f1, v17e1e5
    0x1f40x17e: MSTORE v17e1e3, v17e1f2
    0x1f50x17e: v17e1f5(0x20) = CONST 
    0x1f70x17e: v17e1f7 = ADD v17e1f5(0x20), v17e1e3
    0x2a200x17e: v17e2a20(0x1fa) = CONST 
    0x2a400x17e: JUMP v17e2a20(0x1fa)

    Begin block 0x1fa0x17e
    prev=[0x1cd0x17e, 0x1e10x17e], succ=[]
    =================================
    0x1fa0x17e_0x1: v1fa17e_1 = PHI v17e1f7, v17e1d6
    0x2000x17e: v17e200(0x40) = CONST 
    0x2020x17e: v17e202 = MLOAD v17e200(0x40)
    0x2050x17e: v17e205 = SUB v1fa17e_1, v17e202
    0x2070x17e: RETURN v17e202, v17e205

}

function FoundationTransfer(address,uint256,uint256)() public {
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
    prev=[0x208], succ=[0x17790]
    =================================
    0x214: v214(0x17790) = CONST 
    0x217: v217(0x1) = CONST 
    0x219: v219(0xa0) = CONST 
    0x21b: v21b(0x2) = CONST 
    0x21d: v21d(0x10000000000000000000000000000000000000000) = EXP v21b(0x2), v219(0xa0)
    0x21e: v21e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v21d(0x10000000000000000000000000000000000000000), v217(0x1)
    0x21f: v21f(0x4) = CONST 
    0x221: v221 = CALLDATALOAD v21f(0x4)
    0x222: v222 = AND v221, v21e(0xffffffffffffffffffffffffffffffffffffffff)
    0x223: v223(0x24) = CONST 
    0x225: v225 = CALLDATALOAD v223(0x24)
    0x226: v226(0x44) = CONST 
    0x228: v228 = CALLDATALOAD v226(0x44)
    0x229: v229(0x579) = CONST 
    0x22c: CALLPRIVATE v229(0x579), v228, v225, v222, v214(0x17790)

    Begin block 0x17790
    prev=[0x213], succ=[]
    =================================
    0x17791: STOP 

}

function approve(address,uint256)() public {
    Begin block 0x22d
    prev=[], succ=[0x234, 0x238]
    =================================
    0x22e: v22e = CALLVALUE 
    0x22f: v22f = ISZERO v22e
    0x230: v230(0x238) = CONST 
    0x233: JUMPI v230(0x238), v22f

    Begin block 0x234
    prev=[0x22d], succ=[]
    =================================
    0x234: v234(0x0) = CONST 
    0x237: REVERT v234(0x0), v234(0x0)

    Begin block 0x238
    prev=[0x22d], succ=[0x177b1]
    =================================
    0x239: v239(0x177b1) = CONST 
    0x23c: v23c(0x1) = CONST 
    0x23e: v23e(0xa0) = CONST 
    0x240: v240(0x2) = CONST 
    0x242: v242(0x10000000000000000000000000000000000000000) = EXP v240(0x2), v23e(0xa0)
    0x243: v243(0xffffffffffffffffffffffffffffffffffffffff) = SUB v242(0x10000000000000000000000000000000000000000), v23c(0x1)
    0x244: v244(0x4) = CONST 
    0x246: v246 = CALLDATALOAD v244(0x4)
    0x247: v247 = AND v246, v243(0xffffffffffffffffffffffffffffffffffffffff)
    0x248: v248(0x24) = CONST 
    0x24a: v24a = CALLDATALOAD v248(0x24)
    0x24b: v24b(0x6d2) = CONST 
    0x24e: v24e_0 = CALLPRIVATE v24b(0x6d2), v24a, v247, v239(0x177b1)

    Begin block 0x177b1
    prev=[0x238], succ=[]
    =================================
    0x177b2: v177b2(0x40) = CONST 
    0x177b4: v177b4 = MLOAD v177b2(0x40)
    0x177b6: v177b6 = ISZERO v24e_0
    0x177b7: v177b7 = ISZERO v177b6
    0x177b9: MSTORE v177b4, v177b7
    0x177ba: v177ba(0x20) = CONST 
    0x177bc: v177bc = ADD v177ba(0x20), v177b4
    0x177bd: v177bd(0x40) = CONST 
    0x177bf: v177bf = MLOAD v177bd(0x40)
    0x177c2: v177c2 = SUB v177bc, v177bf
    0x177c4: RETURN v177bf, v177c2

}

function totalSupply()() public {
    Begin block 0x263
    prev=[], succ=[0x26a, 0x26e]
    =================================
    0x264: v264 = CALLVALUE 
    0x265: v265 = ISZERO v264
    0x266: v266(0x26e) = CONST 
    0x269: JUMPI v266(0x26e), v265

    Begin block 0x26a
    prev=[0x263], succ=[]
    =================================
    0x26a: v26a(0x0) = CONST 
    0x26d: REVERT v26a(0x0), v26a(0x0)

    Begin block 0x26e
    prev=[0x263], succ=[0x73f]
    =================================
    0x26f: v26f(0x177e4) = CONST 
    0x272: v272(0x73f) = CONST 
    0x275: JUMP v272(0x73f)

    Begin block 0x73f
    prev=[0x26e], succ=[0x177e4]
    =================================
    0x740: v740(0x1) = CONST 
    0x742: v742 = SLOAD v740(0x1)
    0x744: JUMP v26f(0x177e4)

    Begin block 0x177e4
    prev=[0x73f], succ=[]
    =================================
    0x177e5: v177e5(0x40) = CONST 
    0x177e7: v177e7 = MLOAD v177e5(0x40)
    0x177ea: MSTORE v177e7, v742
    0x177eb: v177eb(0x20) = CONST 
    0x177ed: v177ed = ADD v177eb(0x20), v177e7
    0x177ee: v177ee(0x40) = CONST 
    0x177f0: v177f0 = MLOAD v177ee(0x40)
    0x177f3: v177f3 = SUB v177ed, v177f0
    0x177f5: RETURN v177f0, v177f3

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x288
    prev=[], succ=[0x28f, 0x293]
    =================================
    0x289: v289 = CALLVALUE 
    0x28a: v28a = ISZERO v289
    0x28b: v28b(0x293) = CONST 
    0x28e: JUMPI v28b(0x293), v28a

    Begin block 0x28f
    prev=[0x288], succ=[]
    =================================
    0x28f: v28f(0x0) = CONST 
    0x292: REVERT v28f(0x0), v28f(0x0)

    Begin block 0x293
    prev=[0x288], succ=[0x17815]
    =================================
    0x294: v294(0x17815) = CONST 
    0x297: v297(0x1) = CONST 
    0x299: v299(0xa0) = CONST 
    0x29b: v29b(0x2) = CONST 
    0x29d: v29d(0x10000000000000000000000000000000000000000) = EXP v29b(0x2), v299(0xa0)
    0x29e: v29e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v29d(0x10000000000000000000000000000000000000000), v297(0x1)
    0x29f: v29f(0x4) = CONST 
    0x2a1: v2a1 = CALLDATALOAD v29f(0x4)
    0x2a3: v2a3 = AND v29e(0xffffffffffffffffffffffffffffffffffffffff), v2a1
    0x2a5: v2a5(0x24) = CONST 
    0x2a7: v2a7 = CALLDATALOAD v2a5(0x24)
    0x2a8: v2a8 = AND v2a7, v29e(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a9: v2a9(0x44) = CONST 
    0x2ab: v2ab = CALLDATALOAD v2a9(0x44)
    0x2ac: v2ac(0x745) = CONST 
    0x2af: v2af_0 = CALLPRIVATE v2ac(0x745), v2ab, v2a8, v2a3, v294(0x17815)

    Begin block 0x17815
    prev=[0x293], succ=[]
    =================================
    0x17816: v17816(0x40) = CONST 
    0x17818: v17818 = MLOAD v17816(0x40)
    0x1781a: v1781a = ISZERO v2af_0
    0x1781b: v1781b = ISZERO v1781a
    0x1781d: MSTORE v17818, v1781b
    0x1781e: v1781e(0x20) = CONST 
    0x17820: v17820 = ADD v1781e(0x20), v17818
    0x17821: v17821(0x40) = CONST 
    0x17823: v17823 = MLOAD v17821(0x40)
    0x17826: v17826 = SUB v17820, v17823
    0x17828: RETURN v17823, v17826

}

function LockAccount(address)() public {
    Begin block 0x2b0
    prev=[], succ=[0x2b7, 0x2bb]
    =================================
    0x2b1: v2b1 = CALLVALUE 
    0x2b2: v2b2 = ISZERO v2b1
    0x2b3: v2b3(0x2bb) = CONST 
    0x2b6: JUMPI v2b3(0x2bb), v2b2

    Begin block 0x2b7
    prev=[0x2b0], succ=[]
    =================================
    0x2b7: v2b7(0x0) = CONST 
    0x2ba: REVERT v2b7(0x0), v2b7(0x0)

    Begin block 0x2bb
    prev=[0x2b0], succ=[0x8eb]
    =================================
    0x2bc: v2bc(0x17848) = CONST 
    0x2bf: v2bf(0x1) = CONST 
    0x2c1: v2c1(0xa0) = CONST 
    0x2c3: v2c3(0x2) = CONST 
    0x2c5: v2c5(0x10000000000000000000000000000000000000000) = EXP v2c3(0x2), v2c1(0xa0)
    0x2c6: v2c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c5(0x10000000000000000000000000000000000000000), v2bf(0x1)
    0x2c7: v2c7(0x4) = CONST 
    0x2c9: v2c9 = CALLDATALOAD v2c7(0x4)
    0x2ca: v2ca = AND v2c9, v2c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x2cb: v2cb(0x8eb) = CONST 
    0x2ce: JUMP v2cb(0x8eb)

    Begin block 0x8eb
    prev=[0x2bb], succ=[0x902, 0x906]
    =================================
    0x8ec: v8ec(0x0) = CONST 
    0x8ee: v8ee = SLOAD v8ec(0x0)
    0x8ef: v8ef = CALLER 
    0x8f0: v8f0(0x1) = CONST 
    0x8f2: v8f2(0xa0) = CONST 
    0x8f4: v8f4(0x2) = CONST 
    0x8f6: v8f6(0x10000000000000000000000000000000000000000) = EXP v8f4(0x2), v8f2(0xa0)
    0x8f7: v8f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8f6(0x10000000000000000000000000000000000000000), v8f0(0x1)
    0x8fa: v8fa = AND v8f7(0xffffffffffffffffffffffffffffffffffffffff), v8ef
    0x8fc: v8fc = AND v8ee, v8f7(0xffffffffffffffffffffffffffffffffffffffff)
    0x8fd: v8fd = EQ v8fc, v8fa
    0x8fe: v8fe(0x906) = CONST 
    0x901: JUMPI v8fe(0x906), v8fd

    Begin block 0x902
    prev=[0x8eb], succ=[]
    =================================
    0x902: v902(0x0) = CONST 
    0x905: REVERT v902(0x0), v902(0x0)

    Begin block 0x906
    prev=[0x8eb], succ=[0x17848]
    =================================
    0x907: v907(0x1) = CONST 
    0x909: v909(0xa0) = CONST 
    0x90b: v90b(0x2) = CONST 
    0x90d: v90d(0x10000000000000000000000000000000000000000) = EXP v90b(0x2), v909(0xa0)
    0x90e: v90e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v90d(0x10000000000000000000000000000000000000000), v907(0x1)
    0x90f: v90f = AND v90e(0xffffffffffffffffffffffffffffffffffffffff), v2ca
    0x910: v910(0x0) = CONST 
    0x914: MSTORE v910(0x0), v90f
    0x915: v915(0x4) = CONST 
    0x917: v917(0x20) = CONST 
    0x919: MSTORE v917(0x20), v915(0x4)
    0x91a: v91a(0x40) = CONST 
    0x91d: v91d = SHA3 v910(0x0), v91a(0x40)
    0x91f: v91f = SLOAD v91d
    0x920: v920(0xff) = CONST 
    0x922: v922(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v920(0xff)
    0x923: v923 = AND v922(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v91f
    0x924: v924(0x1) = CONST 
    0x926: v926 = OR v924(0x1), v923
    0x928: SSTORE v91d, v926
    0x929: JUMP v2bc(0x17848)

    Begin block 0x17848
    prev=[0x906], succ=[]
    =================================
    0x17849: STOP 

}

function decimals()() public {
    Begin block 0x2cf
    prev=[], succ=[0x2d6, 0x2da]
    =================================
    0x2d0: v2d0 = CALLVALUE 
    0x2d1: v2d1 = ISZERO v2d0
    0x2d2: v2d2(0x2da) = CONST 
    0x2d5: JUMPI v2d2(0x2da), v2d1

    Begin block 0x2d6
    prev=[0x2cf], succ=[]
    =================================
    0x2d6: v2d6(0x0) = CONST 
    0x2d9: REVERT v2d6(0x0), v2d6(0x0)

    Begin block 0x2da
    prev=[0x2cf], succ=[0x92a]
    =================================
    0x2db: v2db(0x17869) = CONST 
    0x2de: v2de(0x92a) = CONST 
    0x2e1: JUMP v2de(0x92a)

    Begin block 0x92a
    prev=[0x2da], succ=[0x17869]
    =================================
    0x92b: v92b(0x12) = CONST 
    0x92e: JUMP v2db(0x17869)

    Begin block 0x17869
    prev=[0x92a], succ=[]
    =================================
    0x1786a: v1786a(0x40) = CONST 
    0x1786c: v1786c = MLOAD v1786a(0x40)
    0x1786f: MSTORE v1786c, v92b(0x12)
    0x17870: v17870(0x20) = CONST 
    0x17872: v17872 = ADD v17870(0x20), v1786c
    0x17873: v17873(0x40) = CONST 
    0x17875: v17875 = MLOAD v17873(0x40)
    0x17878: v17878 = SUB v17872, v17875
    0x1787a: RETURN v17875, v17878

}

function BuyToken(address,uint256,string)() public {
    Begin block 0x2e2
    prev=[], succ=[0x2e9, 0x2ed]
    =================================
    0x2e3: v2e3 = CALLVALUE 
    0x2e4: v2e4 = ISZERO v2e3
    0x2e5: v2e5(0x2ed) = CONST 
    0x2e8: JUMPI v2e5(0x2ed), v2e4

    Begin block 0x2e9
    prev=[0x2e2], succ=[]
    =================================
    0x2e9: v2e9(0x0) = CONST 
    0x2ec: REVERT v2e9(0x0), v2e9(0x0)

    Begin block 0x2ed
    prev=[0x2e2], succ=[0x92f]
    =================================
    0x2ee: v2ee(0x1789a) = CONST 
    0x2f1: v2f1(0x4) = CONST 
    0x2f4: v2f4 = CALLDATALOAD v2f1(0x4)
    0x2f5: v2f5(0x1) = CONST 
    0x2f7: v2f7(0xa0) = CONST 
    0x2f9: v2f9(0x2) = CONST 
    0x2fb: v2fb(0x10000000000000000000000000000000000000000) = EXP v2f9(0x2), v2f7(0xa0)
    0x2fc: v2fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2fb(0x10000000000000000000000000000000000000000), v2f5(0x1)
    0x2fd: v2fd = AND v2fc(0xffffffffffffffffffffffffffffffffffffffff), v2f4
    0x2ff: v2ff(0x24) = CONST 
    0x302: v302 = CALLDATALOAD v2ff(0x24)
    0x305: v305(0x64) = CONST 
    0x308: v308(0x44) = CONST 
    0x30a: v30a = CALLDATALOAD v308(0x44)
    0x30d: v30d = ADD v30a, v2ff(0x24)
    0x310: v310 = ADD v2f1(0x4), v30a
    0x311: v311 = CALLDATALOAD v310
    0x313: v313(0x20) = CONST 
    0x315: v315(0x1f) = CONST 
    0x318: v318 = ADD v311, v315(0x1f)
    0x31b: v31b = DIV v318, v313(0x20)
    0x31d: v31d = MUL v313(0x20), v31b
    0x31e: v31e = ADD v31d, v313(0x20)
    0x31f: v31f(0x40) = CONST 
    0x321: v321 = MLOAD v31f(0x40)
    0x324: v324 = ADD v321, v31e
    0x325: v325(0x40) = CONST 
    0x327: MSTORE v325(0x40), v324
    0x32a: MSTORE v321, v311
    0x32e: v32e(0x20) = CONST 
    0x331: v331 = ADD v321, v32e(0x20)
    0x337: CALLDATACOPY v331, v30d, v311
    0x33c: v33c(0x92f) = CONST 
    0x346: JUMP v33c(0x92f)

    Begin block 0x92f
    prev=[0x2ed], succ=[0x946, 0x94a]
    =================================
    0x930: v930(0x0) = CONST 
    0x932: v932 = SLOAD v930(0x0)
    0x933: v933 = CALLER 
    0x934: v934(0x1) = CONST 
    0x936: v936(0xa0) = CONST 
    0x938: v938(0x2) = CONST 
    0x93a: v93a(0x10000000000000000000000000000000000000000) = EXP v938(0x2), v936(0xa0)
    0x93b: v93b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v93a(0x10000000000000000000000000000000000000000), v934(0x1)
    0x93e: v93e = AND v93b(0xffffffffffffffffffffffffffffffffffffffff), v933
    0x940: v940 = AND v932, v93b(0xffffffffffffffffffffffffffffffffffffffff)
    0x941: v941 = EQ v940, v93e
    0x942: v942(0x94a) = CONST 
    0x945: JUMPI v942(0x94a), v941

    Begin block 0x946
    prev=[0x92f], succ=[]
    =================================
    0x946: v946(0x0) = CONST 
    0x949: REVERT v946(0x0), v946(0x0)

    Begin block 0x94a
    prev=[0x92f], succ=[0x96e, 0x98c]
    =================================
    0x94b: v94b(0x1) = CONST 
    0x94d: v94d(0xa0) = CONST 
    0x94f: v94f(0x2) = CONST 
    0x951: v951(0x10000000000000000000000000000000000000000) = EXP v94f(0x2), v94d(0xa0)
    0x952: v952(0xffffffffffffffffffffffffffffffffffffffff) = SUB v951(0x10000000000000000000000000000000000000000), v94b(0x1)
    0x953: v953 = ADDRESS 
    0x954: v954 = AND v953, v952(0xffffffffffffffffffffffffffffffffffffffff)
    0x955: v955(0x0) = CONST 
    0x959: MSTORE v955(0x0), v954
    0x95a: v95a(0x2) = CONST 
    0x95c: v95c(0x20) = CONST 
    0x95e: MSTORE v95c(0x20), v95a(0x2)
    0x95f: v95f(0x40) = CONST 
    0x962: v962 = SHA3 v955(0x0), v95f(0x40)
    0x963: v963 = SLOAD v962
    0x966: v966 = LT v963, v302
    0x968: v968 = ISZERO v966
    0x96a: v96a(0x98c) = CONST 
    0x96d: JUMPI v96a(0x98c), v966

    Begin block 0x96e
    prev=[0x94a], succ=[0x98c]
    =================================
    0x96f: v96f(0x1) = CONST 
    0x971: v971(0xa0) = CONST 
    0x973: v973(0x2) = CONST 
    0x975: v975(0x10000000000000000000000000000000000000000) = EXP v973(0x2), v971(0xa0)
    0x976: v976(0xffffffffffffffffffffffffffffffffffffffff) = SUB v975(0x10000000000000000000000000000000000000000), v96f(0x1)
    0x978: v978 = AND v2fd, v976(0xffffffffffffffffffffffffffffffffffffffff)
    0x979: v979(0x0) = CONST 
    0x97d: MSTORE v979(0x0), v978
    0x97e: v97e(0x2) = CONST 
    0x980: v980(0x20) = CONST 
    0x982: MSTORE v980(0x20), v97e(0x2)
    0x983: v983(0x40) = CONST 
    0x986: v986 = SHA3 v979(0x0), v983(0x40)
    0x987: v987 = SLOAD v986
    0x98a: v98a = ADD v987, v302
    0x98b: v98b = GT v98a, v987
    0x8420: v8420(0x98c) = CONST 
    0x8440: JUMP v8420(0x98c)

    Begin block 0x98c
    prev=[0x94a, 0x96e], succ=[0x993, 0x997]
    =================================
    0x98c_0x0: v98c_0 = PHI v968, v98b
    0x98d: v98d = ISZERO v98c_0
    0x98e: v98e = ISZERO v98d
    0x98f: v98f(0x997) = CONST 
    0x992: JUMPI v98f(0x997), v98e

    Begin block 0x993
    prev=[0x98c], succ=[]
    =================================
    0x993: v993(0x0) = CONST 
    0x996: REVERT v993(0x0), v993(0x0)

    Begin block 0x997
    prev=[0x98c], succ=[0x9f5]
    =================================
    0x998: v998(0x307f82a1d7930932f894f6f841bd41285da9d1374694c831ad1efa591139316) = CONST 
    0x9bc: v9bc(0x40) = CONST 
    0x9be: v9be = MLOAD v9bc(0x40)
    0x9bf: v9bf(0x1) = CONST 
    0x9c1: v9c1(0xa0) = CONST 
    0x9c3: v9c3(0x2) = CONST 
    0x9c5: v9c5(0x10000000000000000000000000000000000000000) = EXP v9c3(0x2), v9c1(0xa0)
    0x9c6: v9c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9c5(0x10000000000000000000000000000000000000000), v9bf(0x1)
    0x9c8: v9c8 = AND v2fd, v9c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ca: MSTORE v9be, v9c8
    0x9cb: v9cb(0x20) = CONST 
    0x9ce: v9ce = ADD v9be, v9cb(0x20)
    0x9d1: MSTORE v9ce, v302
    0x9d2: v9d2(0x60) = CONST 
    0x9d4: v9d4(0x40) = CONST 
    0x9d7: v9d7 = ADD v9be, v9d4(0x40)
    0x9da: MSTORE v9d7, v9d2(0x60)
    0x9dd: v9dd = ADD v9be, v9d2(0x60)
    0x9e1: v9e1 = MLOAD v321
    0x9e3: MSTORE v9dd, v9e1
    0x9e4: v9e4(0x20) = CONST 
    0x9e6: v9e6 = ADD v9e4(0x20), v9dd
    0x9ea: v9ea = MLOAD v321
    0x9ec: v9ec(0x20) = CONST 
    0x9ee: v9ee = ADD v9ec(0x20), v321
    0x9f3: v9f3(0x0) = CONST 
    0x8e20: v8e20(0x9f5) = CONST 
    0x8e40: JUMP v8e20(0x9f5)

    Begin block 0x9f5
    prev=[0x997, 0x9fe], succ=[0x9fe, 0xa0d]
    =================================
    0x9f5_0x0: v9f5_0 = PHI v9f3(0x0), va08
    0x9f8: v9f8 = LT v9f5_0, v9ea
    0x9f9: v9f9 = ISZERO v9f8
    0x9fa: v9fa(0xa0d) = CONST 
    0x9fd: JUMPI v9fa(0xa0d), v9f9

    Begin block 0x9fe
    prev=[0x9f5], succ=[0x9f5]
    =================================
    0x9fe_0x0: v9fe_0 = PHI v9f3(0x0), va08
    0xa00: va00 = ADD v9ee, v9fe_0
    0xa01: va01 = MLOAD va00
    0xa04: va04 = ADD v9fe_0, v9e6
    0xa05: MSTORE va04, va01
    0xa06: va06(0x20) = CONST 
    0xa08: va08 = ADD va06(0x20), v9fe_0
    0xa09: va09(0x9f5) = CONST 
    0xa0c: JUMP va09(0x9f5)

    Begin block 0xa0d
    prev=[0x9f5], succ=[0xa21, 0xa3a]
    =================================
    0xa16: va16 = ADD v9ea, v9e6
    0xa18: va18(0x1f) = CONST 
    0xa1a: va1a = AND va18(0x1f), v9ea
    0xa1c: va1c = ISZERO va1a
    0xa1d: va1d(0xa3a) = CONST 
    0xa20: JUMPI va1d(0xa3a), va1c

    Begin block 0xa21
    prev=[0xa0d], succ=[0xa3a]
    =================================
    0xa23: va23 = SUB va16, va1a
    0xa25: va25 = MLOAD va23
    0xa26: va26(0x1) = CONST 
    0xa29: va29(0x20) = CONST 
    0xa2b: va2b = SUB va29(0x20), va1a
    0xa2c: va2c(0x100) = CONST 
    0xa2f: va2f = EXP va2c(0x100), va2b
    0xa30: va30 = SUB va2f, va26(0x1)
    0xa31: va31 = NOT va30
    0xa32: va32 = AND va31, va25
    0xa34: MSTORE va23, va32
    0xa35: va35(0x20) = CONST 
    0xa37: va37 = ADD va35(0x20), va23
    0x9820: v9820(0xa3a) = CONST 
    0x9840: JUMP v9820(0xa3a)

    Begin block 0xa3a
    prev=[0xa0d, 0xa21], succ=[0x1789a]
    =================================
    0xa3a_0x1: va3a_1 = PHI va16, va37
    0xa42: va42(0x40) = CONST 
    0xa44: va44 = MLOAD va42(0x40)
    0xa47: va47 = SUB va3a_1, va44
    0xa49: LOG1 va44, va47, v998(0x307f82a1d7930932f894f6f841bd41285da9d1374694c831ad1efa591139316)
    0xa4a: va4a(0x1) = CONST 
    0xa4c: va4c(0xa0) = CONST 
    0xa4e: va4e(0x2) = CONST 
    0xa50: va50(0x10000000000000000000000000000000000000000) = EXP va4e(0x2), va4c(0xa0)
    0xa51: va51(0xffffffffffffffffffffffffffffffffffffffff) = SUB va50(0x10000000000000000000000000000000000000000), va4a(0x1)
    0xa52: va52 = ADDRESS 
    0xa54: va54 = AND va51(0xffffffffffffffffffffffffffffffffffffffff), va52
    0xa55: va55(0x0) = CONST 
    0xa59: MSTORE va55(0x0), va54
    0xa5a: va5a(0x2) = CONST 
    0xa5c: va5c(0x20) = CONST 
    0xa5e: MSTORE va5c(0x20), va5a(0x2)
    0xa5f: va5f(0x40) = CONST 
    0xa63: va63 = SHA3 va55(0x0), va5f(0x40)
    0xa65: va65 = SLOAD va63
    0xa68: va68 = SUB va65, v302
    0xa6a: SSTORE va63, va68
    0xa6d: va6d = AND v2fd, va51(0xffffffffffffffffffffffffffffffffffffffff)
    0xa70: MSTORE va55(0x0), va6d
    0xa74: va74 = SHA3 va55(0x0), va5f(0x40)
    0xa76: va76 = SLOAD va74
    0xa78: va78 = ADD v302, va76
    0xa7a: SSTORE va74, va78
    0xa7c: va7c(0x0) = CONST 
    0xa7f: va7f = MLOAD va7c(0x0)
    0xa80: va80(0x20) = CONST 
    0xa82: va82(0xfb6) = CONST 
    0xa8a: MSTORE va7c(0x0), va7f
    0xa8e: va8e = MLOAD va5f(0x40)
    0xa91: MSTORE va8e, v302
    0xa92: va92(0x20) = CONST 
    0xa94: va94 = ADD va92(0x20), va8e
    0xa95: va95(0x40) = CONST 
    0xa97: va97 = MLOAD va95(0x40)
    0xa9a: va9a = SUB va94, va97
    0xa9c: LOG3 va97, va9a, v54772(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va54, va6d
    0xaa0: JUMP v2ee(0x1789a)
    0x54772: v54772(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1789a
    prev=[0xa3a], succ=[]
    =================================
    0x1789b: STOP 

}

function DestroyToken(uint256)() public {
    Begin block 0x347
    prev=[], succ=[0x34e, 0x352]
    =================================
    0x348: v348 = CALLVALUE 
    0x349: v349 = ISZERO v348
    0x34a: v34a(0x352) = CONST 
    0x34d: JUMPI v34a(0x352), v349

    Begin block 0x34e
    prev=[0x347], succ=[]
    =================================
    0x34e: v34e(0x0) = CONST 
    0x351: REVERT v34e(0x0), v34e(0x0)

    Begin block 0x352
    prev=[0x347], succ=[0xaa1]
    =================================
    0x353: v353(0x178bb) = CONST 
    0x356: v356(0x4) = CONST 
    0x358: v358 = CALLDATALOAD v356(0x4)
    0x359: v359(0xaa1) = CONST 
    0x35c: JUMP v359(0xaa1)

    Begin block 0xaa1
    prev=[0x352], succ=[0xab8, 0xabc]
    =================================
    0xaa2: vaa2(0x0) = CONST 
    0xaa4: vaa4 = SLOAD vaa2(0x0)
    0xaa5: vaa5 = CALLER 
    0xaa6: vaa6(0x1) = CONST 
    0xaa8: vaa8(0xa0) = CONST 
    0xaaa: vaaa(0x2) = CONST 
    0xaac: vaac(0x10000000000000000000000000000000000000000) = EXP vaaa(0x2), vaa8(0xa0)
    0xaad: vaad(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaac(0x10000000000000000000000000000000000000000), vaa6(0x1)
    0xab0: vab0 = AND vaad(0xffffffffffffffffffffffffffffffffffffffff), vaa5
    0xab2: vab2 = AND vaa4, vaad(0xffffffffffffffffffffffffffffffffffffffff)
    0xab3: vab3 = EQ vab2, vab0
    0xab4: vab4(0xabc) = CONST 
    0xab7: JUMPI vab4(0xabc), vab3

    Begin block 0xab8
    prev=[0xaa1], succ=[]
    =================================
    0xab8: vab8(0x0) = CONST 
    0xabb: REVERT vab8(0x0), vab8(0x0)

    Begin block 0xabc
    prev=[0xaa1], succ=[0xade, 0xae2]
    =================================
    0xabd: vabd(0x1) = CONST 
    0xabf: vabf(0xa0) = CONST 
    0xac1: vac1(0x2) = CONST 
    0xac3: vac3(0x10000000000000000000000000000000000000000) = EXP vac1(0x2), vabf(0xa0)
    0xac4: vac4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vac3(0x10000000000000000000000000000000000000000), vabd(0x1)
    0xac5: vac5 = ADDRESS 
    0xac6: vac6 = AND vac5, vac4(0xffffffffffffffffffffffffffffffffffffffff)
    0xac7: vac7(0x0) = CONST 
    0xacb: MSTORE vac7(0x0), vac6
    0xacc: vacc(0x2) = CONST 
    0xace: vace(0x20) = CONST 
    0xad0: MSTORE vace(0x20), vacc(0x2)
    0xad1: vad1(0x40) = CONST 
    0xad4: vad4 = SHA3 vac7(0x0), vad1(0x40)
    0xad5: vad5 = SLOAD vad4
    0xad8: vad8 = LT vad5, v358
    0xad9: vad9 = ISZERO vad8
    0xada: vada(0xae2) = CONST 
    0xadd: JUMPI vada(0xae2), vad9

    Begin block 0xade
    prev=[0xabc], succ=[]
    =================================
    0xade: vade(0x0) = CONST 
    0xae1: REVERT vade(0x0), vade(0x0)

    Begin block 0xae2
    prev=[0xabc], succ=[0x178bb]
    =================================
    0xae3: vae3(0x1) = CONST 
    0xae6: vae6 = SLOAD vae3(0x1)
    0xae9: vae9 = SUB vae6, v358
    0xaeb: SSTORE vae3(0x1), vae9
    0xaec: vaec(0x1) = CONST 
    0xaee: vaee(0xa0) = CONST 
    0xaf0: vaf0(0x2) = CONST 
    0xaf2: vaf2(0x10000000000000000000000000000000000000000) = EXP vaf0(0x2), vaee(0xa0)
    0xaf3: vaf3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf2(0x10000000000000000000000000000000000000000), vaec(0x1)
    0xaf4: vaf4 = ADDRESS 
    0xaf5: vaf5 = AND vaf4, vaf3(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf6: vaf6(0x0) = CONST 
    0xafa: MSTORE vaf6(0x0), vaf5
    0xafb: vafb(0x2) = CONST 
    0xafd: vafd(0x20) = CONST 
    0xaff: MSTORE vafd(0x20), vafb(0x2)
    0xb00: vb00(0x40) = CONST 
    0xb04: vb04 = SHA3 vaf6(0x0), vb00(0x40)
    0xb06: vb06 = SLOAD vb04
    0xb09: vb09 = SUB vb06, v358
    0xb0b: SSTORE vb04, vb09
    0xb0f: vb0f(0x0) = CONST 
    0xb12: vb12 = MLOAD vb0f(0x0)
    0xb13: vb13(0x20) = CONST 
    0xb15: vb15(0xfb6) = CONST 
    0xb1d: MSTORE vb0f(0x0), vb12
    0xb21: vb21 = MLOAD vb00(0x40)
    0xb24: MSTORE vb21, v358
    0xb25: vb25(0x20) = CONST 
    0xb27: vb27 = ADD vb25(0x20), vb21
    0xb28: vb28(0x40) = CONST 
    0xb2a: vb2a = MLOAD vb28(0x40)
    0xb2d: vb2d = SUB vb27, vb2a
    0xb2f: LOG3 vb2a, vb2d, v55b72(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vaf5, vaf6(0x0)
    0xb31: JUMP v353(0x178bb)
    0x55b72: v55b72(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x178bb
    prev=[0xae2], succ=[]
    =================================
    0x178bc: STOP 

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x35d
    prev=[], succ=[0x364, 0x368]
    =================================
    0x35e: v35e = CALLVALUE 
    0x35f: v35f = ISZERO v35e
    0x360: v360(0x368) = CONST 
    0x363: JUMPI v360(0x368), v35f

    Begin block 0x364
    prev=[0x35d], succ=[]
    =================================
    0x364: v364(0x0) = CONST 
    0x367: REVERT v364(0x0), v364(0x0)

    Begin block 0x368
    prev=[0x35d], succ=[0xb32]
    =================================
    0x369: v369(0x178dc) = CONST 
    0x36c: v36c(0x1) = CONST 
    0x36e: v36e(0xa0) = CONST 
    0x370: v370(0x2) = CONST 
    0x372: v372(0x10000000000000000000000000000000000000000) = EXP v370(0x2), v36e(0xa0)
    0x373: v373(0xffffffffffffffffffffffffffffffffffffffff) = SUB v372(0x10000000000000000000000000000000000000000), v36c(0x1)
    0x374: v374(0x4) = CONST 
    0x376: v376 = CALLDATALOAD v374(0x4)
    0x377: v377 = AND v376, v373(0xffffffffffffffffffffffffffffffffffffffff)
    0x378: v378(0x24) = CONST 
    0x37a: v37a = CALLDATALOAD v378(0x24)
    0x37b: v37b(0xb32) = CONST 
    0x37e: JUMP v37b(0xb32)

    Begin block 0xb32
    prev=[0x368], succ=[0xb63, 0xb8f]
    =================================
    0xb33: vb33(0x1) = CONST 
    0xb35: vb35(0xa0) = CONST 
    0xb37: vb37(0x2) = CONST 
    0xb39: vb39(0x10000000000000000000000000000000000000000) = EXP vb37(0x2), vb35(0xa0)
    0xb3a: vb3a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb39(0x10000000000000000000000000000000000000000), vb33(0x1)
    0xb3b: vb3b = CALLER 
    0xb3d: vb3d = AND vb3a(0xffffffffffffffffffffffffffffffffffffffff), vb3b
    0xb3e: vb3e(0x0) = CONST 
    0xb42: MSTORE vb3e(0x0), vb3d
    0xb43: vb43(0x3) = CONST 
    0xb45: vb45(0x20) = CONST 
    0xb49: MSTORE vb45(0x20), vb43(0x3)
    0xb4a: vb4a(0x40) = CONST 
    0xb4e: vb4e = SHA3 vb3e(0x0), vb4a(0x40)
    0xb51: vb51 = AND v377, vb3a(0xffffffffffffffffffffffffffffffffffffffff)
    0xb53: MSTORE vb3e(0x0), vb51
    0xb56: MSTORE vb45(0x20), vb4e
    0xb59: vb59 = SHA3 vb3e(0x0), vb4a(0x40)
    0xb5a: vb5a = SLOAD vb59
    0xb5d: vb5d = GT v37a, vb5a
    0xb5e: vb5e = ISZERO vb5d
    0xb5f: vb5f(0xb8f) = CONST 
    0xb62: JUMPI vb5f(0xb8f), vb5e

    Begin block 0xb63
    prev=[0xb32], succ=[0xbc6]
    =================================
    0xb63: vb63(0x1) = CONST 
    0xb65: vb65(0xa0) = CONST 
    0xb67: vb67(0x2) = CONST 
    0xb69: vb69(0x10000000000000000000000000000000000000000) = EXP vb67(0x2), vb65(0xa0)
    0xb6a: vb6a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb69(0x10000000000000000000000000000000000000000), vb63(0x1)
    0xb6b: vb6b = CALLER 
    0xb6d: vb6d = AND vb6a(0xffffffffffffffffffffffffffffffffffffffff), vb6b
    0xb6e: vb6e(0x0) = CONST 
    0xb72: MSTORE vb6e(0x0), vb6d
    0xb73: vb73(0x3) = CONST 
    0xb75: vb75(0x20) = CONST 
    0xb79: MSTORE vb75(0x20), vb73(0x3)
    0xb7a: vb7a(0x40) = CONST 
    0xb7e: vb7e = SHA3 vb6e(0x0), vb7a(0x40)
    0xb81: vb81 = AND v377, vb6a(0xffffffffffffffffffffffffffffffffffffffff)
    0xb83: MSTORE vb6e(0x0), vb81
    0xb86: MSTORE vb75(0x20), vb7e
    0xb89: vb89 = SHA3 vb6e(0x0), vb7a(0x40)
    0xb8a: SSTORE vb89, vb6e(0x0)
    0xb8b: vb8b(0xbc6) = CONST 
    0xb8e: JUMP vb8b(0xbc6)

    Begin block 0xbc6
    prev=[0xb63, 0xb9f], succ=[0x178dc]
    =================================
    0xbc7: vbc7(0x1) = CONST 
    0xbc9: vbc9(0xa0) = CONST 
    0xbcb: vbcb(0x2) = CONST 
    0xbcd: vbcd(0x10000000000000000000000000000000000000000) = EXP vbcb(0x2), vbc9(0xa0)
    0xbce: vbce(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbcd(0x10000000000000000000000000000000000000000), vbc7(0x1)
    0xbcf: vbcf = CALLER 
    0xbd1: vbd1 = AND vbce(0xffffffffffffffffffffffffffffffffffffffff), vbcf
    0xbd2: vbd2(0x0) = CONST 
    0xbd6: MSTORE vbd2(0x0), vbd1
    0xbd7: vbd7(0x3) = CONST 
    0xbd9: vbd9(0x20) = CONST 
    0xbdd: MSTORE vbd9(0x20), vbd7(0x3)
    0xbde: vbde(0x40) = CONST 
    0xbe2: vbe2 = SHA3 vbd2(0x0), vbde(0x40)
    0xbe5: vbe5 = AND v377, vbce(0xffffffffffffffffffffffffffffffffffffffff)
    0xbe8: MSTORE vbd2(0x0), vbe5
    0xbec: MSTORE vbd9(0x20), vbe2
    0xbf0: vbf0 = SHA3 vbd2(0x0), vbde(0x40)
    0xbf1: vbf1 = SLOAD vbf0
    0xbf2: vbf2(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xc14: vc14 = MLOAD vbde(0x40)
    0xc17: MSTORE vc14, vbf1
    0xc18: vc18(0x20) = CONST 
    0xc1a: vc1a = ADD vc18(0x20), vc14
    0xc1b: vc1b(0x40) = CONST 
    0xc1d: vc1d = MLOAD vc1b(0x40)
    0xc20: vc20 = SUB vc1a, vc1d
    0xc22: LOG3 vc1d, vc20, vbf2(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vbd1, vbe5
    0xc24: vc24(0x1) = CONST 
    0xc2b: JUMP v369(0x178dc)

    Begin block 0x178dc
    prev=[0xbc6], succ=[]
    =================================
    0x178dd: v178dd(0x40) = CONST 
    0x178df: v178df = MLOAD v178dd(0x40)
    0x178e1: v178e1 = ISZERO vc24(0x1)
    0x178e2: v178e2 = ISZERO v178e1
    0x178e4: MSTORE v178df, v178e2
    0x178e5: v178e5(0x20) = CONST 
    0x178e7: v178e7 = ADD v178e5(0x20), v178df
    0x178e8: v178e8(0x40) = CONST 
    0x178ea: v178ea = MLOAD v178e8(0x40)
    0x178ed: v178ed = SUB v178e7, v178ea
    0x178ef: RETURN v178ea, v178ed

    Begin block 0xb8f
    prev=[0xb32], succ=[0xf94]
    =================================
    0xb90: vb90(0xb9f) = CONST 
    0xb95: vb95(0xffffffff) = CONST 
    0xb9a: vb9a(0xf94) = CONST 
    0xb9d: vb9d(0xf94) = AND vb9a(0xf94), vb95(0xffffffff)
    0xb9e: JUMP vb9d(0xf94)

    Begin block 0xf94
    prev=[0xb8f], succ=[0xf9f, 0xfa0]
    =================================
    0xf95: vf95(0x0) = CONST 
    0xf99: vf99 = GT v37a, vb5a
    0xf9a: vf9a = ISZERO vf99
    0xf9b: vf9b(0xfa0) = CONST 
    0xf9e: JUMPI vf9b(0xfa0), vf9a

    Begin block 0xf9f
    prev=[0xf94], succ=[]
    =================================
    0xf9f: THROW 

    Begin block 0xfa0
    prev=[0xf94], succ=[0xb9f]
    =================================
    0xfa3: vfa3 = SUB vb5a, v37a
    0xfa5: JUMP vb90(0xb9f)

    Begin block 0xb9f
    prev=[0xfa0], succ=[0xbc6]
    =================================
    0xba0: vba0(0x1) = CONST 
    0xba2: vba2(0xa0) = CONST 
    0xba4: vba4(0x2) = CONST 
    0xba6: vba6(0x10000000000000000000000000000000000000000) = EXP vba4(0x2), vba2(0xa0)
    0xba7: vba7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba6(0x10000000000000000000000000000000000000000), vba0(0x1)
    0xba8: vba8 = CALLER 
    0xbaa: vbaa = AND vba7(0xffffffffffffffffffffffffffffffffffffffff), vba8
    0xbab: vbab(0x0) = CONST 
    0xbaf: MSTORE vbab(0x0), vbaa
    0xbb0: vbb0(0x3) = CONST 
    0xbb2: vbb2(0x20) = CONST 
    0xbb6: MSTORE vbb2(0x20), vbb0(0x3)
    0xbb7: vbb7(0x40) = CONST 
    0xbbb: vbbb = SHA3 vbab(0x0), vbb7(0x40)
    0xbbe: vbbe = AND v377, vba7(0xffffffffffffffffffffffffffffffffffffffff)
    0xbc0: MSTORE vbab(0x0), vbbe
    0xbc3: MSTORE vbb2(0x20), vbbb
    0xbc4: vbc4 = SHA3 vbab(0x0), vbb7(0x40)
    0xbc5: SSTORE vbc4, vfa3
    0xa220: va220(0xbc6) = CONST 
    0xa240: JUMP va220(0xbc6)

}

function balanceOf(address)() public {
    Begin block 0x37f
    prev=[], succ=[0x386, 0x38a]
    =================================
    0x380: v380 = CALLVALUE 
    0x381: v381 = ISZERO v380
    0x382: v382(0x38a) = CONST 
    0x385: JUMPI v382(0x38a), v381

    Begin block 0x386
    prev=[0x37f], succ=[]
    =================================
    0x386: v386(0x0) = CONST 
    0x389: REVERT v386(0x0), v386(0x0)

    Begin block 0x38a
    prev=[0x37f], succ=[0xc2c]
    =================================
    0x38b: v38b(0x1790f) = CONST 
    0x38e: v38e(0x1) = CONST 
    0x390: v390(0xa0) = CONST 
    0x392: v392(0x2) = CONST 
    0x394: v394(0x10000000000000000000000000000000000000000) = EXP v392(0x2), v390(0xa0)
    0x395: v395(0xffffffffffffffffffffffffffffffffffffffff) = SUB v394(0x10000000000000000000000000000000000000000), v38e(0x1)
    0x396: v396(0x4) = CONST 
    0x398: v398 = CALLDATALOAD v396(0x4)
    0x399: v399 = AND v398, v395(0xffffffffffffffffffffffffffffffffffffffff)
    0x39a: v39a(0xc2c) = CONST 
    0x39d: JUMP v39a(0xc2c)

    Begin block 0xc2c
    prev=[0x38a], succ=[0x1790f]
    =================================
    0xc2d: vc2d(0x1) = CONST 
    0xc2f: vc2f(0xa0) = CONST 
    0xc31: vc31(0x2) = CONST 
    0xc33: vc33(0x10000000000000000000000000000000000000000) = EXP vc31(0x2), vc2f(0xa0)
    0xc34: vc34(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc33(0x10000000000000000000000000000000000000000), vc2d(0x1)
    0xc35: vc35 = AND vc34(0xffffffffffffffffffffffffffffffffffffffff), v399
    0xc36: vc36(0x0) = CONST 
    0xc3a: MSTORE vc36(0x0), vc35
    0xc3b: vc3b(0x2) = CONST 
    0xc3d: vc3d(0x20) = CONST 
    0xc3f: MSTORE vc3d(0x20), vc3b(0x2)
    0xc40: vc40(0x40) = CONST 
    0xc43: vc43 = SHA3 vc36(0x0), vc40(0x40)
    0xc44: vc44 = SLOAD vc43
    0xc46: JUMP v38b(0x1790f)

    Begin block 0x1790f
    prev=[0xc2c], succ=[]
    =================================
    0x17910: v17910(0x40) = CONST 
    0x17912: v17912 = MLOAD v17910(0x40)
    0x17915: MSTORE v17912, vc44
    0x17916: v17916(0x20) = CONST 
    0x17918: v17918 = ADD v17916(0x20), v17912
    0x17919: v17919(0x40) = CONST 
    0x1791b: v1791b = MLOAD v17919(0x40)
    0x1791e: v1791e = SUB v17918, v1791b
    0x17920: RETURN v1791b, v1791e

}

function TransferOwner(address)() public {
    Begin block 0x39e
    prev=[], succ=[0x3a5, 0x3a9]
    =================================
    0x39f: v39f = CALLVALUE 
    0x3a0: v3a0 = ISZERO v39f
    0x3a1: v3a1(0x3a9) = CONST 
    0x3a4: JUMPI v3a1(0x3a9), v3a0

    Begin block 0x3a5
    prev=[0x39e], succ=[]
    =================================
    0x3a5: v3a5(0x0) = CONST 
    0x3a8: REVERT v3a5(0x0), v3a5(0x0)

    Begin block 0x3a9
    prev=[0x39e], succ=[0xc47]
    =================================
    0x3aa: v3aa(0x17940) = CONST 
    0x3ad: v3ad(0x1) = CONST 
    0x3af: v3af(0xa0) = CONST 
    0x3b1: v3b1(0x2) = CONST 
    0x3b3: v3b3(0x10000000000000000000000000000000000000000) = EXP v3b1(0x2), v3af(0xa0)
    0x3b4: v3b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b3(0x10000000000000000000000000000000000000000), v3ad(0x1)
    0x3b5: v3b5(0x4) = CONST 
    0x3b7: v3b7 = CALLDATALOAD v3b5(0x4)
    0x3b8: v3b8 = AND v3b7, v3b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x3b9: v3b9(0xc47) = CONST 
    0x3bc: JUMP v3b9(0xc47)

    Begin block 0xc47
    prev=[0x3a9], succ=[0xc5e, 0xc62]
    =================================
    0xc48: vc48(0x0) = CONST 
    0xc4a: vc4a = SLOAD vc48(0x0)
    0xc4b: vc4b = CALLER 
    0xc4c: vc4c(0x1) = CONST 
    0xc4e: vc4e(0xa0) = CONST 
    0xc50: vc50(0x2) = CONST 
    0xc52: vc52(0x10000000000000000000000000000000000000000) = EXP vc50(0x2), vc4e(0xa0)
    0xc53: vc53(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc52(0x10000000000000000000000000000000000000000), vc4c(0x1)
    0xc56: vc56 = AND vc53(0xffffffffffffffffffffffffffffffffffffffff), vc4b
    0xc58: vc58 = AND vc4a, vc53(0xffffffffffffffffffffffffffffffffffffffff)
    0xc59: vc59 = EQ vc58, vc56
    0xc5a: vc5a(0xc62) = CONST 
    0xc5d: JUMPI vc5a(0xc62), vc59

    Begin block 0xc5e
    prev=[0xc47], succ=[]
    =================================
    0xc5e: vc5e(0x0) = CONST 
    0xc61: REVERT vc5e(0x0), vc5e(0x0)

    Begin block 0xc62
    prev=[0xc47], succ=[0x17940]
    =================================
    0xc63: vc63(0x0) = CONST 
    0xc66: vc66 = SLOAD vc63(0x0)
    0xc67: vc67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7c: vc7c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc67(0xffffffffffffffffffffffffffffffffffffffff)
    0xc7d: vc7d = AND vc7c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc66
    0xc7e: vc7e(0x1) = CONST 
    0xc80: vc80(0xa0) = CONST 
    0xc82: vc82(0x2) = CONST 
    0xc84: vc84(0x10000000000000000000000000000000000000000) = EXP vc82(0x2), vc80(0xa0)
    0xc85: vc85(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc84(0x10000000000000000000000000000000000000000), vc7e(0x1)
    0xc89: vc89 = AND vc85(0xffffffffffffffffffffffffffffffffffffffff), v3b8
    0xc8d: vc8d = OR vc89, vc7d
    0xc8f: SSTORE vc63(0x0), vc8d
    0xc90: JUMP v3aa(0x17940)

    Begin block 0x17940
    prev=[0xc62], succ=[]
    =================================
    0x17941: STOP 

}

function IsTradeable()() public {
    Begin block 0x3bd
    prev=[], succ=[0x3c4, 0x3c8]
    =================================
    0x3be: v3be = CALLVALUE 
    0x3bf: v3bf = ISZERO v3be
    0x3c0: v3c0(0x3c8) = CONST 
    0x3c3: JUMPI v3c0(0x3c8), v3bf

    Begin block 0x3c4
    prev=[0x3bd], succ=[]
    =================================
    0x3c4: v3c4(0x0) = CONST 
    0x3c7: REVERT v3c4(0x0), v3c4(0x0)

    Begin block 0x3c8
    prev=[0x3bd], succ=[0xc91]
    =================================
    0x3c9: v3c9(0x17961) = CONST 
    0x3cc: v3cc(0xc91) = CONST 
    0x3cf: JUMP v3cc(0xc91)

    Begin block 0xc91
    prev=[0x3c8], succ=[0x17961]
    =================================
    0xc92: vc92(0x0) = CONST 
    0xc94: vc94 = SLOAD vc92(0x0)
    0xc95: vc95(0x10000000000000000000000000000000000000000) = CONST 
    0xcac: vcac = DIV vc94, vc95(0x10000000000000000000000000000000000000000)
    0xcad: vcad(0xff) = CONST 
    0xcaf: vcaf = AND vcad(0xff), vcac
    0xcb1: JUMP v3c9(0x17961)

    Begin block 0x17961
    prev=[0xc91], succ=[]
    =================================
    0x17962: v17962(0x40) = CONST 
    0x17964: v17964 = MLOAD v17962(0x40)
    0x17966: v17966 = ISZERO vcaf
    0x17967: v17967 = ISZERO v17966
    0x17969: MSTORE v17964, v17967
    0x1796a: v1796a(0x20) = CONST 
    0x1796c: v1796c = ADD v1796a(0x20), v17964
    0x1796d: v1796d(0x40) = CONST 
    0x1796f: v1796f = MLOAD v1796d(0x40)
    0x17972: v17972 = SUB v1796c, v1796f
    0x17974: RETURN v1796f, v17972

}

function SetTradeable(bool)() public {
    Begin block 0x3d0
    prev=[], succ=[0x3d7, 0x3db]
    =================================
    0x3d1: v3d1 = CALLVALUE 
    0x3d2: v3d2 = ISZERO v3d1
    0x3d3: v3d3(0x3db) = CONST 
    0x3d6: JUMPI v3d3(0x3db), v3d2

    Begin block 0x3d7
    prev=[0x3d0], succ=[]
    =================================
    0x3d7: v3d7(0x0) = CONST 
    0x3da: REVERT v3d7(0x0), v3d7(0x0)

    Begin block 0x3db
    prev=[0x3d0], succ=[0xcb2]
    =================================
    0x3dc: v3dc(0x17994) = CONST 
    0x3df: v3df(0x4) = CONST 
    0x3e1: v3e1 = CALLDATALOAD v3df(0x4)
    0x3e2: v3e2 = ISZERO v3e1
    0x3e3: v3e3 = ISZERO v3e2
    0x3e4: v3e4(0xcb2) = CONST 
    0x3e7: JUMP v3e4(0xcb2)

    Begin block 0xcb2
    prev=[0x3db], succ=[0xcc9, 0xccd]
    =================================
    0xcb3: vcb3(0x0) = CONST 
    0xcb5: vcb5 = SLOAD vcb3(0x0)
    0xcb6: vcb6 = CALLER 
    0xcb7: vcb7(0x1) = CONST 
    0xcb9: vcb9(0xa0) = CONST 
    0xcbb: vcbb(0x2) = CONST 
    0xcbd: vcbd(0x10000000000000000000000000000000000000000) = EXP vcbb(0x2), vcb9(0xa0)
    0xcbe: vcbe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcbd(0x10000000000000000000000000000000000000000), vcb7(0x1)
    0xcc1: vcc1 = AND vcbe(0xffffffffffffffffffffffffffffffffffffffff), vcb6
    0xcc3: vcc3 = AND vcb5, vcbe(0xffffffffffffffffffffffffffffffffffffffff)
    0xcc4: vcc4 = EQ vcc3, vcc1
    0xcc5: vcc5(0xccd) = CONST 
    0xcc8: JUMPI vcc5(0xccd), vcc4

    Begin block 0xcc9
    prev=[0xcb2], succ=[]
    =================================
    0xcc9: vcc9(0x0) = CONST 
    0xccc: REVERT vcc9(0x0), vcc9(0x0)

    Begin block 0xccd
    prev=[0xcb2], succ=[0x17994]
    =================================
    0xcce: vcce(0x0) = CONST 
    0xcd1: vcd1 = SLOAD vcce(0x0)
    0xcd3: vcd3 = ISZERO v3e3
    0xcd4: vcd4 = ISZERO vcd3
    0xcd5: vcd5(0x10000000000000000000000000000000000000000) = CONST 
    0xceb: vceb = MUL vcd5(0x10000000000000000000000000000000000000000), vcd4
    0xcec: vcec(0xff0000000000000000000000000000000000000000) = CONST 
    0xd02: vd02(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT vcec(0xff0000000000000000000000000000000000000000)
    0xd05: vd05 = AND vcd1, vd02(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff)
    0xd09: vd09 = OR vd05, vceb
    0xd0b: SSTORE vcce(0x0), vd09
    0xd0c: JUMP v3dc(0x17994)

    Begin block 0x17994
    prev=[0xccd], succ=[]
    =================================
    0x17995: STOP 

}

function Terminate()() public {
    Begin block 0x3e8
    prev=[], succ=[0x3ef, 0x3f3]
    =================================
    0x3e9: v3e9 = CALLVALUE 
    0x3ea: v3ea = ISZERO v3e9
    0x3eb: v3eb(0x3f3) = CONST 
    0x3ee: JUMPI v3eb(0x3f3), v3ea

    Begin block 0x3ef
    prev=[0x3e8], succ=[]
    =================================
    0x3ef: v3ef(0x0) = CONST 
    0x3f2: REVERT v3ef(0x0), v3ef(0x0)

    Begin block 0x3f3
    prev=[0x3e8], succ=[0xd0d]
    =================================
    0x3f4: v3f4(0x179b5) = CONST 
    0x3f7: v3f7(0xd0d) = CONST 
    0x3fa: JUMP v3f7(0xd0d)

    Begin block 0xd0d
    prev=[0x3f3], succ=[0xd24, 0xd28]
    =================================
    0xd0e: vd0e(0x0) = CONST 
    0xd10: vd10 = SLOAD vd0e(0x0)
    0xd11: vd11 = CALLER 
    0xd12: vd12(0x1) = CONST 
    0xd14: vd14(0xa0) = CONST 
    0xd16: vd16(0x2) = CONST 
    0xd18: vd18(0x10000000000000000000000000000000000000000) = EXP vd16(0x2), vd14(0xa0)
    0xd19: vd19(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd18(0x10000000000000000000000000000000000000000), vd12(0x1)
    0xd1c: vd1c = AND vd19(0xffffffffffffffffffffffffffffffffffffffff), vd11
    0xd1e: vd1e = AND vd10, vd19(0xffffffffffffffffffffffffffffffffffffffff)
    0xd1f: vd1f = EQ vd1e, vd1c
    0xd20: vd20(0xd28) = CONST 
    0xd23: JUMPI vd20(0xd28), vd1f

    Begin block 0xd24
    prev=[0xd0d], succ=[]
    =================================
    0xd24: vd24(0x0) = CONST 
    0xd27: REVERT vd24(0x0), vd24(0x0)

    Begin block 0xd28
    prev=[0xd0d], succ=[]
    =================================
    0xd29: vd29(0x0) = CONST 
    0xd2b: vd2b = SLOAD vd29(0x0)
    0xd2c: vd2c(0x1) = CONST 
    0xd2e: vd2e(0xa0) = CONST 
    0xd30: vd30(0x2) = CONST 
    0xd32: vd32(0x10000000000000000000000000000000000000000) = EXP vd30(0x2), vd2e(0xa0)
    0xd33: vd33(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd32(0x10000000000000000000000000000000000000000), vd2c(0x1)
    0xd34: vd34 = AND vd33(0xffffffffffffffffffffffffffffffffffffffff), vd2b
    0xd35: SELFDESTRUCT vd34

}

function symbol()() public {
    Begin block 0x3fb
    prev=[], succ=[0x402, 0x406]
    =================================
    0x3fc: v3fc = CALLVALUE 
    0x3fd: v3fd = ISZERO v3fc
    0x3fe: v3fe(0x406) = CONST 
    0x401: JUMPI v3fe(0x406), v3fd

    Begin block 0x402
    prev=[0x3fb], succ=[]
    =================================
    0x402: v402(0x0) = CONST 
    0x405: REVERT v402(0x0), v402(0x0)

    Begin block 0x406
    prev=[0x3fb], succ=[0xd36]
    =================================
    0x407: v407(0x179d6) = CONST 
    0x40a: v40a(0xd36) = CONST 
    0x40d: JUMP v40a(0xd36)

    Begin block 0xd36
    prev=[0x406], succ=[0x179d6]
    =================================
    0xd37: vd37(0x40) = CONST 
    0xd3a: vd3a = MLOAD vd37(0x40)
    0xd3d: vd3d = ADD vd3a, vd37(0x40)
    0xd3e: vd3e(0x40) = CONST 
    0xd40: MSTORE vd3e(0x40), vd3d
    0xd41: vd41(0x5) = CONST 
    0xd44: MSTORE vd3a, vd41(0x5)
    0xd45: vd45(0x454d50524f000000000000000000000000000000000000000000000000000000) = CONST 
    0xd66: vd66(0x20) = CONST 
    0xd69: vd69 = ADD vd3a, vd66(0x20)
    0xd6a: MSTORE vd69, vd45(0x454d50524f000000000000000000000000000000000000000000000000000000)
    0xd6c: JUMP v407(0x179d6)

    Begin block 0x179d6
    prev=[0xd36], succ=[0x1b50x3fb]
    =================================
    0x179d7: v179d7(0x40) = CONST 
    0x179d9: v179d9 = MLOAD v179d7(0x40)
    0x179da: v179da(0x20) = CONST 
    0x179de: MSTORE v179d9, v179da(0x20)
    0x179e2: v179e2 = ADD v179d9, v179da(0x20)
    0x179e6: v179e6 = MLOAD vd3a
    0x179e8: MSTORE v179e2, v179e6
    0x179e9: v179e9(0x20) = CONST 
    0x179eb: v179eb = ADD v179e9(0x20), v179e2
    0x179ef: v179ef = MLOAD vd3a
    0x179f1: v179f1(0x20) = CONST 
    0x179f3: v179f3 = ADD v179f1(0x20), vd3a
    0x179f8: v179f8(0x0) = CONST 
    0x19865: v19865(0x1b5) = CONST 
    0x19885: JUMP v19865(0x1b5)

    Begin block 0x1b50x3fb
    prev=[0x179d6, 0x1be0x3fb], succ=[0x1be0x3fb, 0x1cd0x3fb]
    =================================
    0x1b50x3fb_0x0: v1b53fb_0 = PHI v179f8(0x0), v3fb1c8
    0x1b80x3fb: v3fb1b8 = LT v1b53fb_0, v179ef
    0x1b90x3fb: v3fb1b9 = ISZERO v3fb1b8
    0x1ba0x3fb: v3fb1ba(0x1cd) = CONST 
    0x1bd0x3fb: JUMPI v3fb1ba(0x1cd), v3fb1b9

    Begin block 0x1be0x3fb
    prev=[0x1b50x3fb], succ=[0x1b50x3fb]
    =================================
    0x1be0x3fb_0x0: v1be3fb_0 = PHI v179f8(0x0), v3fb1c8
    0x1c00x3fb: v3fb1c0 = ADD v179f3, v1be3fb_0
    0x1c10x3fb: v3fb1c1 = MLOAD v3fb1c0
    0x1c40x3fb: v3fb1c4 = ADD v1be3fb_0, v179eb
    0x1c50x3fb: MSTORE v3fb1c4, v3fb1c1
    0x1c60x3fb: v3fb1c6(0x20) = CONST 
    0x1c80x3fb: v3fb1c8 = ADD v3fb1c6(0x20), v1be3fb_0
    0x1c90x3fb: v3fb1c9(0x1b5) = CONST 
    0x1cc0x3fb: JUMP v3fb1c9(0x1b5)

    Begin block 0x1cd0x3fb
    prev=[0x1b50x3fb], succ=[0x1fa0x3fb, 0x1e10x3fb]
    =================================
    0x1d60x3fb: v3fb1d6 = ADD v179ef, v179eb
    0x1d80x3fb: v3fb1d8(0x1f) = CONST 
    0x1da0x3fb: v3fb1da = AND v3fb1d8(0x1f), v179ef
    0x1dc0x3fb: v3fb1dc = ISZERO v3fb1da
    0x1dd0x3fb: v3fb1dd(0x1fa) = CONST 
    0x1e00x3fb: JUMPI v3fb1dd(0x1fa), v3fb1dc

    Begin block 0x1fa0x3fb
    prev=[0x1cd0x3fb, 0x1e10x3fb], succ=[]
    =================================
    0x1fa0x3fb_0x1: v1fa3fb_1 = PHI v3fb1f7, v3fb1d6
    0x2000x3fb: v3fb200(0x40) = CONST 
    0x2020x3fb: v3fb202 = MLOAD v3fb200(0x40)
    0x2050x3fb: v3fb205 = SUB v1fa3fb_1, v3fb202
    0x2070x3fb: RETURN v3fb202, v3fb205

    Begin block 0x1e10x3fb
    prev=[0x1cd0x3fb], succ=[0x1fa0x3fb]
    =================================
    0x1e30x3fb: v3fb1e3 = SUB v3fb1d6, v3fb1da
    0x1e50x3fb: v3fb1e5 = MLOAD v3fb1e3
    0x1e60x3fb: v3fb1e6(0x1) = CONST 
    0x1e90x3fb: v3fb1e9(0x20) = CONST 
    0x1eb0x3fb: v3fb1eb = SUB v3fb1e9(0x20), v3fb1da
    0x1ec0x3fb: v3fb1ec(0x100) = CONST 
    0x1ef0x3fb: v3fb1ef = EXP v3fb1ec(0x100), v3fb1eb
    0x1f00x3fb: v3fb1f0 = SUB v3fb1ef, v3fb1e6(0x1)
    0x1f10x3fb: v3fb1f1 = NOT v3fb1f0
    0x1f20x3fb: v3fb1f2 = AND v3fb1f1, v3fb1e5
    0x1f40x3fb: MSTORE v3fb1e3, v3fb1f2
    0x1f50x3fb: v3fb1f5(0x20) = CONST 
    0x1f70x3fb: v3fb1f7 = ADD v3fb1f5(0x20), v3fb1e3
    0x2a200x3fb: v3fb2a20(0x1fa) = CONST 
    0x2a400x3fb: JUMP v3fb2a20(0x1fa)

}

function transfer(address,uint256)() public {
    Begin block 0x40e
    prev=[], succ=[0x415, 0x419]
    =================================
    0x40f: v40f = CALLVALUE 
    0x410: v410 = ISZERO v40f
    0x411: v411(0x419) = CONST 
    0x414: JUMPI v411(0x419), v410

    Begin block 0x415
    prev=[0x40e], succ=[]
    =================================
    0x415: v415(0x0) = CONST 
    0x418: REVERT v415(0x0), v415(0x0)

    Begin block 0x419
    prev=[0x40e], succ=[0x198a5]
    =================================
    0x41a: v41a(0x198a5) = CONST 
    0x41d: v41d(0x1) = CONST 
    0x41f: v41f(0xa0) = CONST 
    0x421: v421(0x2) = CONST 
    0x423: v423(0x10000000000000000000000000000000000000000) = EXP v421(0x2), v41f(0xa0)
    0x424: v424(0xffffffffffffffffffffffffffffffffffffffff) = SUB v423(0x10000000000000000000000000000000000000000), v41d(0x1)
    0x425: v425(0x4) = CONST 
    0x427: v427 = CALLDATALOAD v425(0x4)
    0x428: v428 = AND v427, v424(0xffffffffffffffffffffffffffffffffffffffff)
    0x429: v429(0x24) = CONST 
    0x42b: v42b = CALLDATALOAD v429(0x24)
    0x42c: v42c(0xd6d) = CONST 
    0x42f: v42f_0 = CALLPRIVATE v42c(0xd6d), v42b, v428, v41a(0x198a5)

    Begin block 0x198a5
    prev=[0x419], succ=[]
    =================================
    0x198a6: v198a6(0x40) = CONST 
    0x198a8: v198a8 = MLOAD v198a6(0x40)
    0x198aa: v198aa = ISZERO v42f_0
    0x198ab: v198ab = ISZERO v198aa
    0x198ad: MSTORE v198a8, v198ab
    0x198ae: v198ae(0x20) = CONST 
    0x198b0: v198b0 = ADD v198ae(0x20), v198a8
    0x198b1: v198b1(0x40) = CONST 
    0x198b3: v198b3 = MLOAD v198b1(0x40)
    0x198b6: v198b6 = SUB v198b0, v198b3
    0x198b8: RETURN v198b3, v198b6

}

function UnlockAccount(address)() public {
    Begin block 0x430
    prev=[], succ=[0x437, 0x43b]
    =================================
    0x431: v431 = CALLVALUE 
    0x432: v432 = ISZERO v431
    0x433: v433(0x43b) = CONST 
    0x436: JUMPI v433(0x43b), v432

    Begin block 0x437
    prev=[0x430], succ=[]
    =================================
    0x437: v437(0x0) = CONST 
    0x43a: REVERT v437(0x0), v437(0x0)

    Begin block 0x43b
    prev=[0x430], succ=[0xe75]
    =================================
    0x43c: v43c(0x198d8) = CONST 
    0x43f: v43f(0x1) = CONST 
    0x441: v441(0xa0) = CONST 
    0x443: v443(0x2) = CONST 
    0x445: v445(0x10000000000000000000000000000000000000000) = EXP v443(0x2), v441(0xa0)
    0x446: v446(0xffffffffffffffffffffffffffffffffffffffff) = SUB v445(0x10000000000000000000000000000000000000000), v43f(0x1)
    0x447: v447(0x4) = CONST 
    0x449: v449 = CALLDATALOAD v447(0x4)
    0x44a: v44a = AND v449, v446(0xffffffffffffffffffffffffffffffffffffffff)
    0x44b: v44b(0xe75) = CONST 
    0x44e: JUMP v44b(0xe75)

    Begin block 0xe75
    prev=[0x43b], succ=[0xe8c, 0xe90]
    =================================
    0xe76: ve76(0x0) = CONST 
    0xe78: ve78 = SLOAD ve76(0x0)
    0xe79: ve79 = CALLER 
    0xe7a: ve7a(0x1) = CONST 
    0xe7c: ve7c(0xa0) = CONST 
    0xe7e: ve7e(0x2) = CONST 
    0xe80: ve80(0x10000000000000000000000000000000000000000) = EXP ve7e(0x2), ve7c(0xa0)
    0xe81: ve81(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve80(0x10000000000000000000000000000000000000000), ve7a(0x1)
    0xe84: ve84 = AND ve81(0xffffffffffffffffffffffffffffffffffffffff), ve79
    0xe86: ve86 = AND ve78, ve81(0xffffffffffffffffffffffffffffffffffffffff)
    0xe87: ve87 = EQ ve86, ve84
    0xe88: ve88(0xe90) = CONST 
    0xe8b: JUMPI ve88(0xe90), ve87

    Begin block 0xe8c
    prev=[0xe75], succ=[]
    =================================
    0xe8c: ve8c(0x0) = CONST 
    0xe8f: REVERT ve8c(0x0), ve8c(0x0)

    Begin block 0xe90
    prev=[0xe75], succ=[0x198d8]
    =================================
    0xe91: ve91(0x1) = CONST 
    0xe93: ve93(0xa0) = CONST 
    0xe95: ve95(0x2) = CONST 
    0xe97: ve97(0x10000000000000000000000000000000000000000) = EXP ve95(0x2), ve93(0xa0)
    0xe98: ve98(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve97(0x10000000000000000000000000000000000000000), ve91(0x1)
    0xe99: ve99 = AND ve98(0xffffffffffffffffffffffffffffffffffffffff), v44a
    0xe9a: ve9a(0x0) = CONST 
    0xe9e: MSTORE ve9a(0x0), ve99
    0xe9f: ve9f(0x4) = CONST 
    0xea1: vea1(0x20) = CONST 
    0xea3: MSTORE vea1(0x20), ve9f(0x4)
    0xea4: vea4(0x40) = CONST 
    0xea7: vea7 = SHA3 ve9a(0x0), vea4(0x40)
    0xea9: vea9 = SLOAD vea7
    0xeaa: veaa(0xff) = CONST 
    0xeac: veac(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT veaa(0xff)
    0xead: vead = AND veac(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vea9
    0xeaf: SSTORE vea7, vead
    0xeb0: JUMP v43c(0x198d8)

    Begin block 0x198d8
    prev=[0xe90], succ=[]
    =================================
    0x198d9: STOP 

}

function increaseApproval(address,uint256)() public {
    Begin block 0x44f
    prev=[], succ=[0x456, 0x45a]
    =================================
    0x450: v450 = CALLVALUE 
    0x451: v451 = ISZERO v450
    0x452: v452(0x45a) = CONST 
    0x455: JUMPI v452(0x45a), v451

    Begin block 0x456
    prev=[0x44f], succ=[]
    =================================
    0x456: v456(0x0) = CONST 
    0x459: REVERT v456(0x0), v456(0x0)

    Begin block 0x45a
    prev=[0x44f], succ=[0xeb1]
    =================================
    0x45b: v45b(0x198f9) = CONST 
    0x45e: v45e(0x1) = CONST 
    0x460: v460(0xa0) = CONST 
    0x462: v462(0x2) = CONST 
    0x464: v464(0x10000000000000000000000000000000000000000) = EXP v462(0x2), v460(0xa0)
    0x465: v465(0xffffffffffffffffffffffffffffffffffffffff) = SUB v464(0x10000000000000000000000000000000000000000), v45e(0x1)
    0x466: v466(0x4) = CONST 
    0x468: v468 = CALLDATALOAD v466(0x4)
    0x469: v469 = AND v468, v465(0xffffffffffffffffffffffffffffffffffffffff)
    0x46a: v46a(0x24) = CONST 
    0x46c: v46c = CALLDATALOAD v46a(0x24)
    0x46d: v46d(0xeb1) = CONST 
    0x470: JUMP v46d(0xeb1)

    Begin block 0xeb1
    prev=[0x45a], succ=[0xee9]
    =================================
    0xeb2: veb2(0x1) = CONST 
    0xeb4: veb4(0xa0) = CONST 
    0xeb6: veb6(0x2) = CONST 
    0xeb8: veb8(0x10000000000000000000000000000000000000000) = EXP veb6(0x2), veb4(0xa0)
    0xeb9: veb9(0xffffffffffffffffffffffffffffffffffffffff) = SUB veb8(0x10000000000000000000000000000000000000000), veb2(0x1)
    0xeba: veba = CALLER 
    0xebc: vebc = AND veb9(0xffffffffffffffffffffffffffffffffffffffff), veba
    0xebd: vebd(0x0) = CONST 
    0xec1: MSTORE vebd(0x0), vebc
    0xec2: vec2(0x3) = CONST 
    0xec4: vec4(0x20) = CONST 
    0xec8: MSTORE vec4(0x20), vec2(0x3)
    0xec9: vec9(0x40) = CONST 
    0xecd: vecd = SHA3 vebd(0x0), vec9(0x40)
    0xed0: ved0 = AND v469, veb9(0xffffffffffffffffffffffffffffffffffffffff)
    0xed2: MSTORE vebd(0x0), ved0
    0xed5: MSTORE vec4(0x20), vecd
    0xed8: ved8 = SHA3 vebd(0x0), vec9(0x40)
    0xed9: ved9 = SLOAD ved8
    0xeda: veda(0xee9) = CONST 
    0xedf: vedf(0xffffffff) = CONST 
    0xee4: vee4(0xfa6) = CONST 
    0xee7: vee7(0xfa6) = AND vee4(0xfa6), vedf(0xffffffff)
    0xee8: vee8_0 = CALLPRIVATE vee7(0xfa6), v46c, ved9, veda(0xee9)

    Begin block 0xee9
    prev=[0xeb1], succ=[0x198f9]
    =================================
    0xeea: veea(0x1) = CONST 
    0xeec: veec(0xa0) = CONST 
    0xeee: veee(0x2) = CONST 
    0xef0: vef0(0x10000000000000000000000000000000000000000) = EXP veee(0x2), veec(0xa0)
    0xef1: vef1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vef0(0x10000000000000000000000000000000000000000), veea(0x1)
    0xef2: vef2 = CALLER 
    0xef4: vef4 = AND vef1(0xffffffffffffffffffffffffffffffffffffffff), vef2
    0xef5: vef5(0x0) = CONST 
    0xef9: MSTORE vef5(0x0), vef4
    0xefa: vefa(0x3) = CONST 
    0xefc: vefc(0x20) = CONST 
    0xf00: MSTORE vefc(0x20), vefa(0x3)
    0xf01: vf01(0x40) = CONST 
    0xf05: vf05 = SHA3 vef5(0x0), vf01(0x40)
    0xf08: vf08 = AND v469, vef1(0xffffffffffffffffffffffffffffffffffffffff)
    0xf0b: MSTORE vef5(0x0), vf08
    0xf0f: MSTORE vefc(0x20), vf05
    0xf13: vf13 = SHA3 vef5(0x0), vf01(0x40)
    0xf16: SSTORE vf13, vee8_0
    0xf1b: vf1b(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xf3e: vf3e = MLOAD vf01(0x40)
    0xf41: MSTORE vf3e, vee8_0
    0xf42: vf42(0x20) = CONST 
    0xf44: vf44 = ADD vf42(0x20), vf3e
    0xf45: vf45(0x40) = CONST 
    0xf47: vf47 = MLOAD vf45(0x40)
    0xf4a: vf4a = SUB vf44, vf47
    0xf4c: LOG3 vf47, vf4a, vf1b(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vef4, vf08
    0xf4e: vf4e(0x1) = CONST 
    0xf54: JUMP v45b(0x198f9)

    Begin block 0x198f9
    prev=[0xee9], succ=[]
    =================================
    0x198fa: v198fa(0x40) = CONST 
    0x198fc: v198fc = MLOAD v198fa(0x40)
    0x198fe: v198fe = ISZERO vf4e(0x1)
    0x198ff: v198ff = ISZERO v198fe
    0x19901: MSTORE v198fc, v198ff
    0x19902: v19902(0x20) = CONST 
    0x19904: v19904 = ADD v19902(0x20), v198fc
    0x19905: v19905(0x40) = CONST 
    0x19907: v19907 = MLOAD v19905(0x40)
    0x1990a: v1990a = SUB v19904, v19907
    0x1990c: RETURN v19907, v1990a

}

function IsOwner(address)() public {
    Begin block 0x471
    prev=[], succ=[0x478, 0x47c]
    =================================
    0x472: v472 = CALLVALUE 
    0x473: v473 = ISZERO v472
    0x474: v474(0x47c) = CONST 
    0x477: JUMPI v474(0x47c), v473

    Begin block 0x478
    prev=[0x471], succ=[]
    =================================
    0x478: v478(0x0) = CONST 
    0x47b: REVERT v478(0x0), v478(0x0)

    Begin block 0x47c
    prev=[0x471], succ=[0xf55]
    =================================
    0x47d: v47d(0x1992c) = CONST 
    0x480: v480(0x1) = CONST 
    0x482: v482(0xa0) = CONST 
    0x484: v484(0x2) = CONST 
    0x486: v486(0x10000000000000000000000000000000000000000) = EXP v484(0x2), v482(0xa0)
    0x487: v487(0xffffffffffffffffffffffffffffffffffffffff) = SUB v486(0x10000000000000000000000000000000000000000), v480(0x1)
    0x488: v488(0x4) = CONST 
    0x48a: v48a = CALLDATALOAD v488(0x4)
    0x48b: v48b = AND v48a, v487(0xffffffffffffffffffffffffffffffffffffffff)
    0x48c: v48c(0xf55) = CONST 
    0x48f: JUMP v48c(0xf55)

    Begin block 0xf55
    prev=[0x47c], succ=[0x1992c]
    =================================
    0xf56: vf56(0x0) = CONST 
    0xf58: vf58 = SLOAD vf56(0x0)
    0xf59: vf59(0x1) = CONST 
    0xf5b: vf5b(0xa0) = CONST 
    0xf5d: vf5d(0x2) = CONST 
    0xf5f: vf5f(0x10000000000000000000000000000000000000000) = EXP vf5d(0x2), vf5b(0xa0)
    0xf60: vf60(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf5f(0x10000000000000000000000000000000000000000), vf59(0x1)
    0xf63: vf63 = AND vf60(0xffffffffffffffffffffffffffffffffffffffff), v48b
    0xf65: vf65 = AND vf60(0xffffffffffffffffffffffffffffffffffffffff), vf58
    0xf66: vf66 = EQ vf65, vf63
    0xf68: JUMP v47d(0x1992c)

    Begin block 0x1992c
    prev=[0xf55], succ=[]
    =================================
    0x1992d: v1992d(0x40) = CONST 
    0x1992f: v1992f = MLOAD v1992d(0x40)
    0x19931: v19931 = ISZERO vf66
    0x19932: v19932 = ISZERO v19931
    0x19934: MSTORE v1992f, v19932
    0x19935: v19935(0x20) = CONST 
    0x19937: v19937 = ADD v19935(0x20), v1992f
    0x19938: v19938(0x40) = CONST 
    0x1993a: v1993a = MLOAD v19938(0x40)
    0x1993d: v1993d = SUB v19937, v1993a
    0x1993f: RETURN v1993a, v1993d

}

function allowance(address,address)() public {
    Begin block 0x490
    prev=[], succ=[0x497, 0x49b]
    =================================
    0x491: v491 = CALLVALUE 
    0x492: v492 = ISZERO v491
    0x493: v493(0x49b) = CONST 
    0x496: JUMPI v493(0x49b), v492

    Begin block 0x497
    prev=[0x490], succ=[]
    =================================
    0x497: v497(0x0) = CONST 
    0x49a: REVERT v497(0x0), v497(0x0)

    Begin block 0x49b
    prev=[0x490], succ=[0xf69]
    =================================
    0x49c: v49c(0x1995f) = CONST 
    0x49f: v49f(0x1) = CONST 
    0x4a1: v4a1(0xa0) = CONST 
    0x4a3: v4a3(0x2) = CONST 
    0x4a5: v4a5(0x10000000000000000000000000000000000000000) = EXP v4a3(0x2), v4a1(0xa0)
    0x4a6: v4a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a5(0x10000000000000000000000000000000000000000), v49f(0x1)
    0x4a7: v4a7(0x4) = CONST 
    0x4a9: v4a9 = CALLDATALOAD v4a7(0x4)
    0x4ab: v4ab = AND v4a6(0xffffffffffffffffffffffffffffffffffffffff), v4a9
    0x4ad: v4ad(0x24) = CONST 
    0x4af: v4af = CALLDATALOAD v4ad(0x24)
    0x4b0: v4b0 = AND v4af, v4a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b1: v4b1(0xf69) = CONST 
    0x4b4: JUMP v4b1(0xf69)

    Begin block 0xf69
    prev=[0x49b], succ=[0x1995f]
    =================================
    0xf6a: vf6a(0x1) = CONST 
    0xf6c: vf6c(0xa0) = CONST 
    0xf6e: vf6e(0x2) = CONST 
    0xf70: vf70(0x10000000000000000000000000000000000000000) = EXP vf6e(0x2), vf6c(0xa0)
    0xf71: vf71(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf70(0x10000000000000000000000000000000000000000), vf6a(0x1)
    0xf74: vf74 = AND vf71(0xffffffffffffffffffffffffffffffffffffffff), v4ab
    0xf75: vf75(0x0) = CONST 
    0xf79: MSTORE vf75(0x0), vf74
    0xf7a: vf7a(0x3) = CONST 
    0xf7c: vf7c(0x20) = CONST 
    0xf80: MSTORE vf7c(0x20), vf7a(0x3)
    0xf81: vf81(0x40) = CONST 
    0xf85: vf85 = SHA3 vf75(0x0), vf81(0x40)
    0xf89: vf89 = AND vf71(0xffffffffffffffffffffffffffffffffffffffff), v4b0
    0xf8b: MSTORE vf75(0x0), vf89
    0xf8f: MSTORE vf7c(0x20), vf85
    0xf90: vf90 = SHA3 vf75(0x0), vf81(0x40)
    0xf91: vf91 = SLOAD vf90
    0xf93: JUMP v49c(0x1995f)

    Begin block 0x1995f
    prev=[0xf69], succ=[]
    =================================
    0x19960: v19960(0x40) = CONST 
    0x19962: v19962 = MLOAD v19960(0x40)
    0x19965: MSTORE v19962, vf91
    0x19966: v19966(0x20) = CONST 
    0x19968: v19968 = ADD v19966(0x20), v19962
    0x19969: v19969(0x40) = CONST 
    0x1996b: v1996b = MLOAD v19969(0x40)
    0x1996e: v1996e = SUB v19968, v1996b
    0x19970: RETURN v1996b, v1996e

}

function 0x579(v579arg0, v579arg1, v579arg2, v579arg3) private {
    Begin block 0x579
    prev=[], succ=[0x590, 0x594]
    =================================
    0x57a: v57a(0x0) = CONST 
    0x57c: v57c = SLOAD v57a(0x0)
    0x57d: v57d = CALLER 
    0x57e: v57e(0x1) = CONST 
    0x580: v580(0xa0) = CONST 
    0x582: v582(0x2) = CONST 
    0x584: v584(0x10000000000000000000000000000000000000000) = EXP v582(0x2), v580(0xa0)
    0x585: v585(0xffffffffffffffffffffffffffffffffffffffff) = SUB v584(0x10000000000000000000000000000000000000000), v57e(0x1)
    0x588: v588 = AND v585(0xffffffffffffffffffffffffffffffffffffffff), v57d
    0x58a: v58a = AND v57c, v585(0xffffffffffffffffffffffffffffffffffffffff)
    0x58b: v58b = EQ v58a, v588
    0x58c: v58c(0x594) = CONST 
    0x58f: JUMPI v58c(0x594), v58b

    Begin block 0x590
    prev=[0x579], succ=[]
    =================================
    0x590: v590(0x0) = CONST 
    0x593: REVERT v590(0x0), v590(0x0)

    Begin block 0x594
    prev=[0x579], succ=[0x5a9, 0x5c7]
    =================================
    0x596: v596 = ADDRESS 
    0x597: v597(0x1) = CONST 
    0x599: v599(0xa0) = CONST 
    0x59b: v59b(0x2) = CONST 
    0x59d: v59d(0x10000000000000000000000000000000000000000) = EXP v59b(0x2), v599(0xa0)
    0x59e: v59e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v59d(0x10000000000000000000000000000000000000000), v597(0x1)
    0x59f: v59f = AND v59e(0xffffffffffffffffffffffffffffffffffffffff), v596
    0x5a0: v5a0 = BALANCE v59f
    0x5a1: v5a1 = LT v5a0, v579arg1
    0x5a2: v5a2 = ISZERO v5a1
    0x5a4: v5a4 = ISZERO v5a2
    0x5a5: v5a5(0x5c7) = CONST 
    0x5a8: JUMPI v5a5(0x5c7), v5a4

    Begin block 0x5a9
    prev=[0x594], succ=[0x5c7]
    =================================
    0x5aa: v5aa(0x1) = CONST 
    0x5ac: v5ac(0xa0) = CONST 
    0x5ae: v5ae(0x2) = CONST 
    0x5b0: v5b0(0x10000000000000000000000000000000000000000) = EXP v5ae(0x2), v5ac(0xa0)
    0x5b1: v5b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b0(0x10000000000000000000000000000000000000000), v5aa(0x1)
    0x5b2: v5b2 = ADDRESS 
    0x5b3: v5b3 = AND v5b2, v5b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b4: v5b4(0x0) = CONST 
    0x5b8: MSTORE v5b4(0x0), v5b3
    0x5b9: v5b9(0x2) = CONST 
    0x5bb: v5bb(0x20) = CONST 
    0x5bd: MSTORE v5bb(0x20), v5b9(0x2)
    0x5be: v5be(0x40) = CONST 
    0x5c1: v5c1 = SHA3 v5b4(0x0), v5be(0x40)
    0x5c2: v5c2 = SLOAD v5c1
    0x5c5: v5c5 = LT v5c2, v579arg0
    0x5c6: v5c6 = ISZERO v5c5
    0x3420: v3420(0x5c7) = CONST 
    0x3440: JUMP v3420(0x5c7)

    Begin block 0x5c7
    prev=[0x594, 0x5a9], succ=[0x5ce, 0x5d2]
    =================================
    0x5c7_0x0: v5c7_0 = PHI v5a2, v5c6
    0x5c8: v5c8 = ISZERO v5c7_0
    0x5c9: v5c9 = ISZERO v5c8
    0x5ca: v5ca(0x5d2) = CONST 
    0x5cd: JUMPI v5ca(0x5d2), v5c9

    Begin block 0x5ce
    prev=[0x5c7], succ=[]
    =================================
    0x5ce: v5ce(0x0) = CONST 
    0x5d1: REVERT v5ce(0x0), v5ce(0x0)

    Begin block 0x5d2
    prev=[0x5c7], succ=[0x5dc, 0x64a]
    =================================
    0x5d3: v5d3(0x0) = CONST 
    0x5d6: v5d6 = GT v579arg1, v5d3(0x0)
    0x5d7: v5d7 = ISZERO v5d6
    0x5d8: v5d8(0x64a) = CONST 
    0x5db: JUMPI v5d8(0x64a), v5d7

    Begin block 0x5dc
    prev=[0x5d2], succ=[0x608, 0x60c]
    =================================
    0x5dc: v5dc(0x1) = CONST 
    0x5de: v5de(0xa0) = CONST 
    0x5e0: v5e0(0x2) = CONST 
    0x5e2: v5e2(0x10000000000000000000000000000000000000000) = EXP v5e0(0x2), v5de(0xa0)
    0x5e3: v5e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e2(0x10000000000000000000000000000000000000000), v5dc(0x1)
    0x5e5: v5e5 = AND v579arg2, v5e3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e7: v5e7 = ISZERO v579arg1
    0x5e8: v5e8(0x8fc) = CONST 
    0x5eb: v5eb = MUL v5e8(0x8fc), v5e7
    0x5ed: v5ed(0x40) = CONST 
    0x5ef: v5ef = MLOAD v5ed(0x40)
    0x5f0: v5f0(0x0) = CONST 
    0x5f2: v5f2(0x40) = CONST 
    0x5f4: v5f4 = MLOAD v5f2(0x40)
    0x5f7: v5f7 = SUB v5ef, v5f4
    0x5fc: v5fc = CALL v5eb, v5e5, v579arg1, v5f4, v5f7, v5f4, v5f0(0x0)
    0x602: v602 = ISZERO v5fc
    0x603: v603 = ISZERO v602
    0x604: v604(0x60c) = CONST 
    0x607: JUMPI v604(0x60c), v603

    Begin block 0x608
    prev=[0x5dc], succ=[]
    =================================
    0x608: v608(0x0) = CONST 
    0x60b: REVERT v608(0x0), v608(0x0)

    Begin block 0x60c
    prev=[0x5dc], succ=[0x64a]
    =================================
    0x60e: v60e(0x1) = CONST 
    0x610: v610(0xa0) = CONST 
    0x612: v612(0x2) = CONST 
    0x614: v614(0x10000000000000000000000000000000000000000) = EXP v612(0x2), v610(0xa0)
    0x615: v615(0xffffffffffffffffffffffffffffffffffffffff) = SUB v614(0x10000000000000000000000000000000000000000), v60e(0x1)
    0x616: v616 = AND v615(0xffffffffffffffffffffffffffffffffffffffff), v579arg2
    0x617: v617(0x83007cefb28dc4cfb49f429f899c69d37f8011db578f48da2f64929a79bf67b3) = CONST 
    0x639: v639(0x40) = CONST 
    0x63b: v63b = MLOAD v639(0x40)
    0x63e: MSTORE v63b, v579arg1
    0x63f: v63f(0x20) = CONST 
    0x641: v641 = ADD v63f(0x20), v63b
    0x642: v642(0x40) = CONST 
    0x644: v644 = MLOAD v642(0x40)
    0x647: v647 = SUB v641, v644
    0x649: LOG2 v644, v647, v617(0x83007cefb28dc4cfb49f429f899c69d37f8011db578f48da2f64929a79bf67b3), v616
    0x3e20: v3e20(0x64a) = CONST 
    0x3e40: JUMP v3e20(0x64a)

    Begin block 0x64a
    prev=[0x5d2, 0x60c], succ=[0x654, 0x19990]
    =================================
    0x64b: v64b(0x0) = CONST 
    0x64e: v64e = GT v579arg0, v64b(0x0)
    0x64f: v64f = ISZERO v64e
    0x650: v650(0x19990) = CONST 
    0x653: JUMPI v650(0x19990), v64f

    Begin block 0x654
    prev=[0x64a], succ=[0x675, 0x679]
    =================================
    0x654: v654(0x1) = CONST 
    0x656: v656(0xa0) = CONST 
    0x658: v658(0x2) = CONST 
    0x65a: v65a(0x10000000000000000000000000000000000000000) = EXP v658(0x2), v656(0xa0)
    0x65b: v65b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v65a(0x10000000000000000000000000000000000000000), v654(0x1)
    0x65d: v65d = AND v579arg2, v65b(0xffffffffffffffffffffffffffffffffffffffff)
    0x65e: v65e(0x0) = CONST 
    0x662: MSTORE v65e(0x0), v65d
    0x663: v663(0x2) = CONST 
    0x665: v665(0x20) = CONST 
    0x667: MSTORE v665(0x20), v663(0x2)
    0x668: v668(0x40) = CONST 
    0x66b: v66b = SHA3 v65e(0x0), v668(0x40)
    0x66c: v66c = SLOAD v66b
    0x66f: v66f = ADD v66c, v579arg0
    0x670: v670 = GT v66f, v66c
    0x671: v671(0x679) = CONST 
    0x674: JUMPI v671(0x679), v670

    Begin block 0x675
    prev=[0x654], succ=[]
    =================================
    0x675: v675(0x0) = CONST 
    0x678: REVERT v675(0x0), v675(0x0)

    Begin block 0x679
    prev=[0x654], succ=[0x19a95]
    =================================
    0x67a: v67a(0x1) = CONST 
    0x67c: v67c(0xa0) = CONST 
    0x67e: v67e(0x2) = CONST 
    0x680: v680(0x10000000000000000000000000000000000000000) = EXP v67e(0x2), v67c(0xa0)
    0x681: v681(0xffffffffffffffffffffffffffffffffffffffff) = SUB v680(0x10000000000000000000000000000000000000000), v67a(0x1)
    0x682: v682 = ADDRESS 
    0x684: v684 = AND v681(0xffffffffffffffffffffffffffffffffffffffff), v682
    0x685: v685(0x0) = CONST 
    0x689: MSTORE v685(0x0), v684
    0x68a: v68a(0x2) = CONST 
    0x68c: v68c(0x20) = CONST 
    0x68e: MSTORE v68c(0x20), v68a(0x2)
    0x68f: v68f(0x40) = CONST 
    0x693: v693 = SHA3 v685(0x0), v68f(0x40)
    0x695: v695 = SLOAD v693
    0x698: v698 = SUB v695, v579arg0
    0x69a: SSTORE v693, v698
    0x69d: v69d = AND v579arg2, v681(0xffffffffffffffffffffffffffffffffffffffff)
    0x6a0: MSTORE v685(0x0), v69d
    0x6a4: v6a4 = SHA3 v685(0x0), v68f(0x40)
    0x6a6: v6a6 = SLOAD v6a4
    0x6a8: v6a8 = ADD v579arg0, v6a6
    0x6aa: SSTORE v6a4, v6a8
    0x6ac: v6ac(0x0) = CONST 
    0x6af: v6af = MLOAD v6ac(0x0)
    0x6b0: v6b0(0x20) = CONST 
    0x6b2: v6b2(0xfb6) = CONST 
    0x6ba: MSTORE v6ac(0x0), v6af
    0x6be: v6be = MLOAD v68f(0x40)
    0x6c1: MSTORE v6be, v579arg0
    0x6c2: v6c2(0x20) = CONST 
    0x6c4: v6c4 = ADD v6c2(0x20), v6be
    0x6c5: v6c5(0x40) = CONST 
    0x6c7: v6c7 = MLOAD v6c5(0x40)
    0x6ca: v6ca = SUB v6c4, v6c7
    0x6cc: LOG3 v6c7, v6ca, v51f72(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v684, v69d
    0x4820: v4820(0x19a95) = CONST 
    0x4840: JUMP v4820(0x19a95)
    0x51f72: v51f72(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x19a95
    prev=[0x679], succ=[]
    =================================
    0x19a99: RETURNPRIVATE v579arg3

    Begin block 0x19990
    prev=[0x64a], succ=[]
    =================================
    0x19994: RETURNPRIVATE v579arg3

}

function 0x6d2(v6d2arg0, v6d2arg1, v6d2arg2) private {
    Begin block 0x6d2
    prev=[], succ=[0x19a70]
    =================================
    0x6d3: v6d3(0x1) = CONST 
    0x6d5: v6d5(0xa0) = CONST 
    0x6d7: v6d7(0x2) = CONST 
    0x6d9: v6d9(0x10000000000000000000000000000000000000000) = EXP v6d7(0x2), v6d5(0xa0)
    0x6da: v6da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d9(0x10000000000000000000000000000000000000000), v6d3(0x1)
    0x6db: v6db = CALLER 
    0x6dd: v6dd = AND v6da(0xffffffffffffffffffffffffffffffffffffffff), v6db
    0x6de: v6de(0x0) = CONST 
    0x6e2: MSTORE v6de(0x0), v6dd
    0x6e3: v6e3(0x3) = CONST 
    0x6e5: v6e5(0x20) = CONST 
    0x6e9: MSTORE v6e5(0x20), v6e3(0x3)
    0x6ea: v6ea(0x40) = CONST 
    0x6ee: v6ee = SHA3 v6de(0x0), v6ea(0x40)
    0x6f1: v6f1 = AND v6d2arg1, v6da(0xffffffffffffffffffffffffffffffffffffffff)
    0x6f4: MSTORE v6de(0x0), v6f1
    0x6f8: MSTORE v6e5(0x20), v6ee
    0x6fb: v6fb = SHA3 v6de(0x0), v6ea(0x40)
    0x6fe: SSTORE v6fb, v6d2arg0
    0x703: v703(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x727: v727 = MLOAD v6ea(0x40)
    0x72a: MSTORE v727, v6d2arg0
    0x72b: v72b(0x20) = CONST 
    0x72d: v72d = ADD v72b(0x20), v727
    0x72e: v72e(0x40) = CONST 
    0x730: v730 = MLOAD v72e(0x40)
    0x733: v733 = SUB v72d, v730
    0x735: LOG3 v730, v733, v703(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v6dd, v6f1
    0x737: v737(0x1) = CONST 
    0x5220: v5220(0x19a70) = CONST 
    0x5240: JUMP v5220(0x19a70)

    Begin block 0x19a70
    prev=[0x6d2], succ=[]
    =================================
    0x19a75: RETURNPRIVATE v6d2arg2, v737(0x1)

}

function 0x745(v745arg0, v745arg1, v745arg2, v745arg3) private {
    Begin block 0x745
    prev=[], succ=[0x767, 0x76b]
    =================================
    0x746: v746(0x1) = CONST 
    0x748: v748(0xa0) = CONST 
    0x74a: v74a(0x2) = CONST 
    0x74c: v74c(0x10000000000000000000000000000000000000000) = EXP v74a(0x2), v748(0xa0)
    0x74d: v74d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v74c(0x10000000000000000000000000000000000000000), v746(0x1)
    0x74e: v74e = CALLER 
    0x74f: v74f = AND v74e, v74d(0xffffffffffffffffffffffffffffffffffffffff)
    0x750: v750(0x0) = CONST 
    0x754: MSTORE v750(0x0), v74f
    0x755: v755(0x4) = CONST 
    0x757: v757(0x20) = CONST 
    0x759: MSTORE v757(0x20), v755(0x4)
    0x75a: v75a(0x40) = CONST 
    0x75d: v75d = SHA3 v750(0x0), v75a(0x40)
    0x75e: v75e = SLOAD v75d
    0x75f: v75f(0xff) = CONST 
    0x761: v761 = AND v75f(0xff), v75e
    0x762: v762 = ISZERO v761
    0x763: v763(0x76b) = CONST 
    0x766: JUMPI v763(0x76b), v762

    Begin block 0x767
    prev=[0x745], succ=[]
    =================================
    0x767: v767(0x0) = CONST 
    0x76a: REVERT v767(0x0), v767(0x0)

    Begin block 0x76b
    prev=[0x745], succ=[0x78f, 0x7ad]
    =================================
    0x76c: v76c(0x1) = CONST 
    0x76e: v76e(0xa0) = CONST 
    0x770: v770(0x2) = CONST 
    0x772: v772(0x10000000000000000000000000000000000000000) = EXP v770(0x2), v76e(0xa0)
    0x773: v773(0xffffffffffffffffffffffffffffffffffffffff) = SUB v772(0x10000000000000000000000000000000000000000), v76c(0x1)
    0x775: v775 = AND v745arg2, v773(0xffffffffffffffffffffffffffffffffffffffff)
    0x776: v776(0x0) = CONST 
    0x77a: MSTORE v776(0x0), v775
    0x77b: v77b(0x4) = CONST 
    0x77d: v77d(0x20) = CONST 
    0x77f: MSTORE v77d(0x20), v77b(0x4)
    0x780: v780(0x40) = CONST 
    0x783: v783 = SHA3 v776(0x0), v780(0x40)
    0x784: v784 = SLOAD v783
    0x785: v785(0xff) = CONST 
    0x787: v787 = AND v785(0xff), v784
    0x788: v788 = ISZERO v787
    0x78a: v78a = ISZERO v788
    0x78b: v78b(0x7ad) = CONST 
    0x78e: JUMPI v78b(0x7ad), v78a

    Begin block 0x78f
    prev=[0x76b], succ=[0x7ad]
    =================================
    0x790: v790(0x1) = CONST 
    0x792: v792(0xa0) = CONST 
    0x794: v794(0x2) = CONST 
    0x796: v796(0x10000000000000000000000000000000000000000) = EXP v794(0x2), v792(0xa0)
    0x797: v797(0xffffffffffffffffffffffffffffffffffffffff) = SUB v796(0x10000000000000000000000000000000000000000), v790(0x1)
    0x799: v799 = AND v745arg1, v797(0xffffffffffffffffffffffffffffffffffffffff)
    0x79a: v79a(0x0) = CONST 
    0x79e: MSTORE v79a(0x0), v799
    0x79f: v79f(0x4) = CONST 
    0x7a1: v7a1(0x20) = CONST 
    0x7a3: MSTORE v7a1(0x20), v79f(0x4)
    0x7a4: v7a4(0x40) = CONST 
    0x7a7: v7a7 = SHA3 v79a(0x0), v7a4(0x40)
    0x7a8: v7a8 = SLOAD v7a7
    0x7a9: v7a9(0xff) = CONST 
    0x7ab: v7ab = AND v7a9(0xff), v7a8
    0x7ac: v7ac = ISZERO v7ab
    0x5c20: v5c20(0x7ad) = CONST 
    0x5c40: JUMP v5c20(0x7ad)

    Begin block 0x7ad
    prev=[0x76b, 0x78f], succ=[0x7b4, 0x7b8]
    =================================
    0x7ad_0x0: v7ad_0 = PHI v788, v7ac
    0x7ae: v7ae = ISZERO v7ad_0
    0x7af: v7af = ISZERO v7ae
    0x7b0: v7b0(0x7b8) = CONST 
    0x7b3: JUMPI v7b0(0x7b8), v7af

    Begin block 0x7b4
    prev=[0x7ad], succ=[]
    =================================
    0x7b4: v7b4(0x0) = CONST 
    0x7b7: REVERT v7b4(0x0), v7b4(0x0)

    Begin block 0x7b8
    prev=[0x7ad], succ=[0x7dd, 0x7e1]
    =================================
    0x7b9: v7b9(0x0) = CONST 
    0x7bb: v7bb = SLOAD v7b9(0x0)
    0x7bc: v7bc(0x10000000000000000000000000000000000000000) = CONST 
    0x7d3: v7d3 = DIV v7bb, v7bc(0x10000000000000000000000000000000000000000)
    0x7d4: v7d4(0xff) = CONST 
    0x7d6: v7d6 = AND v7d4(0xff), v7d3
    0x7d7: v7d7 = ISZERO v7d6
    0x7d8: v7d8 = ISZERO v7d7
    0x7d9: v7d9(0x7e1) = CONST 
    0x7dc: JUMPI v7d9(0x7e1), v7d8

    Begin block 0x7dd
    prev=[0x7b8], succ=[]
    =================================
    0x7dd: v7dd(0x0) = CONST 
    0x7e0: REVERT v7dd(0x0), v7dd(0x0)

    Begin block 0x7e1
    prev=[0x7b8], succ=[0x805, 0x831]
    =================================
    0x7e2: v7e2(0x1) = CONST 
    0x7e4: v7e4(0xa0) = CONST 
    0x7e6: v7e6(0x2) = CONST 
    0x7e8: v7e8(0x10000000000000000000000000000000000000000) = EXP v7e6(0x2), v7e4(0xa0)
    0x7e9: v7e9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7e8(0x10000000000000000000000000000000000000000), v7e2(0x1)
    0x7eb: v7eb = AND v745arg2, v7e9(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ec: v7ec(0x0) = CONST 
    0x7f0: MSTORE v7ec(0x0), v7eb
    0x7f1: v7f1(0x2) = CONST 
    0x7f3: v7f3(0x20) = CONST 
    0x7f5: MSTORE v7f3(0x20), v7f1(0x2)
    0x7f6: v7f6(0x40) = CONST 
    0x7f9: v7f9 = SHA3 v7ec(0x0), v7f6(0x40)
    0x7fa: v7fa = SLOAD v7f9
    0x7fd: v7fd = LT v7fa, v745arg0
    0x7ff: v7ff = ISZERO v7fd
    0x801: v801(0x831) = CONST 
    0x804: JUMPI v801(0x831), v7fd

    Begin block 0x805
    prev=[0x7e1], succ=[0x831]
    =================================
    0x806: v806(0x1) = CONST 
    0x808: v808(0xa0) = CONST 
    0x80a: v80a(0x2) = CONST 
    0x80c: v80c(0x10000000000000000000000000000000000000000) = EXP v80a(0x2), v808(0xa0)
    0x80d: v80d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v80c(0x10000000000000000000000000000000000000000), v806(0x1)
    0x810: v810 = AND v745arg2, v80d(0xffffffffffffffffffffffffffffffffffffffff)
    0x811: v811(0x0) = CONST 
    0x815: MSTORE v811(0x0), v810
    0x816: v816(0x3) = CONST 
    0x818: v818(0x20) = CONST 
    0x81c: MSTORE v818(0x20), v816(0x3)
    0x81d: v81d(0x40) = CONST 
    0x821: v821 = SHA3 v811(0x0), v81d(0x40)
    0x822: v822 = CALLER 
    0x825: v825 = AND v80d(0xffffffffffffffffffffffffffffffffffffffff), v822
    0x827: MSTORE v811(0x0), v825
    0x82a: MSTORE v818(0x20), v821
    0x82b: v82b = SHA3 v811(0x0), v81d(0x40)
    0x82c: v82c = SLOAD v82b
    0x82f: v82f = LT v82c, v745arg0
    0x830: v830 = ISZERO v82f
    0x6620: v6620(0x831) = CONST 
    0x6640: JUMP v6620(0x831)

    Begin block 0x831
    prev=[0x7e1, 0x805], succ=[0x838, 0x856]
    =================================
    0x831_0x0: v831_0 = PHI v7ff, v830
    0x833: v833 = ISZERO v831_0
    0x834: v834(0x856) = CONST 
    0x837: JUMPI v834(0x856), v833

    Begin block 0x838
    prev=[0x831], succ=[0x856]
    =================================
    0x839: v839(0x1) = CONST 
    0x83b: v83b(0xa0) = CONST 
    0x83d: v83d(0x2) = CONST 
    0x83f: v83f(0x10000000000000000000000000000000000000000) = EXP v83d(0x2), v83b(0xa0)
    0x840: v840(0xffffffffffffffffffffffffffffffffffffffff) = SUB v83f(0x10000000000000000000000000000000000000000), v839(0x1)
    0x842: v842 = AND v745arg1, v840(0xffffffffffffffffffffffffffffffffffffffff)
    0x843: v843(0x0) = CONST 
    0x847: MSTORE v843(0x0), v842
    0x848: v848(0x2) = CONST 
    0x84a: v84a(0x20) = CONST 
    0x84c: MSTORE v84a(0x20), v848(0x2)
    0x84d: v84d(0x40) = CONST 
    0x850: v850 = SHA3 v843(0x0), v84d(0x40)
    0x851: v851 = SLOAD v850
    0x854: v854 = ADD v851, v745arg0
    0x855: v855 = GT v854, v851
    0x7020: v7020(0x856) = CONST 
    0x7040: JUMP v7020(0x856)

    Begin block 0x856
    prev=[0x831, 0x838], succ=[0x85c, 0x8e0]
    =================================
    0x856_0x0: v856_0 = PHI v7ff, v830, v855
    0x857: v857 = ISZERO v856_0
    0x858: v858(0x8e0) = CONST 
    0x85b: JUMPI v858(0x8e0), v857

    Begin block 0x85c
    prev=[0x856], succ=[0x199b4]
    =================================
    0x85d: v85d(0x1) = CONST 
    0x85f: v85f(0xa0) = CONST 
    0x861: v861(0x2) = CONST 
    0x863: v863(0x10000000000000000000000000000000000000000) = EXP v861(0x2), v85f(0xa0)
    0x864: v864(0xffffffffffffffffffffffffffffffffffffffff) = SUB v863(0x10000000000000000000000000000000000000000), v85d(0x1)
    0x865: v865 = AND v864(0xffffffffffffffffffffffffffffffffffffffff), v745arg1
    0x867: v867(0x1) = CONST 
    0x869: v869(0xa0) = CONST 
    0x86b: v86b(0x2) = CONST 
    0x86d: v86d(0x10000000000000000000000000000000000000000) = EXP v86b(0x2), v869(0xa0)
    0x86e: v86e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v86d(0x10000000000000000000000000000000000000000), v867(0x1)
    0x86f: v86f = AND v86e(0xffffffffffffffffffffffffffffffffffffffff), v745arg2
    0x870: v870(0x0) = CONST 
    0x873: v873 = MLOAD v870(0x0)
    0x874: v874(0x20) = CONST 
    0x876: v876(0xfb6) = CONST 
    0x87e: MSTORE v870(0x0), v873
    0x880: v880(0x40) = CONST 
    0x882: v882 = MLOAD v880(0x40)
    0x885: MSTORE v882, v745arg0
    0x886: v886(0x20) = CONST 
    0x888: v888 = ADD v886(0x20), v882
    0x889: v889(0x40) = CONST 
    0x88b: v88b = MLOAD v889(0x40)
    0x88e: v88e = SUB v888, v88b
    0x890: LOG3 v88b, v88e, v53372(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v86f, v865
    0x892: v892(0x1) = CONST 
    0x894: v894(0xa0) = CONST 
    0x896: v896(0x2) = CONST 
    0x898: v898(0x10000000000000000000000000000000000000000) = EXP v896(0x2), v894(0xa0)
    0x899: v899(0xffffffffffffffffffffffffffffffffffffffff) = SUB v898(0x10000000000000000000000000000000000000000), v892(0x1)
    0x89c: v89c = AND v745arg2, v899(0xffffffffffffffffffffffffffffffffffffffff)
    0x89d: v89d(0x0) = CONST 
    0x8a1: MSTORE v89d(0x0), v89c
    0x8a2: v8a2(0x2) = CONST 
    0x8a4: v8a4(0x20) = CONST 
    0x8a8: MSTORE v8a4(0x20), v8a2(0x2)
    0x8a9: v8a9(0x40) = CONST 
    0x8ad: v8ad = SHA3 v89d(0x0), v8a9(0x40)
    0x8af: v8af = SLOAD v8ad
    0x8b2: v8b2 = SUB v8af, v745arg0
    0x8b4: SSTORE v8ad, v8b2
    0x8b5: v8b5(0x3) = CONST 
    0x8b8: MSTORE v8a4(0x20), v8b5(0x3)
    0x8bb: v8bb = SHA3 v89d(0x0), v8a9(0x40)
    0x8bc: v8bc = CALLER 
    0x8be: v8be = AND v899(0xffffffffffffffffffffffffffffffffffffffff), v8bc
    0x8c0: MSTORE v89d(0x0), v8be
    0x8c2: MSTORE v8a4(0x20), v8bb
    0x8c5: v8c5 = SHA3 v89d(0x0), v8a9(0x40)
    0x8c7: v8c7 = SLOAD v8c5
    0x8ca: v8ca = SUB v8c7, v745arg0
    0x8cc: SSTORE v8c5, v8ca
    0x8cf: v8cf = AND v745arg1, v899(0xffffffffffffffffffffffffffffffffffffffff)
    0x8d1: MSTORE v89d(0x0), v8cf
    0x8d2: MSTORE v8a4(0x20), v8a2(0x2)
    0x8d3: v8d3 = SHA3 v89d(0x0), v8a9(0x40)
    0x8d5: v8d5 = SLOAD v8d3
    0x8d7: v8d7 = ADD v745arg0, v8d5
    0x8d9: SSTORE v8d3, v8d7
    0x8da: v8da(0x1) = CONST 
    0x8dc: v8dc(0x199b4) = CONST 
    0x8df: JUMP v8dc(0x199b4)
    0x53372: v53372(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x199b4
    prev=[0x85c], succ=[]
    =================================
    0x199ba: RETURNPRIVATE v745arg3, v8da(0x1)

    Begin block 0x8e0
    prev=[0x856], succ=[0x19a4a]
    =================================
    0x8e2: v8e2(0x0) = CONST 
    0x7a20: v7a20(0x19a4a) = CONST 
    0x7a40: JUMP v7a20(0x19a4a)

    Begin block 0x19a4a
    prev=[0x8e0], succ=[]
    =================================
    0x19a50: RETURNPRIVATE v745arg3, v8e2(0x0)

}

function 0xd6d(vd6darg0, vd6darg1, vd6darg2) private {
    Begin block 0xd6d
    prev=[], succ=[0xd8f, 0xd93]
    =================================
    0xd6e: vd6e(0x1) = CONST 
    0xd70: vd70(0xa0) = CONST 
    0xd72: vd72(0x2) = CONST 
    0xd74: vd74(0x10000000000000000000000000000000000000000) = EXP vd72(0x2), vd70(0xa0)
    0xd75: vd75(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd74(0x10000000000000000000000000000000000000000), vd6e(0x1)
    0xd76: vd76 = CALLER 
    0xd77: vd77 = AND vd76, vd75(0xffffffffffffffffffffffffffffffffffffffff)
    0xd78: vd78(0x0) = CONST 
    0xd7c: MSTORE vd78(0x0), vd77
    0xd7d: vd7d(0x4) = CONST 
    0xd7f: vd7f(0x20) = CONST 
    0xd81: MSTORE vd7f(0x20), vd7d(0x4)
    0xd82: vd82(0x40) = CONST 
    0xd85: vd85 = SHA3 vd78(0x0), vd82(0x40)
    0xd86: vd86 = SLOAD vd85
    0xd87: vd87(0xff) = CONST 
    0xd89: vd89 = AND vd87(0xff), vd86
    0xd8a: vd8a = ISZERO vd89
    0xd8b: vd8b(0xd93) = CONST 
    0xd8e: JUMPI vd8b(0xd93), vd8a

    Begin block 0xd8f
    prev=[0xd6d], succ=[]
    =================================
    0xd8f: vd8f(0x0) = CONST 
    0xd92: REVERT vd8f(0x0), vd8f(0x0)

    Begin block 0xd93
    prev=[0xd6d], succ=[0xdb8, 0xdbc]
    =================================
    0xd94: vd94(0x0) = CONST 
    0xd96: vd96 = SLOAD vd94(0x0)
    0xd97: vd97(0x10000000000000000000000000000000000000000) = CONST 
    0xdae: vdae = DIV vd96, vd97(0x10000000000000000000000000000000000000000)
    0xdaf: vdaf(0xff) = CONST 
    0xdb1: vdb1 = AND vdaf(0xff), vdae
    0xdb2: vdb2 = ISZERO vdb1
    0xdb3: vdb3 = ISZERO vdb2
    0xdb4: vdb4(0xdbc) = CONST 
    0xdb7: JUMPI vdb4(0xdbc), vdb3

    Begin block 0xdb8
    prev=[0xd93], succ=[]
    =================================
    0xdb8: vdb8(0x0) = CONST 
    0xdbb: REVERT vdb8(0x0), vdb8(0x0)

    Begin block 0xdbc
    prev=[0xd93], succ=[0xde0, 0xdfe]
    =================================
    0xdbd: vdbd(0x1) = CONST 
    0xdbf: vdbf(0xa0) = CONST 
    0xdc1: vdc1(0x2) = CONST 
    0xdc3: vdc3(0x10000000000000000000000000000000000000000) = EXP vdc1(0x2), vdbf(0xa0)
    0xdc4: vdc4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdc3(0x10000000000000000000000000000000000000000), vdbd(0x1)
    0xdc5: vdc5 = CALLER 
    0xdc6: vdc6 = AND vdc5, vdc4(0xffffffffffffffffffffffffffffffffffffffff)
    0xdc7: vdc7(0x0) = CONST 
    0xdcb: MSTORE vdc7(0x0), vdc6
    0xdcc: vdcc(0x2) = CONST 
    0xdce: vdce(0x20) = CONST 
    0xdd0: MSTORE vdce(0x20), vdcc(0x2)
    0xdd1: vdd1(0x40) = CONST 
    0xdd4: vdd4 = SHA3 vdc7(0x0), vdd1(0x40)
    0xdd5: vdd5 = SLOAD vdd4
    0xdd8: vdd8 = LT vdd5, vd6darg0
    0xdda: vdda = ISZERO vdd8
    0xddc: vddc(0xdfe) = CONST 
    0xddf: JUMPI vddc(0xdfe), vdd8

    Begin block 0xde0
    prev=[0xdbc], succ=[0xdfe]
    =================================
    0xde1: vde1(0x1) = CONST 
    0xde3: vde3(0xa0) = CONST 
    0xde5: vde5(0x2) = CONST 
    0xde7: vde7(0x10000000000000000000000000000000000000000) = EXP vde5(0x2), vde3(0xa0)
    0xde8: vde8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vde7(0x10000000000000000000000000000000000000000), vde1(0x1)
    0xdea: vdea = AND vd6darg1, vde8(0xffffffffffffffffffffffffffffffffffffffff)
    0xdeb: vdeb(0x0) = CONST 
    0xdef: MSTORE vdeb(0x0), vdea
    0xdf0: vdf0(0x2) = CONST 
    0xdf2: vdf2(0x20) = CONST 
    0xdf4: MSTORE vdf2(0x20), vdf0(0x2)
    0xdf5: vdf5(0x40) = CONST 
    0xdf8: vdf8 = SHA3 vdeb(0x0), vdf5(0x40)
    0xdf9: vdf9 = SLOAD vdf8
    0xdfc: vdfc = ADD vdf9, vd6darg0
    0xdfd: vdfd = GT vdfc, vdf9
    0xac20: vac20(0xdfe) = CONST 
    0xac40: JUMP vac20(0xdfe)

    Begin block 0xdfe
    prev=[0xdbc, 0xde0], succ=[0xe04, 0xe6d]
    =================================
    0xdfe_0x0: vdfe_0 = PHI vdda, vdfd
    0xdff: vdff = ISZERO vdfe_0
    0xe00: ve00(0xe6d) = CONST 
    0xe03: JUMPI ve00(0xe6d), vdff

    Begin block 0xe04
    prev=[0xdfe], succ=[0x199da]
    =================================
    0xe05: ve05(0x1) = CONST 
    0xe07: ve07(0xa0) = CONST 
    0xe09: ve09(0x2) = CONST 
    0xe0b: ve0b(0x10000000000000000000000000000000000000000) = EXP ve09(0x2), ve07(0xa0)
    0xe0c: ve0c(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve0b(0x10000000000000000000000000000000000000000), ve05(0x1)
    0xe0d: ve0d = AND ve0c(0xffffffffffffffffffffffffffffffffffffffff), vd6darg1
    0xe0e: ve0e = CALLER 
    0xe0f: ve0f(0x1) = CONST 
    0xe11: ve11(0xa0) = CONST 
    0xe13: ve13(0x2) = CONST 
    0xe15: ve15(0x10000000000000000000000000000000000000000) = EXP ve13(0x2), ve11(0xa0)
    0xe16: ve16(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve15(0x10000000000000000000000000000000000000000), ve0f(0x1)
    0xe17: ve17 = AND ve16(0xffffffffffffffffffffffffffffffffffffffff), ve0e
    0xe18: ve18(0x0) = CONST 
    0xe1b: ve1b = MLOAD ve18(0x0)
    0xe1c: ve1c(0x20) = CONST 
    0xe1e: ve1e(0xfb6) = CONST 
    0xe26: MSTORE ve18(0x0), ve1b
    0xe28: ve28(0x40) = CONST 
    0xe2a: ve2a = MLOAD ve28(0x40)
    0xe2d: MSTORE ve2a, vd6darg0
    0xe2e: ve2e(0x20) = CONST 
    0xe30: ve30 = ADD ve2e(0x20), ve2a
    0xe31: ve31(0x40) = CONST 
    0xe33: ve33 = MLOAD ve31(0x40)
    0xe36: ve36 = SUB ve30, ve33
    0xe38: LOG3 ve33, ve36, v56f72(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), ve17, ve0d
    0xe3a: ve3a(0x1) = CONST 
    0xe3c: ve3c(0xa0) = CONST 
    0xe3e: ve3e(0x2) = CONST 
    0xe40: ve40(0x10000000000000000000000000000000000000000) = EXP ve3e(0x2), ve3c(0xa0)
    0xe41: ve41(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve40(0x10000000000000000000000000000000000000000), ve3a(0x1)
    0xe42: ve42 = CALLER 
    0xe44: ve44 = AND ve41(0xffffffffffffffffffffffffffffffffffffffff), ve42
    0xe45: ve45(0x0) = CONST 
    0xe49: MSTORE ve45(0x0), ve44
    0xe4a: ve4a(0x2) = CONST 
    0xe4c: ve4c(0x20) = CONST 
    0xe4e: MSTORE ve4c(0x20), ve4a(0x2)
    0xe4f: ve4f(0x40) = CONST 
    0xe53: ve53 = SHA3 ve45(0x0), ve4f(0x40)
    0xe55: ve55 = SLOAD ve53
    0xe58: ve58 = SUB ve55, vd6darg0
    0xe5a: SSTORE ve53, ve58
    0xe5d: ve5d = AND vd6darg1, ve41(0xffffffffffffffffffffffffffffffffffffffff)
    0xe5f: MSTORE ve45(0x0), ve5d
    0xe60: ve60 = SHA3 ve45(0x0), ve4f(0x40)
    0xe62: ve62 = SLOAD ve60
    0xe64: ve64 = ADD vd6darg0, ve62
    0xe66: SSTORE ve60, ve64
    0xe67: ve67(0x1) = CONST 
    0xe69: ve69(0x199da) = CONST 
    0xe6c: JUMP ve69(0x199da)
    0x56f72: v56f72(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x199da
    prev=[0xe04], succ=[]
    =================================
    0x199df: RETURNPRIVATE vd6darg2, ve67(0x1)

    Begin block 0xe6d
    prev=[0xdfe], succ=[0x199ff]
    =================================
    0xe6f: ve6f(0x0) = CONST 
    0xe71: ve71(0x199ff) = CONST 
    0xe74: JUMP ve71(0x199ff)

    Begin block 0x199ff
    prev=[0xe6d], succ=[]
    =================================
    0x19a04: RETURNPRIVATE vd6darg2, ve6f(0x0)

}

function 0xfa6(vfa6arg0, vfa6arg1, vfa6arg2) private {
    Begin block 0xfa6
    prev=[], succ=[0xfb4, 0x19a24]
    =================================
    0xfa7: vfa7(0x0) = CONST 
    0xfab: vfab = ADD vfa6arg0, vfa6arg1
    0xfae: vfae = LT vfab, vfa6arg1
    0xfaf: vfaf = ISZERO vfae
    0xfb0: vfb0(0x19a24) = CONST 
    0xfb3: JUMPI vfb0(0x19a24), vfaf

    Begin block 0xfb4
    prev=[0xfa6], succ=[]
    =================================
    0xfb4: THROW 

    Begin block 0x19a24
    prev=[0xfa6], succ=[]
    =================================
    0x19a2a: RETURNPRIVATE vfa6arg2, vfab

}

