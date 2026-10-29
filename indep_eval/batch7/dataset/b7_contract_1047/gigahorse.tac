// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1047
// Public functions (30):
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   fallback()  [0x00000000]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   isMyWalletLocked_Receive()  [0xe374e8d4]
//   isMyWalletLocked_Send()  [0xfbcc3775]
//   isWalletLocked_Receive(address)  [0x788c4023]
//   isWalletLocked_Send(address)  [0xf1f62f10]
//   lockedWalletInfo(address)  [0xd48b38b7]
//   manoContracts(address)  [0x385ec577]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   registerManoContract(address,bool)  [0x7cf846c9]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAndLockForever(address,uint256)  [0x6a59d0a4]
//   transferAndLockUntil(address,uint256,uint256)  [0x85d544be]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   walletLock(address,uint256,bool,bool)  [0x74ccd7cc]
//   walletLockBoth(address,uint256)  [0x3a1bdc3]
//   walletLockBothForever(address)  [0x2823fbe5]
//   walletUnlock(address)  [0xaf87c366]
// Storage (7 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, type: mapping (uint256 => struct_523)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (6):
//   acceptOwnership() guarded by stor0x4_0_19 [owner/access-guarded]
//   burn(uint256) guarded by 0x1
//   decreaseApproval(address,uint256) guarded by 0x2
//   registerManoContract(address,bool) guarded by stor0x3_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x2
//   transferOwnership(address) guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x614a6]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x4e8a6: v4e8a6(0x614a6) = CONST 
    0x4e8c6: JUMPI v4e8a6(0x614a6), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x61ea6]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x3a1bdc3) = CONST 
    0x3b: v3b = EQ v34, v35(0x3a1bdc3)
    0x4f2a6: v4f2a6(0x61ea6) = CONST 
    0x4f2c6: JUMPI v4f2a6(0x61ea6), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x72ca6]
    =================================
    0x41: v41(0x6fdde03) = CONST 
    0x46: v46 = EQ v41(0x6fdde03), v34
    0x4fca6: v4fca6(0x72ca6) = CONST 
    0x4fcc6: JUMPI v4fca6(0x72ca6), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x628a6]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x506a6: v506a6(0x628a6) = CONST 
    0x506c6: JUMPI v506a6(0x628a6), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x632a6]
    =================================
    0x57: v57(0x18160ddd) = CONST 
    0x5c: v5c = EQ v57(0x18160ddd), v34
    0x510a6: v510a6(0x632a6) = CONST 
    0x510c6: JUMPI v510a6(0x632a6), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x63ca6]
    =================================
    0x62: v62(0x23b872dd) = CONST 
    0x67: v67 = EQ v62(0x23b872dd), v34
    0x51aa6: v51aa6(0x63ca6) = CONST 
    0x51ac6: JUMPI v51aa6(0x63ca6), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x646a6]
    =================================
    0x6d: v6d(0x2823fbe5) = CONST 
    0x72: v72 = EQ v6d(0x2823fbe5), v34
    0x524a6: v524a6(0x646a6) = CONST 
    0x524c6: JUMPI v524a6(0x646a6), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x650a6]
    =================================
    0x78: v78(0x313ce567) = CONST 
    0x7d: v7d = EQ v78(0x313ce567), v34
    0x52ea6: v52ea6(0x650a6) = CONST 
    0x52ec6: JUMPI v52ea6(0x650a6), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x65aa6]
    =================================
    0x83: v83(0x385ec577) = CONST 
    0x88: v88 = EQ v83(0x385ec577), v34
    0x538a6: v538a6(0x65aa6) = CONST 
    0x538c6: JUMPI v538a6(0x65aa6), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x664a6]
    =================================
    0x8e: v8e(0x42966c68) = CONST 
    0x93: v93 = EQ v8e(0x42966c68), v34
    0x542a6: v542a6(0x664a6) = CONST 
    0x542c6: JUMPI v542a6(0x664a6), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x66ea6]
    =================================
    0x99: v99(0x66188463) = CONST 
    0x9e: v9e = EQ v99(0x66188463), v34
    0x54ca6: v54ca6(0x66ea6) = CONST 
    0x54cc6: JUMPI v54ca6(0x66ea6), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x678a6]
    =================================
    0xa4: va4(0x6a59d0a4) = CONST 
    0xa9: va9 = EQ va4(0x6a59d0a4), v34
    0x556a6: v556a6(0x678a6) = CONST 
    0x556c6: JUMPI v556a6(0x678a6), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x682a6]
    =================================
    0xaf: vaf(0x70a08231) = CONST 
    0xb4: vb4 = EQ vaf(0x70a08231), v34
    0x560a6: v560a6(0x682a6) = CONST 
    0x560c6: JUMPI v560a6(0x682a6), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x68ca6]
    =================================
    0xba: vba(0x74ccd7cc) = CONST 
    0xbf: vbf = EQ vba(0x74ccd7cc), v34
    0x56aa6: v56aa6(0x68ca6) = CONST 
    0x56ac6: JUMPI v56aa6(0x68ca6), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x696a6]
    =================================
    0xc5: vc5(0x788c4023) = CONST 
    0xca: vca = EQ vc5(0x788c4023), v34
    0x574a6: v574a6(0x696a6) = CONST 
    0x574c6: JUMPI v574a6(0x696a6), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x6a0a6]
    =================================
    0xd0: vd0(0x79ba5097) = CONST 
    0xd5: vd5 = EQ vd0(0x79ba5097), v34
    0x57ea6: v57ea6(0x6a0a6) = CONST 
    0x57ec6: JUMPI v57ea6(0x6a0a6), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x6aaa6]
    =================================
    0xdb: vdb(0x7cf846c9) = CONST 
    0xe0: ve0 = EQ vdb(0x7cf846c9), v34
    0x588a6: v588a6(0x6aaa6) = CONST 
    0x588c6: JUMPI v588a6(0x6aaa6), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x6b4a6]
    =================================
    0xe6: ve6(0x85d544be) = CONST 
    0xeb: veb = EQ ve6(0x85d544be), v34
    0x592a6: v592a6(0x6b4a6) = CONST 
    0x592c6: JUMPI v592a6(0x6b4a6), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x6bea6]
    =================================
    0xf1: vf1(0x8da5cb5b) = CONST 
    0xf6: vf6 = EQ vf1(0x8da5cb5b), v34
    0x59ca6: v59ca6(0x6bea6) = CONST 
    0x59cc6: JUMPI v59ca6(0x6bea6), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x736a6]
    =================================
    0xfc: vfc(0x95d89b41) = CONST 
    0x101: v101 = EQ vfc(0x95d89b41), v34
    0x5a6a6: v5a6a6(0x736a6) = CONST 
    0x5a6c6: JUMPI v5a6a6(0x736a6), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x6c8a6]
    =================================
    0x107: v107(0xa9059cbb) = CONST 
    0x10c: v10c = EQ v107(0xa9059cbb), v34
    0x5b0a6: v5b0a6(0x6c8a6) = CONST 
    0x5b0c6: JUMPI v5b0a6(0x6c8a6), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x6d2a6]
    =================================
    0x112: v112(0xaf87c366) = CONST 
    0x117: v117 = EQ v112(0xaf87c366), v34
    0x5baa6: v5baa6(0x6d2a6) = CONST 
    0x5bac6: JUMPI v5baa6(0x6d2a6), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x6dca6]
    =================================
    0x11d: v11d(0xd48b38b7) = CONST 
    0x122: v122 = EQ v11d(0xd48b38b7), v34
    0x5c4a6: v5c4a6(0x6dca6) = CONST 
    0x5c4c6: JUMPI v5c4a6(0x6dca6), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x6e6a6]
    =================================
    0x128: v128(0xd4ee1d90) = CONST 
    0x12d: v12d = EQ v128(0xd4ee1d90), v34
    0x5cea6: v5cea6(0x6e6a6) = CONST 
    0x5cec6: JUMPI v5cea6(0x6e6a6), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x6f0a6]
    =================================
    0x133: v133(0xd73dd623) = CONST 
    0x138: v138 = EQ v133(0xd73dd623), v34
    0x5d8a6: v5d8a6(0x6f0a6) = CONST 
    0x5d8c6: JUMPI v5d8a6(0x6f0a6), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x6faa6]
    =================================
    0x13e: v13e(0xdd62ed3e) = CONST 
    0x143: v143 = EQ v13e(0xdd62ed3e), v34
    0x5e2a6: v5e2a6(0x6faa6) = CONST 
    0x5e2c6: JUMPI v5e2a6(0x6faa6), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x153, 0x704a6]
    =================================
    0x149: v149(0xe374e8d4) = CONST 
    0x14e: v14e = EQ v149(0xe374e8d4), v34
    0x5eca6: v5eca6(0x704a6) = CONST 
    0x5ecc6: JUMPI v5eca6(0x704a6), v14e

    Begin block 0x153
    prev=[0x148], succ=[0x15e, 0x70ea6]
    =================================
    0x154: v154(0xf1f62f10) = CONST 
    0x159: v159 = EQ v154(0xf1f62f10), v34
    0x5f6a6: v5f6a6(0x70ea6) = CONST 
    0x5f6c6: JUMPI v5f6a6(0x70ea6), v159

    Begin block 0x15e
    prev=[0x153], succ=[0x169, 0x718a6]
    =================================
    0x15f: v15f(0xf2fde38b) = CONST 
    0x164: v164 = EQ v15f(0xf2fde38b), v34
    0x600a6: v600a6(0x718a6) = CONST 
    0x600c6: JUMPI v600a6(0x718a6), v164

    Begin block 0x169
    prev=[0x15e], succ=[0x614a6, 0x722a6]
    =================================
    0x16a: v16a(0xfbcc3775) = CONST 
    0x16f: v16f = EQ v16a(0xfbcc3775), v34
    0x60aa6: v60aa6(0x722a6) = CONST 
    0x60ac6: JUMPI v60aa6(0x722a6), v16f

    Begin block 0x614a6
    prev=[0x0, 0x169], succ=[]
    =================================
    0x614c6: v614c6(0x174) = CONST 
    0x614e6: CALLPRIVATE v614c6(0x174)

    Begin block 0x722a6
    prev=[0x169], succ=[]
    =================================
    0x722c6: v722c6(0x5ab) = CONST 
    0x722e6: CALLPRIVATE v722c6(0x5ab)

    Begin block 0x718a6
    prev=[0x15e], succ=[]
    =================================
    0x718c6: v718c6(0x58c) = CONST 
    0x718e6: CALLPRIVATE v718c6(0x58c)

    Begin block 0x70ea6
    prev=[0x153], succ=[]
    =================================
    0x70ec6: v70ec6(0x56d) = CONST 
    0x70ee6: CALLPRIVATE v70ec6(0x56d)

    Begin block 0x704a6
    prev=[0x148], succ=[]
    =================================
    0x704c6: v704c6(0x55a) = CONST 
    0x704e6: CALLPRIVATE v704c6(0x55a)

    Begin block 0x6faa6
    prev=[0x13d], succ=[]
    =================================
    0x6fac6: v6fac6(0x535) = CONST 
    0x6fae6: CALLPRIVATE v6fac6(0x535)

    Begin block 0x6f0a6
    prev=[0x132], succ=[]
    =================================
    0x6f0c6: v6f0c6(0x513) = CONST 
    0x6f0e6: CALLPRIVATE v6f0c6(0x513)

    Begin block 0x6e6a6
    prev=[0x127], succ=[]
    =================================
    0x6e6c6: v6e6c6(0x500) = CONST 
    0x6e6e6: CALLPRIVATE v6e6c6(0x500)

    Begin block 0x6dca6
    prev=[0x11c], succ=[]
    =================================
    0x6dcc6: v6dcc6(0x4bb) = CONST 
    0x6dce6: CALLPRIVATE v6dcc6(0x4bb)

    Begin block 0x6d2a6
    prev=[0x111], succ=[]
    =================================
    0x6d2c6: v6d2c6(0x49c) = CONST 
    0x6d2e6: CALLPRIVATE v6d2c6(0x49c)

    Begin block 0x6c8a6
    prev=[0x106], succ=[]
    =================================
    0x6c8c6: v6c8c6(0x47a) = CONST 
    0x6c8e6: CALLPRIVATE v6c8c6(0x47a)

    Begin block 0x736a6
    prev=[0xfb], succ=[]
    =================================
    0x736c6: v736c6(0x16055) = CONST 
    0x736e6: CALLPRIVATE v736c6(0x16055)

    Begin block 0x6bea6
    prev=[0xf0], succ=[]
    =================================
    0x6bec6: v6bec6(0x44b) = CONST 
    0x6bee6: CALLPRIVATE v6bec6(0x44b)

    Begin block 0x6b4a6
    prev=[0xe5], succ=[]
    =================================
    0x6b4c6: v6b4c6(0x426) = CONST 
    0x6b4e6: CALLPRIVATE v6b4c6(0x426)

    Begin block 0x6aaa6
    prev=[0xda], succ=[]
    =================================
    0x6aac6: v6aac6(0x402) = CONST 
    0x6aae6: CALLPRIVATE v6aac6(0x402)

    Begin block 0x6a0a6
    prev=[0xcf], succ=[]
    =================================
    0x6a0c6: v6a0c6(0x3ef) = CONST 
    0x6a0e6: CALLPRIVATE v6a0c6(0x3ef)

    Begin block 0x696a6
    prev=[0xc4], succ=[]
    =================================
    0x696c6: v696c6(0x3b6) = CONST 
    0x696e6: CALLPRIVATE v696c6(0x3b6)

    Begin block 0x68ca6
    prev=[0xb9], succ=[]
    =================================
    0x68cc6: v68cc6(0x38a) = CONST 
    0x68ce6: CALLPRIVATE v68cc6(0x38a)

    Begin block 0x682a6
    prev=[0xae], succ=[]
    =================================
    0x682c6: v682c6(0x36b) = CONST 
    0x682e6: CALLPRIVATE v682c6(0x36b)

    Begin block 0x678a6
    prev=[0xa3], succ=[]
    =================================
    0x678c6: v678c6(0x349) = CONST 
    0x678e6: CALLPRIVATE v678c6(0x349)

    Begin block 0x66ea6
    prev=[0x98], succ=[]
    =================================
    0x66ec6: v66ec6(0x327) = CONST 
    0x66ee6: CALLPRIVATE v66ec6(0x327)

    Begin block 0x664a6
    prev=[0x8d], succ=[]
    =================================
    0x664c6: v664c6(0x311) = CONST 
    0x664e6: CALLPRIVATE v664c6(0x311)

    Begin block 0x65aa6
    prev=[0x82], succ=[]
    =================================
    0x65ac6: v65ac6(0x2f2) = CONST 
    0x65ae6: CALLPRIVATE v65ac6(0x2f2)

    Begin block 0x650a6
    prev=[0x77], succ=[]
    =================================
    0x650c6: v650c6(0x2c9) = CONST 
    0x650e6: CALLPRIVATE v650c6(0x2c9)

    Begin block 0x646a6
    prev=[0x6c], succ=[]
    =================================
    0x646c6: v646c6(0x2aa) = CONST 
    0x646e6: CALLPRIVATE v646c6(0x2aa)

    Begin block 0x63ca6
    prev=[0x61], succ=[]
    =================================
    0x63cc6: v63cc6(0x282) = CONST 
    0x63ce6: CALLPRIVATE v63cc6(0x282)

    Begin block 0x632a6
    prev=[0x56], succ=[]
    =================================
    0x632c6: v632c6(0x25d) = CONST 
    0x632e6: CALLPRIVATE v632c6(0x25d)

    Begin block 0x628a6
    prev=[0x4b], succ=[]
    =================================
    0x628c6: v628c6(0x227) = CONST 
    0x628e6: CALLPRIVATE v628c6(0x227)

    Begin block 0x72ca6
    prev=[0x40], succ=[]
    =================================
    0x72cc6: v72cc6(0x13bec) = CONST 
    0x72ce6: CALLPRIVATE v72cc6(0x13bec)

    Begin block 0x61ea6
    prev=[0xd], succ=[]
    =================================
    0x61ec6: v61ec6(0x179) = CONST 
    0x61ee6: CALLPRIVATE v61ec6(0x179)

}

function 0x1044(v1044arg0) private {
    Begin block 0x1044
    prev=[], succ=[0x1fed3]
    =================================
    0x1045: v1045(0x0) = CONST 
    0x1048: v1048(0x1fed3) = CONST 
    0x104b: v104b = CALLER 
    0x104c: v104c(0xb5c) = CONST 
    0x104f: v104f_0, v104f_1 = CALLPRIVATE v104c(0xb5c), v104b, v1048(0x1fed3)

    Begin block 0x1fed3
    prev=[0x1044], succ=[]
    =================================
    0x1feda: RETURNPRIVATE v1044arg0, v104f_0, v104f_1

}

function 0x1058(v1058arg0, v1058arg1) private {
    Begin block 0x1058
    prev=[], succ=[0x106c, 0x1070]
    =================================
    0x1059: v1059(0x0) = CONST 
    0x105c: v105c(0x1) = CONST 
    0x105e: v105e(0xa0) = CONST 
    0x1060: v1060(0x2) = CONST 
    0x1062: v1062(0x10000000000000000000000000000000000000000) = EXP v1060(0x2), v105e(0xa0)
    0x1063: v1063(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1062(0x10000000000000000000000000000000000000000), v105c(0x1)
    0x1065: v1065 = AND v1058arg0, v1063(0xffffffffffffffffffffffffffffffffffffffff)
    0x1066: v1066 = ISZERO v1065
    0x1067: v1067 = ISZERO v1066
    0x1068: v1068(0x1070) = CONST 
    0x106b: JUMPI v1068(0x1070), v1067

    Begin block 0x106c
    prev=[0x1058], succ=[]
    =================================
    0x106c: v106c(0x0) = CONST 
    0x106f: REVERT v106c(0x0), v106c(0x0)

    Begin block 0x1070
    prev=[0x1058], succ=[0x1093, 0xbc10x1058]
    =================================
    0x1071: v1071(0x1) = CONST 
    0x1073: v1073(0xa0) = CONST 
    0x1075: v1075(0x2) = CONST 
    0x1077: v1077(0x10000000000000000000000000000000000000000) = EXP v1075(0x2), v1073(0xa0)
    0x1078: v1078(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1077(0x10000000000000000000000000000000000000000), v1071(0x1)
    0x107a: v107a = AND v1058arg0, v1078(0xffffffffffffffffffffffffffffffffffffffff)
    0x107b: v107b(0x0) = CONST 
    0x107f: MSTORE v107b(0x0), v107a
    0x1080: v1080(0x5) = CONST 
    0x1082: v1082(0x20) = CONST 
    0x1084: MSTORE v1082(0x20), v1080(0x5)
    0x1085: v1085(0x40) = CONST 
    0x1088: v1088 = SHA3 v107b(0x0), v1085(0x40)
    0x1089: v1089 = SLOAD v1088
    0x108a: v108a = TIMESTAMP 
    0x108c: v108c = GT v1089, v108a
    0x108e: v108e = ISZERO v108c
    0x108f: v108f(0xbc1) = CONST 
    0x1092: JUMPI v108f(0xbc1), v108e

    Begin block 0x1093
    prev=[0x1070], succ=[0x10c0, 0x1fefa]
    =================================
    0x1094: v1094(0x1) = CONST 
    0x1096: v1096(0xa0) = CONST 
    0x1098: v1098(0x2) = CONST 
    0x109a: v109a(0x10000000000000000000000000000000000000000) = EXP v1098(0x2), v1096(0xa0)
    0x109b: v109b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v109a(0x10000000000000000000000000000000000000000), v1094(0x1)
    0x109d: v109d = AND v1058arg0, v109b(0xffffffffffffffffffffffffffffffffffffffff)
    0x109e: v109e(0x0) = CONST 
    0x10a2: MSTORE v109e(0x0), v109d
    0x10a3: v10a3(0x5) = CONST 
    0x10a5: v10a5(0x20) = CONST 
    0x10a7: MSTORE v10a5(0x20), v10a3(0x5)
    0x10a8: v10a8(0x40) = CONST 
    0x10ab: v10ab = SHA3 v109e(0x0), v10a8(0x40)
    0x10ac: v10ac(0x1) = CONST 
    0x10b0: v10b0 = ADD v10ac(0x1), v10ab
    0x10b1: v10b1 = SLOAD v10b0
    0x10b2: v10b2(0xff) = CONST 
    0x10b4: v10b4 = AND v10b2(0xff), v10b1
    0x10b5: v10b5 = ISZERO v10b4
    0x10b6: v10b6 = ISZERO v10b5
    0x10b7: v10b7 = EQ v10b6, v10ac(0x1)
    0x10bb: v10bb = ISZERO v10b7
    0x10bc: v10bc(0x1fefa) = CONST 
    0x10bf: JUMPI v10bc(0x1fefa), v10bb

    Begin block 0x10c0
    prev=[0x1093], succ=[0x27318]
    =================================
    0x10c1: v10c1(0x1) = CONST 
    0x10c3: v10c3(0xa0) = CONST 
    0x10c5: v10c5(0x2) = CONST 
    0x10c7: v10c7(0x10000000000000000000000000000000000000000) = EXP v10c5(0x2), v10c3(0xa0)
    0x10c8: v10c8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10c7(0x10000000000000000000000000000000000000000), v10c1(0x1)
    0x10ca: v10ca = AND v1058arg0, v10c8(0xffffffffffffffffffffffffffffffffffffffff)
    0x10cb: v10cb(0x0) = CONST 
    0x10cf: MSTORE v10cb(0x0), v10ca
    0x10d0: v10d0(0x5) = CONST 
    0x10d2: v10d2(0x20) = CONST 
    0x10d4: MSTORE v10d2(0x20), v10d0(0x5)
    0x10d5: v10d5(0x40) = CONST 
    0x10d8: v10d8 = SHA3 v10cb(0x0), v10d5(0x40)
    0x10d9: v10d9 = SLOAD v10d8
    0x10da: v10da(0x27318) = CONST 
    0x10dd: JUMP v10da(0x27318)

    Begin block 0x27318
    prev=[0x10c0], succ=[]
    =================================
    0x2731c: RETURNPRIVATE v1058arg1, v10d9, v10b7

    Begin block 0x1fefa
    prev=[0x1093], succ=[0x2743f]
    =================================
    0x1fefc: v1fefc(0x0) = CONST 
    0x272d8: v272d8(0x2743f) = CONST 
    0x272f8: JUMP v272d8(0x2743f)

    Begin block 0x2743f
    prev=[0x1fefa], succ=[]
    =================================
    0x27443: RETURNPRIVATE v1058arg1, v1fefc(0x0), v10b7

    Begin block 0xbc10x1058
    prev=[0x1070], succ=[0xbca0x1058, 0x189b40x1058]
    =================================
    0xbc50x1058: v1058bc5 = ISZERO v108c
    0xbc60x1058: v1058bc6(0x189b4) = CONST 
    0xbc90x1058: JUMPI v1058bc6(0x189b4), v1058bc5

    Begin block 0xbca0x1058
    prev=[0xbc10x1058], succ=[0x1fdd20x1058]
    =================================
    0xbcb0x1058: v1058bcb(0x1) = CONST 
    0xbcd0x1058: v1058bcd(0xa0) = CONST 
    0xbcf0x1058: v1058bcf(0x2) = CONST 
    0xbd10x1058: v1058bd1(0x10000000000000000000000000000000000000000) = EXP v1058bcf(0x2), v1058bcd(0xa0)
    0xbd20x1058: v1058bd2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1058bd1(0x10000000000000000000000000000000000000000), v1058bcb(0x1)
    0xbd40x1058: v1058bd4 = AND v1058arg0, v1058bd2(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd50x1058: v1058bd5(0x0) = CONST 
    0xbd90x1058: MSTORE v1058bd5(0x0), v1058bd4
    0xbda0x1058: v1058bda(0x5) = CONST 
    0xbdc0x1058: v1058bdc(0x20) = CONST 
    0xbde0x1058: MSTORE v1058bdc(0x20), v1058bda(0x5)
    0xbdf0x1058: v1058bdf(0x40) = CONST 
    0xbe20x1058: v1058be2 = SHA3 v1058bd5(0x0), v1058bdf(0x40)
    0xbe30x1058: v1058be3 = SLOAD v1058be2
    0xbe40x1058: v1058be4(0x1fdd2) = CONST 
    0xbe70x1058: JUMP v1058be4(0x1fdd2)

    Begin block 0x1fdd20x1058
    prev=[0xbca0x1058], succ=[]
    =================================
    0x1fdd60x1058: RETURNPRIVATE v1058arg1, v1058be3, v108c

    Begin block 0x189b40x1058
    prev=[0xbc10x1058], succ=[0x273f60x1058]
    =================================
    0x189b60x1058: v1058189b6(0x0) = CONST 
    0x1fd920x1058: v10581fd92(0x273f6) = CONST 
    0x1fdb20x1058: JUMP v10581fd92(0x273f6)

    Begin block 0x273f60x1058
    prev=[0x189b40x1058], succ=[]
    =================================
    0x273fa0x1058: RETURNPRIVATE v1058arg1, v1058189b6(0x0), v108c

}

function 0x1179(v1179arg0) private {
    Begin block 0x1179
    prev=[], succ=[0x2733c]
    =================================
    0x117a: v117a(0x0) = CONST 
    0x117d: v117d(0x2733c) = CONST 
    0x1180: v1180 = CALLER 
    0x1181: v1181(0x1058) = CONST 
    0x1184: v1184_0, v1184_1 = CALLPRIVATE v1181(0x1058), v1180, v117d(0x2733c)

    Begin block 0x2733c
    prev=[0x1179], succ=[]
    =================================
    0x27343: RETURNPRIVATE v1179arg0, v1184_0, v1184_1

}

function 0x1185(v1185arg0, v1185arg1, v1185arg2) private {
    Begin block 0x1185
    prev=[], succ=[0x1190, 0x1191]
    =================================
    0x1186: v1186(0x0) = CONST 
    0x118a: v118a = GT v1185arg0, v1185arg1
    0x118b: v118b = ISZERO v118a
    0x118c: v118c(0x1191) = CONST 
    0x118f: JUMPI v118c(0x1191), v118b

    Begin block 0x1190
    prev=[0x1185], succ=[]
    =================================
    0x1190: THROW 

    Begin block 0x1191
    prev=[0x1185], succ=[]
    =================================
    0x1194: v1194 = SUB v1185arg1, v1185arg0
    0x1196: RETURNPRIVATE v1185arg2, v1194

}

function 0x1197(v1197arg0, v1197arg1, v1197arg2) private {
    Begin block 0x1197
    prev=[], succ=[0x11a5, 0x11a6]
    =================================
    0x1198: v1198(0x0) = CONST 
    0x119c: v119c = ADD v1197arg0, v1197arg1
    0x119f: v119f = LT v119c, v1197arg1
    0x11a0: v11a0 = ISZERO v119f
    0x11a1: v11a1(0x11a6) = CONST 
    0x11a4: JUMPI v11a1(0x11a6), v11a0

    Begin block 0x11a5
    prev=[0x1197], succ=[]
    =================================
    0x11a5: THROW 

    Begin block 0x11a6
    prev=[0x1197], succ=[]
    =================================
    0x11ac: RETURNPRIVATE v1197arg2, v119c

}

function 0x11ad(v11adarg0, v11adarg1, v11adarg2) private {
    Begin block 0x11ad
    prev=[], succ=[0x11c0, 0x11c4]
    =================================
    0x11ae: v11ae(0x0) = CONST 
    0x11b0: v11b0(0x1) = CONST 
    0x11b2: v11b2(0xa0) = CONST 
    0x11b4: v11b4(0x2) = CONST 
    0x11b6: v11b6(0x10000000000000000000000000000000000000000) = EXP v11b4(0x2), v11b2(0xa0)
    0x11b7: v11b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11b6(0x10000000000000000000000000000000000000000), v11b0(0x1)
    0x11b9: v11b9 = AND v11adarg1, v11b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x11ba: v11ba = ISZERO v11b9
    0x11bb: v11bb = ISZERO v11ba
    0x11bc: v11bc(0x11c4) = CONST 
    0x11bf: JUMPI v11bc(0x11c4), v11bb

    Begin block 0x11c0
    prev=[0x11ad], succ=[]
    =================================
    0x11c0: v11c0(0x0) = CONST 
    0x11c3: REVERT v11c0(0x0), v11c0(0x0)

    Begin block 0x11c4
    prev=[0x11ad], succ=[0x11e5, 0x11e9]
    =================================
    0x11c5: v11c5(0x1) = CONST 
    0x11c7: v11c7(0xa0) = CONST 
    0x11c9: v11c9(0x2) = CONST 
    0x11cb: v11cb(0x10000000000000000000000000000000000000000) = EXP v11c9(0x2), v11c7(0xa0)
    0x11cc: v11cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11cb(0x10000000000000000000000000000000000000000), v11c5(0x1)
    0x11cd: v11cd = CALLER 
    0x11ce: v11ce = AND v11cd, v11cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x11cf: v11cf(0x0) = CONST 
    0x11d3: MSTORE v11cf(0x0), v11ce
    0x11d4: v11d4(0x1) = CONST 
    0x11d6: v11d6(0x20) = CONST 
    0x11d8: MSTORE v11d6(0x20), v11d4(0x1)
    0x11d9: v11d9(0x40) = CONST 
    0x11dc: v11dc = SHA3 v11cf(0x0), v11d9(0x40)
    0x11dd: v11dd = SLOAD v11dc
    0x11df: v11df = GT v11adarg0, v11dd
    0x11e0: v11e0 = ISZERO v11df
    0x11e1: v11e1(0x11e9) = CONST 
    0x11e4: JUMPI v11e1(0x11e9), v11e0

    Begin block 0x11e5
    prev=[0x11c4], succ=[]
    =================================
    0x11e5: v11e5(0x0) = CONST 
    0x11e8: REVERT v11e5(0x0), v11e5(0x0)

    Begin block 0x11e9
    prev=[0x11c4], succ=[0x1212]
    =================================
    0x11ea: v11ea(0x1) = CONST 
    0x11ec: v11ec(0xa0) = CONST 
    0x11ee: v11ee(0x2) = CONST 
    0x11f0: v11f0(0x10000000000000000000000000000000000000000) = EXP v11ee(0x2), v11ec(0xa0)
    0x11f1: v11f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11f0(0x10000000000000000000000000000000000000000), v11ea(0x1)
    0x11f2: v11f2 = CALLER 
    0x11f3: v11f3 = AND v11f2, v11f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x11f4: v11f4(0x0) = CONST 
    0x11f8: MSTORE v11f4(0x0), v11f3
    0x11f9: v11f9(0x1) = CONST 
    0x11fb: v11fb(0x20) = CONST 
    0x11fd: MSTORE v11fb(0x20), v11f9(0x1)
    0x11fe: v11fe(0x40) = CONST 
    0x1201: v1201 = SHA3 v11f4(0x0), v11fe(0x40)
    0x1202: v1202 = SLOAD v1201
    0x1203: v1203(0x1212) = CONST 
    0x1208: v1208(0xffffffff) = CONST 
    0x120d: v120d(0x1185) = CONST 
    0x1210: v1210(0x1185) = AND v120d(0x1185), v1208(0xffffffff)
    0x1211: v1211_0 = CALLPRIVATE v1210(0x1185), v11adarg0, v1202, v1203(0x1212)

    Begin block 0x1212
    prev=[0x11e9], succ=[0x1247]
    =================================
    0x1213: v1213(0x1) = CONST 
    0x1215: v1215(0xa0) = CONST 
    0x1217: v1217(0x2) = CONST 
    0x1219: v1219(0x10000000000000000000000000000000000000000) = EXP v1217(0x2), v1215(0xa0)
    0x121a: v121a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1219(0x10000000000000000000000000000000000000000), v1213(0x1)
    0x121b: v121b = CALLER 
    0x121d: v121d = AND v121a(0xffffffffffffffffffffffffffffffffffffffff), v121b
    0x121e: v121e(0x0) = CONST 
    0x1222: MSTORE v121e(0x0), v121d
    0x1223: v1223(0x1) = CONST 
    0x1225: v1225(0x20) = CONST 
    0x1227: MSTORE v1225(0x20), v1223(0x1)
    0x1228: v1228(0x40) = CONST 
    0x122c: v122c = SHA3 v121e(0x0), v1228(0x40)
    0x1230: SSTORE v122c, v1211_0
    0x1233: v1233 = AND v11adarg1, v121a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1235: MSTORE v121e(0x0), v1233
    0x1236: v1236 = SHA3 v121e(0x0), v1228(0x40)
    0x1237: v1237 = SLOAD v1236
    0x1238: v1238(0x1247) = CONST 
    0x123d: v123d(0xffffffff) = CONST 
    0x1242: v1242(0x1197) = CONST 
    0x1245: v1245(0x1197) = AND v1242(0x1197), v123d(0xffffffff)
    0x1246: v1246_0 = CALLPRIVATE v1245(0x1197), v11adarg0, v1237, v1238(0x1247)

    Begin block 0x1247
    prev=[0x1212], succ=[]
    =================================
    0x1248: v1248(0x1) = CONST 
    0x124a: v124a(0xa0) = CONST 
    0x124c: v124c(0x2) = CONST 
    0x124e: v124e(0x10000000000000000000000000000000000000000) = EXP v124c(0x2), v124a(0xa0)
    0x124f: v124f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v124e(0x10000000000000000000000000000000000000000), v1248(0x1)
    0x1252: v1252 = AND v11adarg1, v124f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1253: v1253(0x0) = CONST 
    0x1257: MSTORE v1253(0x0), v1252
    0x1258: v1258(0x1) = CONST 
    0x125a: v125a(0x20) = CONST 
    0x125c: MSTORE v125a(0x20), v1258(0x1)
    0x125d: v125d(0x40) = CONST 
    0x1262: v1262 = SHA3 v1253(0x0), v125d(0x40)
    0x1266: SSTORE v1262, v1246_0
    0x1268: v1268 = CALLER 
    0x126b: v126b = AND v124f(0xffffffffffffffffffffffffffffffffffffffff), v1268
    0x126d: v126d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1291: v1291 = MLOAD v125d(0x40)
    0x1294: MSTORE v1291, v11adarg0
    0x1295: v1295(0x20) = CONST 
    0x1297: v1297 = ADD v1295(0x20), v1291
    0x1298: v1298(0x40) = CONST 
    0x129a: v129a = MLOAD v1298(0x40)
    0x129d: v129d = SUB v1297, v129a
    0x129f: LOG3 v129a, v129d, v126d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v126b, v1252
    0x12a1: v12a1(0x1) = CONST 
    0x12a7: RETURNPRIVATE v11adarg2, v12a1(0x1)

}

function name()() public {
    Begin block 0x13bec
    prev=[], succ=[0x26060x13bec]
    =================================
    0x16015: v16015(0x2606) = CONST 
    0x16035: JUMP v16015(0x2606)

    Begin block 0x26060x13bec
    prev=[0x13bec], succ=[0x1a40x13bec, 0x1a80x13bec]
    =================================
    0x19e0x13bec: v13bec19e = CALLVALUE 
    0x19f0x13bec: v13bec19f = ISZERO v13bec19e
    0x1a00x13bec: v13bec1a0(0x1a8) = CONST 
    0x1a30x13bec: JUMPI v13bec1a0(0x1a8), v13bec19f

    Begin block 0x1a40x13bec
    prev=[0x26060x13bec], succ=[]
    =================================
    0x1a40x13bec: v13bec1a4(0x0) = CONST 
    0x1a70x13bec: REVERT v13bec1a4(0x0), v13bec1a4(0x0)

    Begin block 0x1a80x13bec
    prev=[0x26060x13bec], succ=[0x5ea0x13bec]
    =================================
    0x1a90x13bec: v13bec1a9(0x1b0) = CONST 
    0x1ac0x13bec: v13bec1ac(0x5ea) = CONST 
    0x1af0x13bec: JUMP v13bec1ac(0x5ea)

    Begin block 0x5ea0x13bec
    prev=[0x1a80x13bec], succ=[0x1b00x13bec]
    =================================
    0x5eb0x13bec: v13bec5eb(0x40) = CONST 
    0x5ee0x13bec: v13bec5ee = MLOAD v13bec5eb(0x40)
    0x5f10x13bec: v13bec5f1 = ADD v13bec5ee, v13bec5eb(0x40)
    0x5f20x13bec: v13bec5f2(0x40) = CONST 
    0x5f40x13bec: MSTORE v13bec5f2(0x40), v13bec5f1
    0x5f50x13bec: v13bec5f5(0x4) = CONST 
    0x5f80x13bec: MSTORE v13bec5ee, v13bec5f5(0x4)
    0x5f90x13bec: v13bec5f9(0x4150495300000000000000000000000000000000000000000000000000000000) = CONST 
    0x61a0x13bec: v13bec61a(0x20) = CONST 
    0x61d0x13bec: v13bec61d = ADD v13bec5ee, v13bec61a(0x20)
    0x61e0x13bec: MSTORE v13bec61d, v13bec5f9(0x4150495300000000000000000000000000000000000000000000000000000000)
    0x6200x13bec: JUMP v13bec1a9(0x1b0)

    Begin block 0x1b00x13bec
    prev=[0x5ea0x13bec], succ=[0x1d40x13bec]
    =================================
    0x1b10x13bec: v13bec1b1(0x40) = CONST 
    0x1b30x13bec: v13bec1b3 = MLOAD v13bec1b1(0x40)
    0x1b40x13bec: v13bec1b4(0x20) = CONST 
    0x1b80x13bec: MSTORE v13bec1b3, v13bec1b4(0x20)
    0x1bc0x13bec: v13bec1bc = ADD v13bec1b3, v13bec1b4(0x20)
    0x1c00x13bec: v13bec1c0 = MLOAD v13bec5ee
    0x1c20x13bec: MSTORE v13bec1bc, v13bec1c0
    0x1c30x13bec: v13bec1c3(0x20) = CONST 
    0x1c50x13bec: v13bec1c5 = ADD v13bec1c3(0x20), v13bec1bc
    0x1c90x13bec: v13bec1c9 = MLOAD v13bec5ee
    0x1cb0x13bec: v13bec1cb(0x20) = CONST 
    0x1cd0x13bec: v13bec1cd = ADD v13bec1cb(0x20), v13bec5ee
    0x1d20x13bec: v13bec1d2(0x0) = CONST 
    0x2fc60x13bec: v13bec2fc6(0x1d4) = CONST 
    0x2fe60x13bec: JUMP v13bec2fc6(0x1d4)

    Begin block 0x1d40x13bec
    prev=[0x1dd0x13bec, 0x1b00x13bec], succ=[0x1dd0x13bec, 0x1ec0x13bec]
    =================================
    0x1d40x13bec_0x0: v1d413bec_0 = PHI v13bec1d2(0x0), v13bec1e7
    0x1d70x13bec: v13bec1d7 = LT v1d413bec_0, v13bec1c9
    0x1d80x13bec: v13bec1d8 = ISZERO v13bec1d7
    0x1d90x13bec: v13bec1d9(0x1ec) = CONST 
    0x1dc0x13bec: JUMPI v13bec1d9(0x1ec), v13bec1d8

    Begin block 0x1dd0x13bec
    prev=[0x1d40x13bec], succ=[0x1d40x13bec]
    =================================
    0x1dd0x13bec_0x0: v1dd13bec_0 = PHI v13bec1d2(0x0), v13bec1e7
    0x1df0x13bec: v13bec1df = ADD v13bec1cd, v1dd13bec_0
    0x1e00x13bec: v13bec1e0 = MLOAD v13bec1df
    0x1e30x13bec: v13bec1e3 = ADD v1dd13bec_0, v13bec1c5
    0x1e40x13bec: MSTORE v13bec1e3, v13bec1e0
    0x1e50x13bec: v13bec1e5(0x20) = CONST 
    0x1e70x13bec: v13bec1e7 = ADD v13bec1e5(0x20), v1dd13bec_0
    0x1e80x13bec: v13bec1e8(0x1d4) = CONST 
    0x1eb0x13bec: JUMP v13bec1e8(0x1d4)

    Begin block 0x1ec0x13bec
    prev=[0x1d40x13bec], succ=[0x2000x13bec, 0x2190x13bec]
    =================================
    0x1f50x13bec: v13bec1f5 = ADD v13bec1c9, v13bec1c5
    0x1f70x13bec: v13bec1f7(0x1f) = CONST 
    0x1f90x13bec: v13bec1f9 = AND v13bec1f7(0x1f), v13bec1c9
    0x1fb0x13bec: v13bec1fb = ISZERO v13bec1f9
    0x1fc0x13bec: v13bec1fc(0x219) = CONST 
    0x1ff0x13bec: JUMPI v13bec1fc(0x219), v13bec1fb

    Begin block 0x2000x13bec
    prev=[0x1ec0x13bec], succ=[0x2190x13bec]
    =================================
    0x2020x13bec: v13bec202 = SUB v13bec1f5, v13bec1f9
    0x2040x13bec: v13bec204 = MLOAD v13bec202
    0x2050x13bec: v13bec205(0x1) = CONST 
    0x2080x13bec: v13bec208(0x20) = CONST 
    0x20a0x13bec: v13bec20a = SUB v13bec208(0x20), v13bec1f9
    0x20b0x13bec: v13bec20b(0x100) = CONST 
    0x20e0x13bec: v13bec20e = EXP v13bec20b(0x100), v13bec20a
    0x20f0x13bec: v13bec20f = SUB v13bec20e, v13bec205(0x1)
    0x2100x13bec: v13bec210 = NOT v13bec20f
    0x2110x13bec: v13bec211 = AND v13bec210, v13bec204
    0x2130x13bec: MSTORE v13bec202, v13bec211
    0x2140x13bec: v13bec214(0x20) = CONST 
    0x2160x13bec: v13bec216 = ADD v13bec214(0x20), v13bec202
    0x39c60x13bec: v13bec39c6(0x219) = CONST 
    0x39e60x13bec: JUMP v13bec39c6(0x219)

    Begin block 0x2190x13bec
    prev=[0x1ec0x13bec, 0x2000x13bec], succ=[]
    =================================
    0x2190x13bec_0x1: v21913bec_1 = PHI v13bec1f5, v13bec216
    0x21f0x13bec: v13bec21f(0x40) = CONST 
    0x2210x13bec: v13bec221 = MLOAD v13bec21f(0x40)
    0x2240x13bec: v13bec224 = SUB v21913bec_1, v13bec221
    0x2260x13bec: RETURN v13bec221, v13bec224

}

function symbol()() public {
    Begin block 0x16055
    prev=[], succ=[0x26060x16055]
    =================================
    0x1847e: v1847e(0x2606) = CONST 
    0x1849e: JUMP v1847e(0x2606)

    Begin block 0x26060x16055
    prev=[0x16055], succ=[0x1a40x16055, 0x1a80x16055]
    =================================
    0x19e0x16055: v1605519e = CALLVALUE 
    0x19f0x16055: v1605519f = ISZERO v1605519e
    0x1a00x16055: v160551a0(0x1a8) = CONST 
    0x1a30x16055: JUMPI v160551a0(0x1a8), v1605519f

    Begin block 0x1a40x16055
    prev=[0x26060x16055], succ=[]
    =================================
    0x1a40x16055: v160551a4(0x0) = CONST 
    0x1a70x16055: REVERT v160551a4(0x0), v160551a4(0x0)

    Begin block 0x1a80x16055
    prev=[0x26060x16055], succ=[0x5ea0x16055]
    =================================
    0x1a90x16055: v160551a9(0x1b0) = CONST 
    0x1ac0x16055: v160551ac(0x5ea) = CONST 
    0x1af0x16055: JUMP v160551ac(0x5ea)

    Begin block 0x5ea0x16055
    prev=[0x1a80x16055], succ=[0x1b00x16055]
    =================================
    0x5eb0x16055: v160555eb(0x40) = CONST 
    0x5ee0x16055: v160555ee = MLOAD v160555eb(0x40)
    0x5f10x16055: v160555f1 = ADD v160555ee, v160555eb(0x40)
    0x5f20x16055: v160555f2(0x40) = CONST 
    0x5f40x16055: MSTORE v160555f2(0x40), v160555f1
    0x5f50x16055: v160555f5(0x4) = CONST 
    0x5f80x16055: MSTORE v160555ee, v160555f5(0x4)
    0x5f90x16055: v160555f9(0x4150495300000000000000000000000000000000000000000000000000000000) = CONST 
    0x61a0x16055: v1605561a(0x20) = CONST 
    0x61d0x16055: v1605561d = ADD v160555ee, v1605561a(0x20)
    0x61e0x16055: MSTORE v1605561d, v160555f9(0x4150495300000000000000000000000000000000000000000000000000000000)
    0x6200x16055: JUMP v160551a9(0x1b0)

    Begin block 0x1b00x16055
    prev=[0x5ea0x16055], succ=[0x1d40x16055]
    =================================
    0x1b10x16055: v160551b1(0x40) = CONST 
    0x1b30x16055: v160551b3 = MLOAD v160551b1(0x40)
    0x1b40x16055: v160551b4(0x20) = CONST 
    0x1b80x16055: MSTORE v160551b3, v160551b4(0x20)
    0x1bc0x16055: v160551bc = ADD v160551b3, v160551b4(0x20)
    0x1c00x16055: v160551c0 = MLOAD v160555ee
    0x1c20x16055: MSTORE v160551bc, v160551c0
    0x1c30x16055: v160551c3(0x20) = CONST 
    0x1c50x16055: v160551c5 = ADD v160551c3(0x20), v160551bc
    0x1c90x16055: v160551c9 = MLOAD v160555ee
    0x1cb0x16055: v160551cb(0x20) = CONST 
    0x1cd0x16055: v160551cd = ADD v160551cb(0x20), v160555ee
    0x1d20x16055: v160551d2(0x0) = CONST 
    0x2fc60x16055: v160552fc6(0x1d4) = CONST 
    0x2fe60x16055: JUMP v160552fc6(0x1d4)

    Begin block 0x1d40x16055
    prev=[0x1dd0x16055, 0x1b00x16055], succ=[0x1ec0x16055, 0x1dd0x16055]
    =================================
    0x1d40x16055_0x0: v1d416055_0 = PHI v160551e7, v160551d2(0x0)
    0x1d70x16055: v160551d7 = LT v1d416055_0, v160551c9
    0x1d80x16055: v160551d8 = ISZERO v160551d7
    0x1d90x16055: v160551d9(0x1ec) = CONST 
    0x1dc0x16055: JUMPI v160551d9(0x1ec), v160551d8

    Begin block 0x1ec0x16055
    prev=[0x1d40x16055], succ=[0x2000x16055, 0x2190x16055]
    =================================
    0x1f50x16055: v160551f5 = ADD v160551c9, v160551c5
    0x1f70x16055: v160551f7(0x1f) = CONST 
    0x1f90x16055: v160551f9 = AND v160551f7(0x1f), v160551c9
    0x1fb0x16055: v160551fb = ISZERO v160551f9
    0x1fc0x16055: v160551fc(0x219) = CONST 
    0x1ff0x16055: JUMPI v160551fc(0x219), v160551fb

    Begin block 0x2000x16055
    prev=[0x1ec0x16055], succ=[0x2190x16055]
    =================================
    0x2020x16055: v16055202 = SUB v160551f5, v160551f9
    0x2040x16055: v16055204 = MLOAD v16055202
    0x2050x16055: v16055205(0x1) = CONST 
    0x2080x16055: v16055208(0x20) = CONST 
    0x20a0x16055: v1605520a = SUB v16055208(0x20), v160551f9
    0x20b0x16055: v1605520b(0x100) = CONST 
    0x20e0x16055: v1605520e = EXP v1605520b(0x100), v1605520a
    0x20f0x16055: v1605520f = SUB v1605520e, v16055205(0x1)
    0x2100x16055: v16055210 = NOT v1605520f
    0x2110x16055: v16055211 = AND v16055210, v16055204
    0x2130x16055: MSTORE v16055202, v16055211
    0x2140x16055: v16055214(0x20) = CONST 
    0x2160x16055: v16055216 = ADD v16055214(0x20), v16055202
    0x39c60x16055: v1605539c6(0x219) = CONST 
    0x39e60x16055: JUMP v1605539c6(0x219)

    Begin block 0x2190x16055
    prev=[0x1ec0x16055, 0x2000x16055], succ=[]
    =================================
    0x2190x16055_0x1: v21916055_1 = PHI v16055216, v160551f5
    0x21f0x16055: v1605521f(0x40) = CONST 
    0x2210x16055: v16055221 = MLOAD v1605521f(0x40)
    0x2240x16055: v16055224 = SUB v21916055_1, v16055221
    0x2260x16055: RETURN v16055221, v16055224

    Begin block 0x1dd0x16055
    prev=[0x1d40x16055], succ=[0x1d40x16055]
    =================================
    0x1dd0x16055_0x0: v1dd16055_0 = PHI v160551e7, v160551d2(0x0)
    0x1df0x16055: v160551df = ADD v160551cd, v1dd16055_0
    0x1e00x16055: v160551e0 = MLOAD v160551df
    0x1e30x16055: v160551e3 = ADD v1dd16055_0, v160551c5
    0x1e40x16055: MSTORE v160551e3, v160551e0
    0x1e50x16055: v160551e5(0x20) = CONST 
    0x1e70x16055: v160551e7 = ADD v160551e5(0x20), v1dd16055_0
    0x1e80x16055: v160551e8(0x1d4) = CONST 
    0x1eb0x16055: JUMP v160551e8(0x1d4)

}

function fallback()() public {
    Begin block 0x174
    prev=[], succ=[]
    =================================
    0x175: v175(0x0) = CONST 
    0x178: REVERT v175(0x0), v175(0x0)

}

function walletLockBoth(address,uint256)() public {
    Begin block 0x179
    prev=[], succ=[0x180, 0x184]
    =================================
    0x17a: v17a = CALLVALUE 
    0x17b: v17b = ISZERO v17a
    0x17c: v17c(0x184) = CONST 
    0x17f: JUMPI v17c(0x184), v17b

    Begin block 0x180
    prev=[0x179], succ=[]
    =================================
    0x180: v180(0x0) = CONST 
    0x183: REVERT v180(0x0), v180(0x0)

    Begin block 0x184
    prev=[0x179], succ=[0x184be]
    =================================
    0x185: v185(0x184be) = CONST 
    0x188: v188(0x1) = CONST 
    0x18a: v18a(0xa0) = CONST 
    0x18c: v18c(0x2) = CONST 
    0x18e: v18e(0x10000000000000000000000000000000000000000) = EXP v18c(0x2), v18a(0xa0)
    0x18f: v18f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18e(0x10000000000000000000000000000000000000000), v188(0x1)
    0x190: v190(0x4) = CONST 
    0x192: v192 = CALLDATALOAD v190(0x4)
    0x193: v193 = AND v192, v18f(0xffffffffffffffffffffffffffffffffffffffff)
    0x194: v194(0x24) = CONST 
    0x196: v196 = CALLDATALOAD v194(0x24)
    0x197: v197(0x5be) = CONST 
    0x19a: CALLPRIVATE v197(0x5be), v196, v193, v185(0x184be)

    Begin block 0x184be
    prev=[0x184], succ=[]
    =================================
    0x184bf: STOP 

}

function approve(address,uint256)() public {
    Begin block 0x227
    prev=[], succ=[0x22e, 0x232]
    =================================
    0x228: v228 = CALLVALUE 
    0x229: v229 = ISZERO v228
    0x22a: v22a(0x232) = CONST 
    0x22d: JUMPI v22a(0x232), v229

    Begin block 0x22e
    prev=[0x227], succ=[]
    =================================
    0x22e: v22e(0x0) = CONST 
    0x231: REVERT v22e(0x0), v22e(0x0)

    Begin block 0x232
    prev=[0x227], succ=[0x184df]
    =================================
    0x233: v233(0x184df) = CONST 
    0x236: v236(0x1) = CONST 
    0x238: v238(0xa0) = CONST 
    0x23a: v23a(0x2) = CONST 
    0x23c: v23c(0x10000000000000000000000000000000000000000) = EXP v23a(0x2), v238(0xa0)
    0x23d: v23d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23c(0x10000000000000000000000000000000000000000), v236(0x1)
    0x23e: v23e(0x4) = CONST 
    0x240: v240 = CALLDATALOAD v23e(0x4)
    0x241: v241 = AND v240, v23d(0xffffffffffffffffffffffffffffffffffffffff)
    0x242: v242(0x24) = CONST 
    0x244: v244 = CALLDATALOAD v242(0x24)
    0x245: v245(0x621) = CONST 
    0x248: v248_0 = CALLPRIVATE v245(0x621), v244, v241, v233(0x184df)

    Begin block 0x184df
    prev=[0x232], succ=[]
    =================================
    0x184e0: v184e0(0x40) = CONST 
    0x184e2: v184e2 = MLOAD v184e0(0x40)
    0x184e4: v184e4 = ISZERO v248_0
    0x184e5: v184e5 = ISZERO v184e4
    0x184e7: MSTORE v184e2, v184e5
    0x184e8: v184e8(0x20) = CONST 
    0x184ea: v184ea = ADD v184e8(0x20), v184e2
    0x184eb: v184eb(0x40) = CONST 
    0x184ed: v184ed = MLOAD v184eb(0x40)
    0x184f0: v184f0 = SUB v184ea, v184ed
    0x184f2: RETURN v184ed, v184f0

}

function totalSupply()() public {
    Begin block 0x25d
    prev=[], succ=[0x264, 0x268]
    =================================
    0x25e: v25e = CALLVALUE 
    0x25f: v25f = ISZERO v25e
    0x260: v260(0x268) = CONST 
    0x263: JUMPI v260(0x268), v25f

    Begin block 0x264
    prev=[0x25d], succ=[]
    =================================
    0x264: v264(0x0) = CONST 
    0x267: REVERT v264(0x0), v264(0x0)

    Begin block 0x268
    prev=[0x25d], succ=[0x68e]
    =================================
    0x269: v269(0x18512) = CONST 
    0x26c: v26c(0x68e) = CONST 
    0x26f: JUMP v26c(0x68e)

    Begin block 0x68e
    prev=[0x268], succ=[0x18512]
    =================================
    0x68f: v68f(0x0) = CONST 
    0x691: v691 = SLOAD v68f(0x0)
    0x693: JUMP v269(0x18512)

    Begin block 0x18512
    prev=[0x68e], succ=[]
    =================================
    0x18513: v18513(0x40) = CONST 
    0x18515: v18515 = MLOAD v18513(0x40)
    0x18518: MSTORE v18515, v691
    0x18519: v18519(0x20) = CONST 
    0x1851b: v1851b = ADD v18519(0x20), v18515
    0x1851c: v1851c(0x40) = CONST 
    0x1851e: v1851e = MLOAD v1851c(0x40)
    0x18521: v18521 = SUB v1851b, v1851e
    0x18523: RETURN v1851e, v18521

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x282
    prev=[], succ=[0x289, 0x28d]
    =================================
    0x283: v283 = CALLVALUE 
    0x284: v284 = ISZERO v283
    0x285: v285(0x28d) = CONST 
    0x288: JUMPI v285(0x28d), v284

    Begin block 0x289
    prev=[0x282], succ=[]
    =================================
    0x289: v289(0x0) = CONST 
    0x28c: REVERT v289(0x0), v289(0x0)

    Begin block 0x28d
    prev=[0x282], succ=[0x694]
    =================================
    0x28e: v28e(0x18543) = CONST 
    0x291: v291(0x1) = CONST 
    0x293: v293(0xa0) = CONST 
    0x295: v295(0x2) = CONST 
    0x297: v297(0x10000000000000000000000000000000000000000) = EXP v295(0x2), v293(0xa0)
    0x298: v298(0xffffffffffffffffffffffffffffffffffffffff) = SUB v297(0x10000000000000000000000000000000000000000), v291(0x1)
    0x299: v299(0x4) = CONST 
    0x29b: v29b = CALLDATALOAD v299(0x4)
    0x29d: v29d = AND v298(0xffffffffffffffffffffffffffffffffffffffff), v29b
    0x29f: v29f(0x24) = CONST 
    0x2a1: v2a1 = CALLDATALOAD v29f(0x24)
    0x2a2: v2a2 = AND v2a1, v298(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a3: v2a3(0x44) = CONST 
    0x2a5: v2a5 = CALLDATALOAD v2a3(0x44)
    0x2a6: v2a6(0x694) = CONST 
    0x2a9: JUMP v2a6(0x694)

    Begin block 0x694
    prev=[0x28d], succ=[0x6a7, 0x6ab]
    =================================
    0x695: v695(0x0) = CONST 
    0x697: v697(0x1) = CONST 
    0x699: v699(0xa0) = CONST 
    0x69b: v69b(0x2) = CONST 
    0x69d: v69d(0x10000000000000000000000000000000000000000) = EXP v69b(0x2), v699(0xa0)
    0x69e: v69e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v69d(0x10000000000000000000000000000000000000000), v697(0x1)
    0x6a0: v6a0 = AND v2a2, v69e(0xffffffffffffffffffffffffffffffffffffffff)
    0x6a1: v6a1 = ISZERO v6a0
    0x6a2: v6a2 = ISZERO v6a1
    0x6a3: v6a3(0x6ab) = CONST 
    0x6a6: JUMPI v6a3(0x6ab), v6a2

    Begin block 0x6a7
    prev=[0x694], succ=[]
    =================================
    0x6a7: v6a7(0x0) = CONST 
    0x6aa: REVERT v6a7(0x0), v6a7(0x0)

    Begin block 0x6ab
    prev=[0x694], succ=[0x6cc, 0x6d0]
    =================================
    0x6ac: v6ac(0x1) = CONST 
    0x6ae: v6ae(0xa0) = CONST 
    0x6b0: v6b0(0x2) = CONST 
    0x6b2: v6b2(0x10000000000000000000000000000000000000000) = EXP v6b0(0x2), v6ae(0xa0)
    0x6b3: v6b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b2(0x10000000000000000000000000000000000000000), v6ac(0x1)
    0x6b5: v6b5 = AND v29d, v6b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x6b6: v6b6(0x0) = CONST 
    0x6ba: MSTORE v6b6(0x0), v6b5
    0x6bb: v6bb(0x1) = CONST 
    0x6bd: v6bd(0x20) = CONST 
    0x6bf: MSTORE v6bd(0x20), v6bb(0x1)
    0x6c0: v6c0(0x40) = CONST 
    0x6c3: v6c3 = SHA3 v6b6(0x0), v6c0(0x40)
    0x6c4: v6c4 = SLOAD v6c3
    0x6c6: v6c6 = GT v2a5, v6c4
    0x6c7: v6c7 = ISZERO v6c6
    0x6c8: v6c8(0x6d0) = CONST 
    0x6cb: JUMPI v6c8(0x6d0), v6c7

    Begin block 0x6cc
    prev=[0x6ab], succ=[]
    =================================
    0x6cc: v6cc(0x0) = CONST 
    0x6cf: REVERT v6cc(0x0), v6cc(0x0)

    Begin block 0x6d0
    prev=[0x6ab], succ=[0x6ff, 0x703]
    =================================
    0x6d1: v6d1(0x1) = CONST 
    0x6d3: v6d3(0xa0) = CONST 
    0x6d5: v6d5(0x2) = CONST 
    0x6d7: v6d7(0x10000000000000000000000000000000000000000) = EXP v6d5(0x2), v6d3(0xa0)
    0x6d8: v6d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d7(0x10000000000000000000000000000000000000000), v6d1(0x1)
    0x6db: v6db = AND v29d, v6d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x6dc: v6dc(0x0) = CONST 
    0x6e0: MSTORE v6dc(0x0), v6db
    0x6e1: v6e1(0x2) = CONST 
    0x6e3: v6e3(0x20) = CONST 
    0x6e7: MSTORE v6e3(0x20), v6e1(0x2)
    0x6e8: v6e8(0x40) = CONST 
    0x6ec: v6ec = SHA3 v6dc(0x0), v6e8(0x40)
    0x6ed: v6ed = CALLER 
    0x6f0: v6f0 = AND v6d8(0xffffffffffffffffffffffffffffffffffffffff), v6ed
    0x6f2: MSTORE v6dc(0x0), v6f0
    0x6f5: MSTORE v6e3(0x20), v6ec
    0x6f6: v6f6 = SHA3 v6dc(0x0), v6e8(0x40)
    0x6f7: v6f7 = SLOAD v6f6
    0x6f9: v6f9 = GT v2a5, v6f7
    0x6fa: v6fa = ISZERO v6f9
    0x6fb: v6fb(0x703) = CONST 
    0x6fe: JUMPI v6fb(0x703), v6fa

    Begin block 0x6ff
    prev=[0x6d0], succ=[]
    =================================
    0x6ff: v6ff(0x0) = CONST 
    0x702: REVERT v6ff(0x0), v6ff(0x0)

    Begin block 0x703
    prev=[0x6d0], succ=[0x72c]
    =================================
    0x704: v704(0x1) = CONST 
    0x706: v706(0xa0) = CONST 
    0x708: v708(0x2) = CONST 
    0x70a: v70a(0x10000000000000000000000000000000000000000) = EXP v708(0x2), v706(0xa0)
    0x70b: v70b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v70a(0x10000000000000000000000000000000000000000), v704(0x1)
    0x70d: v70d = AND v29d, v70b(0xffffffffffffffffffffffffffffffffffffffff)
    0x70e: v70e(0x0) = CONST 
    0x712: MSTORE v70e(0x0), v70d
    0x713: v713(0x1) = CONST 
    0x715: v715(0x20) = CONST 
    0x717: MSTORE v715(0x20), v713(0x1)
    0x718: v718(0x40) = CONST 
    0x71b: v71b = SHA3 v70e(0x0), v718(0x40)
    0x71c: v71c = SLOAD v71b
    0x71d: v71d(0x72c) = CONST 
    0x722: v722(0xffffffff) = CONST 
    0x727: v727(0x1185) = CONST 
    0x72a: v72a(0x1185) = AND v727(0x1185), v722(0xffffffff)
    0x72b: v72b_0 = CALLPRIVATE v72a(0x1185), v2a5, v71c, v71d(0x72c)

    Begin block 0x72c
    prev=[0x703], succ=[0x761]
    =================================
    0x72d: v72d(0x1) = CONST 
    0x72f: v72f(0xa0) = CONST 
    0x731: v731(0x2) = CONST 
    0x733: v733(0x10000000000000000000000000000000000000000) = EXP v731(0x2), v72f(0xa0)
    0x734: v734(0xffffffffffffffffffffffffffffffffffffffff) = SUB v733(0x10000000000000000000000000000000000000000), v72d(0x1)
    0x737: v737 = AND v29d, v734(0xffffffffffffffffffffffffffffffffffffffff)
    0x738: v738(0x0) = CONST 
    0x73c: MSTORE v738(0x0), v737
    0x73d: v73d(0x1) = CONST 
    0x73f: v73f(0x20) = CONST 
    0x741: MSTORE v73f(0x20), v73d(0x1)
    0x742: v742(0x40) = CONST 
    0x746: v746 = SHA3 v738(0x0), v742(0x40)
    0x74a: SSTORE v746, v72b_0
    0x74d: v74d = AND v2a2, v734(0xffffffffffffffffffffffffffffffffffffffff)
    0x74f: MSTORE v738(0x0), v74d
    0x750: v750 = SHA3 v738(0x0), v742(0x40)
    0x751: v751 = SLOAD v750
    0x752: v752(0x761) = CONST 
    0x757: v757(0xffffffff) = CONST 
    0x75c: v75c(0x1197) = CONST 
    0x75f: v75f(0x1197) = AND v75c(0x1197), v757(0xffffffff)
    0x760: v760_0 = CALLPRIVATE v75f(0x1197), v2a5, v751, v752(0x761)

    Begin block 0x761
    prev=[0x72c], succ=[0x7a9]
    =================================
    0x762: v762(0x1) = CONST 
    0x764: v764(0xa0) = CONST 
    0x766: v766(0x2) = CONST 
    0x768: v768(0x10000000000000000000000000000000000000000) = EXP v766(0x2), v764(0xa0)
    0x769: v769(0xffffffffffffffffffffffffffffffffffffffff) = SUB v768(0x10000000000000000000000000000000000000000), v762(0x1)
    0x76c: v76c = AND v2a2, v769(0xffffffffffffffffffffffffffffffffffffffff)
    0x76d: v76d(0x0) = CONST 
    0x771: MSTORE v76d(0x0), v76c
    0x772: v772(0x1) = CONST 
    0x774: v774(0x20) = CONST 
    0x778: MSTORE v774(0x20), v772(0x1)
    0x779: v779(0x40) = CONST 
    0x77d: v77d = SHA3 v76d(0x0), v779(0x40)
    0x781: SSTORE v77d, v760_0
    0x784: v784 = AND v769(0xffffffffffffffffffffffffffffffffffffffff), v29d
    0x786: MSTORE v76d(0x0), v784
    0x787: v787(0x2) = CONST 
    0x78a: MSTORE v774(0x20), v787(0x2)
    0x78d: v78d = SHA3 v76d(0x0), v779(0x40)
    0x78e: v78e = CALLER 
    0x791: v791 = AND v769(0xffffffffffffffffffffffffffffffffffffffff), v78e
    0x793: MSTORE v76d(0x0), v791
    0x797: MSTORE v774(0x20), v78d
    0x798: v798 = SHA3 v76d(0x0), v779(0x40)
    0x799: v799 = SLOAD v798
    0x79a: v79a(0x7a9) = CONST 
    0x79f: v79f(0xffffffff) = CONST 
    0x7a4: v7a4(0x1185) = CONST 
    0x7a7: v7a7(0x1185) = AND v7a4(0x1185), v79f(0xffffffff)
    0x7a8: v7a8_0 = CALLPRIVATE v7a7(0x1185), v2a5, v799, v79a(0x7a9)

    Begin block 0x7a9
    prev=[0x761], succ=[0x18543]
    =================================
    0x7aa: v7aa(0x1) = CONST 
    0x7ac: v7ac(0xa0) = CONST 
    0x7ae: v7ae(0x2) = CONST 
    0x7b0: v7b0(0x10000000000000000000000000000000000000000) = EXP v7ae(0x2), v7ac(0xa0)
    0x7b1: v7b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b0(0x10000000000000000000000000000000000000000), v7aa(0x1)
    0x7b4: v7b4 = AND v29d, v7b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b5: v7b5(0x0) = CONST 
    0x7b9: MSTORE v7b5(0x0), v7b4
    0x7ba: v7ba(0x2) = CONST 
    0x7bc: v7bc(0x20) = CONST 
    0x7c0: MSTORE v7bc(0x20), v7ba(0x2)
    0x7c1: v7c1(0x40) = CONST 
    0x7c5: v7c5 = SHA3 v7b5(0x0), v7c1(0x40)
    0x7c6: v7c6 = CALLER 
    0x7c8: v7c8 = AND v7b1(0xffffffffffffffffffffffffffffffffffffffff), v7c6
    0x7ca: MSTORE v7b5(0x0), v7c8
    0x7cd: MSTORE v7bc(0x20), v7c5
    0x7d1: v7d1 = SHA3 v7b5(0x0), v7c1(0x40)
    0x7d5: SSTORE v7d1, v7a8_0
    0x7d8: v7d8 = AND v2a2, v7b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x7da: v7da(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x7fe: v7fe = MLOAD v7c1(0x40)
    0x801: MSTORE v7fe, v2a5
    0x802: v802(0x20) = CONST 
    0x804: v804 = ADD v802(0x20), v7fe
    0x805: v805(0x40) = CONST 
    0x807: v807 = MLOAD v805(0x40)
    0x80a: v80a = SUB v804, v807
    0x80c: LOG3 v807, v80a, v7da(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v7b4, v7d8
    0x80e: v80e(0x1) = CONST 
    0x815: JUMP v28e(0x18543)

    Begin block 0x18543
    prev=[0x7a9], succ=[]
    =================================
    0x18544: v18544(0x40) = CONST 
    0x18546: v18546 = MLOAD v18544(0x40)
    0x18548: v18548 = ISZERO v80e(0x1)
    0x18549: v18549 = ISZERO v18548
    0x1854b: MSTORE v18546, v18549
    0x1854c: v1854c(0x20) = CONST 
    0x1854e: v1854e = ADD v1854c(0x20), v18546
    0x1854f: v1854f(0x40) = CONST 
    0x18551: v18551 = MLOAD v1854f(0x40)
    0x18554: v18554 = SUB v1854e, v18551
    0x18556: RETURN v18551, v18554

}

function walletLockBothForever(address)() public {
    Begin block 0x2aa
    prev=[], succ=[0x2b1, 0x2b5]
    =================================
    0x2ab: v2ab = CALLVALUE 
    0x2ac: v2ac = ISZERO v2ab
    0x2ad: v2ad(0x2b5) = CONST 
    0x2b0: JUMPI v2ad(0x2b5), v2ac

    Begin block 0x2b1
    prev=[0x2aa], succ=[]
    =================================
    0x2b1: v2b1(0x0) = CONST 
    0x2b4: REVERT v2b1(0x0), v2b1(0x0)

    Begin block 0x2b5
    prev=[0x2aa], succ=[0x18576]
    =================================
    0x2b6: v2b6(0x18576) = CONST 
    0x2b9: v2b9(0x1) = CONST 
    0x2bb: v2bb(0xa0) = CONST 
    0x2bd: v2bd(0x2) = CONST 
    0x2bf: v2bf(0x10000000000000000000000000000000000000000) = EXP v2bd(0x2), v2bb(0xa0)
    0x2c0: v2c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bf(0x10000000000000000000000000000000000000000), v2b9(0x1)
    0x2c1: v2c1(0x4) = CONST 
    0x2c3: v2c3 = CALLDATALOAD v2c1(0x4)
    0x2c4: v2c4 = AND v2c3, v2c0(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c5: v2c5(0x816) = CONST 
    0x2c8: CALLPRIVATE v2c5(0x816), v2c4, v2b6(0x18576)

    Begin block 0x18576
    prev=[0x2b5], succ=[]
    =================================
    0x18577: STOP 

}

function decimals()() public {
    Begin block 0x2c9
    prev=[], succ=[0x2d0, 0x2d4]
    =================================
    0x2ca: v2ca = CALLVALUE 
    0x2cb: v2cb = ISZERO v2ca
    0x2cc: v2cc(0x2d4) = CONST 
    0x2cf: JUMPI v2cc(0x2d4), v2cb

    Begin block 0x2d0
    prev=[0x2c9], succ=[]
    =================================
    0x2d0: v2d0(0x0) = CONST 
    0x2d3: REVERT v2d0(0x0), v2d0(0x0)

    Begin block 0x2d4
    prev=[0x2c9], succ=[0x846]
    =================================
    0x2d5: v2d5(0x2dc) = CONST 
    0x2d8: v2d8(0x846) = CONST 
    0x2db: JUMP v2d8(0x846)

    Begin block 0x846
    prev=[0x2d4], succ=[0x2dc]
    =================================
    0x847: v847(0x12) = CONST 
    0x84a: JUMP v2d5(0x2dc)

    Begin block 0x2dc
    prev=[0x846], succ=[]
    =================================
    0x2dd: v2dd(0x40) = CONST 
    0x2df: v2df = MLOAD v2dd(0x40)
    0x2e0: v2e0(0xff) = CONST 
    0x2e4: v2e4 = AND v847(0x12), v2e0(0xff)
    0x2e6: MSTORE v2df, v2e4
    0x2e7: v2e7(0x20) = CONST 
    0x2e9: v2e9 = ADD v2e7(0x20), v2df
    0x2ea: v2ea(0x40) = CONST 
    0x2ec: v2ec = MLOAD v2ea(0x40)
    0x2ef: v2ef = SUB v2e9, v2ec
    0x2f1: RETURN v2ec, v2ef

}

function manoContracts(address)() public {
    Begin block 0x2f2
    prev=[], succ=[0x2f9, 0x2fd]
    =================================
    0x2f3: v2f3 = CALLVALUE 
    0x2f4: v2f4 = ISZERO v2f3
    0x2f5: v2f5(0x2fd) = CONST 
    0x2f8: JUMPI v2f5(0x2fd), v2f4

    Begin block 0x2f9
    prev=[0x2f2], succ=[]
    =================================
    0x2f9: v2f9(0x0) = CONST 
    0x2fc: REVERT v2f9(0x0), v2f9(0x0)

    Begin block 0x2fd
    prev=[0x2f2], succ=[0x84b]
    =================================
    0x2fe: v2fe(0x18597) = CONST 
    0x301: v301(0x1) = CONST 
    0x303: v303(0xa0) = CONST 
    0x305: v305(0x2) = CONST 
    0x307: v307(0x10000000000000000000000000000000000000000) = EXP v305(0x2), v303(0xa0)
    0x308: v308(0xffffffffffffffffffffffffffffffffffffffff) = SUB v307(0x10000000000000000000000000000000000000000), v301(0x1)
    0x309: v309(0x4) = CONST 
    0x30b: v30b = CALLDATALOAD v309(0x4)
    0x30c: v30c = AND v30b, v308(0xffffffffffffffffffffffffffffffffffffffff)
    0x30d: v30d(0x84b) = CONST 
    0x310: JUMP v30d(0x84b)

    Begin block 0x84b
    prev=[0x2fd], succ=[0x18597]
    =================================
    0x84c: v84c(0x6) = CONST 
    0x84e: v84e(0x20) = CONST 
    0x850: MSTORE v84e(0x20), v84c(0x6)
    0x851: v851(0x0) = CONST 
    0x855: MSTORE v851(0x0), v30c
    0x856: v856(0x40) = CONST 
    0x859: v859 = SHA3 v851(0x0), v856(0x40)
    0x85a: v85a = SLOAD v859
    0x85b: v85b(0xff) = CONST 
    0x85d: v85d = AND v85b(0xff), v85a
    0x85f: JUMP v2fe(0x18597)

    Begin block 0x18597
    prev=[0x84b], succ=[]
    =================================
    0x18598: v18598(0x40) = CONST 
    0x1859a: v1859a = MLOAD v18598(0x40)
    0x1859c: v1859c = ISZERO v85d
    0x1859d: v1859d = ISZERO v1859c
    0x1859f: MSTORE v1859a, v1859d
    0x185a0: v185a0(0x20) = CONST 
    0x185a2: v185a2 = ADD v185a0(0x20), v1859a
    0x185a3: v185a3(0x40) = CONST 
    0x185a5: v185a5 = MLOAD v185a3(0x40)
    0x185a8: v185a8 = SUB v185a2, v185a5
    0x185aa: RETURN v185a5, v185a8

}

function burn(uint256)() public {
    Begin block 0x311
    prev=[], succ=[0x318, 0x31c]
    =================================
    0x312: v312 = CALLVALUE 
    0x313: v313 = ISZERO v312
    0x314: v314(0x31c) = CONST 
    0x317: JUMPI v314(0x31c), v313

    Begin block 0x318
    prev=[0x311], succ=[]
    =================================
    0x318: v318(0x0) = CONST 
    0x31b: REVERT v318(0x0), v318(0x0)

    Begin block 0x31c
    prev=[0x311], succ=[0x860]
    =================================
    0x31d: v31d(0x185ca) = CONST 
    0x320: v320(0x4) = CONST 
    0x322: v322 = CALLDATALOAD v320(0x4)
    0x323: v323(0x860) = CONST 
    0x326: JUMP v323(0x860)

    Begin block 0x860
    prev=[0x31c], succ=[0x881, 0x885]
    =================================
    0x861: v861(0x1) = CONST 
    0x863: v863(0xa0) = CONST 
    0x865: v865(0x2) = CONST 
    0x867: v867(0x10000000000000000000000000000000000000000) = EXP v865(0x2), v863(0xa0)
    0x868: v868(0xffffffffffffffffffffffffffffffffffffffff) = SUB v867(0x10000000000000000000000000000000000000000), v861(0x1)
    0x869: v869 = CALLER 
    0x86a: v86a = AND v869, v868(0xffffffffffffffffffffffffffffffffffffffff)
    0x86b: v86b(0x0) = CONST 
    0x86f: MSTORE v86b(0x0), v86a
    0x870: v870(0x1) = CONST 
    0x872: v872(0x20) = CONST 
    0x874: MSTORE v872(0x20), v870(0x1)
    0x875: v875(0x40) = CONST 
    0x878: v878 = SHA3 v86b(0x0), v875(0x40)
    0x879: v879 = SLOAD v878
    0x87b: v87b = GT v322, v879
    0x87c: v87c = ISZERO v87b
    0x87d: v87d(0x885) = CONST 
    0x880: JUMPI v87d(0x885), v87c

    Begin block 0x881
    prev=[0x860], succ=[]
    =================================
    0x881: v881(0x0) = CONST 
    0x884: REVERT v881(0x0), v881(0x0)

    Begin block 0x885
    prev=[0x860], succ=[0x890, 0x894]
    =================================
    0x886: v886(0x0) = CONST 
    0x888: v888 = SLOAD v886(0x0)
    0x88a: v88a = GT v322, v888
    0x88b: v88b = ISZERO v88a
    0x88c: v88c(0x894) = CONST 
    0x88f: JUMPI v88c(0x894), v88b

    Begin block 0x890
    prev=[0x885], succ=[]
    =================================
    0x890: v890(0x0) = CONST 
    0x893: REVERT v890(0x0), v890(0x0)

    Begin block 0x894
    prev=[0x885], succ=[0x185ca]
    =================================
    0x896: v896 = CALLER 
    0x897: v897(0x1) = CONST 
    0x899: v899(0xa0) = CONST 
    0x89b: v89b(0x2) = CONST 
    0x89d: v89d(0x10000000000000000000000000000000000000000) = EXP v89b(0x2), v899(0xa0)
    0x89e: v89e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v89d(0x10000000000000000000000000000000000000000), v897(0x1)
    0x8a0: v8a0 = AND v896, v89e(0xffffffffffffffffffffffffffffffffffffffff)
    0x8a1: v8a1(0x0) = CONST 
    0x8a5: MSTORE v8a1(0x0), v8a0
    0x8a6: v8a6(0x1) = CONST 
    0x8a8: v8a8(0x20) = CONST 
    0x8aa: MSTORE v8a8(0x20), v8a6(0x1)
    0x8ab: v8ab(0x40) = CONST 
    0x8af: v8af = SHA3 v8a1(0x0), v8ab(0x40)
    0x8b1: v8b1 = SLOAD v8af
    0x8b4: v8b4 = SUB v8b1, v322
    0x8b6: SSTORE v8af, v8b4
    0x8b8: v8b8 = SLOAD v8a1(0x0)
    0x8bb: v8bb = SUB v8b8, v322
    0x8be: SSTORE v8a1(0x0), v8bb
    0x8bf: v8bf(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x8e3: v8e3 = MLOAD v8ab(0x40)
    0x8e6: MSTORE v8e3, v322
    0x8e7: v8e7(0x20) = CONST 
    0x8e9: v8e9 = ADD v8e7(0x20), v8e3
    0x8ea: v8ea(0x40) = CONST 
    0x8ec: v8ec = MLOAD v8ea(0x40)
    0x8ef: v8ef = SUB v8e9, v8ec
    0x8f1: LOG2 v8ec, v8ef, v8bf(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v8a0
    0x8f4: JUMP v31d(0x185ca)

    Begin block 0x185ca
    prev=[0x894], succ=[]
    =================================
    0x185cb: STOP 

}

function decreaseApproval(address,uint256)() public {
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
    prev=[0x327], succ=[0x8f5]
    =================================
    0x333: v333(0x185eb) = CONST 
    0x336: v336(0x1) = CONST 
    0x338: v338(0xa0) = CONST 
    0x33a: v33a(0x2) = CONST 
    0x33c: v33c(0x10000000000000000000000000000000000000000) = EXP v33a(0x2), v338(0xa0)
    0x33d: v33d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v33c(0x10000000000000000000000000000000000000000), v336(0x1)
    0x33e: v33e(0x4) = CONST 
    0x340: v340 = CALLDATALOAD v33e(0x4)
    0x341: v341 = AND v340, v33d(0xffffffffffffffffffffffffffffffffffffffff)
    0x342: v342(0x24) = CONST 
    0x344: v344 = CALLDATALOAD v342(0x24)
    0x345: v345(0x8f5) = CONST 
    0x348: JUMP v345(0x8f5)

    Begin block 0x8f5
    prev=[0x332], succ=[0x926, 0x952]
    =================================
    0x8f6: v8f6(0x1) = CONST 
    0x8f8: v8f8(0xa0) = CONST 
    0x8fa: v8fa(0x2) = CONST 
    0x8fc: v8fc(0x10000000000000000000000000000000000000000) = EXP v8fa(0x2), v8f8(0xa0)
    0x8fd: v8fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8fc(0x10000000000000000000000000000000000000000), v8f6(0x1)
    0x8fe: v8fe = CALLER 
    0x900: v900 = AND v8fd(0xffffffffffffffffffffffffffffffffffffffff), v8fe
    0x901: v901(0x0) = CONST 
    0x905: MSTORE v901(0x0), v900
    0x906: v906(0x2) = CONST 
    0x908: v908(0x20) = CONST 
    0x90c: MSTORE v908(0x20), v906(0x2)
    0x90d: v90d(0x40) = CONST 
    0x911: v911 = SHA3 v901(0x0), v90d(0x40)
    0x914: v914 = AND v341, v8fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x916: MSTORE v901(0x0), v914
    0x919: MSTORE v908(0x20), v911
    0x91c: v91c = SHA3 v901(0x0), v90d(0x40)
    0x91d: v91d = SLOAD v91c
    0x920: v920 = GT v344, v91d
    0x921: v921 = ISZERO v920
    0x922: v922(0x952) = CONST 
    0x925: JUMPI v922(0x952), v921

    Begin block 0x926
    prev=[0x8f5], succ=[0x989]
    =================================
    0x926: v926(0x1) = CONST 
    0x928: v928(0xa0) = CONST 
    0x92a: v92a(0x2) = CONST 
    0x92c: v92c(0x10000000000000000000000000000000000000000) = EXP v92a(0x2), v928(0xa0)
    0x92d: v92d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v92c(0x10000000000000000000000000000000000000000), v926(0x1)
    0x92e: v92e = CALLER 
    0x930: v930 = AND v92d(0xffffffffffffffffffffffffffffffffffffffff), v92e
    0x931: v931(0x0) = CONST 
    0x935: MSTORE v931(0x0), v930
    0x936: v936(0x2) = CONST 
    0x938: v938(0x20) = CONST 
    0x93c: MSTORE v938(0x20), v936(0x2)
    0x93d: v93d(0x40) = CONST 
    0x941: v941 = SHA3 v931(0x0), v93d(0x40)
    0x944: v944 = AND v341, v92d(0xffffffffffffffffffffffffffffffffffffffff)
    0x946: MSTORE v931(0x0), v944
    0x949: MSTORE v938(0x20), v941
    0x94c: v94c = SHA3 v931(0x0), v93d(0x40)
    0x94d: SSTORE v94c, v931(0x0)
    0x94e: v94e(0x989) = CONST 
    0x951: JUMP v94e(0x989)

    Begin block 0x989
    prev=[0x926, 0x962], succ=[0x185eb]
    =================================
    0x98a: v98a(0x1) = CONST 
    0x98c: v98c(0xa0) = CONST 
    0x98e: v98e(0x2) = CONST 
    0x990: v990(0x10000000000000000000000000000000000000000) = EXP v98e(0x2), v98c(0xa0)
    0x991: v991(0xffffffffffffffffffffffffffffffffffffffff) = SUB v990(0x10000000000000000000000000000000000000000), v98a(0x1)
    0x992: v992 = CALLER 
    0x994: v994 = AND v991(0xffffffffffffffffffffffffffffffffffffffff), v992
    0x995: v995(0x0) = CONST 
    0x999: MSTORE v995(0x0), v994
    0x99a: v99a(0x2) = CONST 
    0x99c: v99c(0x20) = CONST 
    0x9a0: MSTORE v99c(0x20), v99a(0x2)
    0x9a1: v9a1(0x40) = CONST 
    0x9a5: v9a5 = SHA3 v995(0x0), v9a1(0x40)
    0x9a8: v9a8 = AND v341, v991(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ab: MSTORE v995(0x0), v9a8
    0x9af: MSTORE v99c(0x20), v9a5
    0x9b3: v9b3 = SHA3 v995(0x0), v9a1(0x40)
    0x9b4: v9b4 = SLOAD v9b3
    0x9b5: v9b5(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x9d7: v9d7 = MLOAD v9a1(0x40)
    0x9da: MSTORE v9d7, v9b4
    0x9db: v9db(0x20) = CONST 
    0x9dd: v9dd = ADD v9db(0x20), v9d7
    0x9de: v9de(0x40) = CONST 
    0x9e0: v9e0 = MLOAD v9de(0x40)
    0x9e3: v9e3 = SUB v9dd, v9e0
    0x9e5: LOG3 v9e0, v9e3, v9b5(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v994, v9a8
    0x9e7: v9e7(0x1) = CONST 
    0x9ee: JUMP v333(0x185eb)

    Begin block 0x185eb
    prev=[0x989], succ=[]
    =================================
    0x185ec: v185ec(0x40) = CONST 
    0x185ee: v185ee = MLOAD v185ec(0x40)
    0x185f0: v185f0 = ISZERO v9e7(0x1)
    0x185f1: v185f1 = ISZERO v185f0
    0x185f3: MSTORE v185ee, v185f1
    0x185f4: v185f4(0x20) = CONST 
    0x185f6: v185f6 = ADD v185f4(0x20), v185ee
    0x185f7: v185f7(0x40) = CONST 
    0x185f9: v185f9 = MLOAD v185f7(0x40)
    0x185fc: v185fc = SUB v185f6, v185f9
    0x185fe: RETURN v185f9, v185fc

    Begin block 0x952
    prev=[0x8f5], succ=[0x962]
    =================================
    0x953: v953(0x962) = CONST 
    0x958: v958(0xffffffff) = CONST 
    0x95d: v95d(0x1185) = CONST 
    0x960: v960(0x1185) = AND v95d(0x1185), v958(0xffffffff)
    0x961: v961_0 = CALLPRIVATE v960(0x1185), v344, v91d, v953(0x962)

    Begin block 0x962
    prev=[0x952], succ=[0x989]
    =================================
    0x963: v963(0x1) = CONST 
    0x965: v965(0xa0) = CONST 
    0x967: v967(0x2) = CONST 
    0x969: v969(0x10000000000000000000000000000000000000000) = EXP v967(0x2), v965(0xa0)
    0x96a: v96a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v969(0x10000000000000000000000000000000000000000), v963(0x1)
    0x96b: v96b = CALLER 
    0x96d: v96d = AND v96a(0xffffffffffffffffffffffffffffffffffffffff), v96b
    0x96e: v96e(0x0) = CONST 
    0x972: MSTORE v96e(0x0), v96d
    0x973: v973(0x2) = CONST 
    0x975: v975(0x20) = CONST 
    0x979: MSTORE v975(0x20), v973(0x2)
    0x97a: v97a(0x40) = CONST 
    0x97e: v97e = SHA3 v96e(0x0), v97a(0x40)
    0x981: v981 = AND v341, v96a(0xffffffffffffffffffffffffffffffffffffffff)
    0x983: MSTORE v96e(0x0), v981
    0x986: MSTORE v975(0x20), v97e
    0x987: v987 = SHA3 v96e(0x0), v97a(0x40)
    0x988: SSTORE v987, v961_0
    0x4dc6: v4dc6(0x989) = CONST 
    0x4de6: JUMP v4dc6(0x989)

}

function transferAndLockForever(address,uint256)() public {
    Begin block 0x349
    prev=[], succ=[0x350, 0x354]
    =================================
    0x34a: v34a = CALLVALUE 
    0x34b: v34b = ISZERO v34a
    0x34c: v34c(0x354) = CONST 
    0x34f: JUMPI v34c(0x354), v34b

    Begin block 0x350
    prev=[0x349], succ=[]
    =================================
    0x350: v350(0x0) = CONST 
    0x353: REVERT v350(0x0), v350(0x0)

    Begin block 0x354
    prev=[0x349], succ=[0x1861e]
    =================================
    0x355: v355(0x1861e) = CONST 
    0x358: v358(0x1) = CONST 
    0x35a: v35a(0xa0) = CONST 
    0x35c: v35c(0x2) = CONST 
    0x35e: v35e(0x10000000000000000000000000000000000000000) = EXP v35c(0x2), v35a(0xa0)
    0x35f: v35f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v35e(0x10000000000000000000000000000000000000000), v358(0x1)
    0x360: v360(0x4) = CONST 
    0x362: v362 = CALLDATALOAD v360(0x4)
    0x363: v363 = AND v362, v35f(0xffffffffffffffffffffffffffffffffffffffff)
    0x364: v364(0x24) = CONST 
    0x366: v366 = CALLDATALOAD v364(0x24)
    0x367: v367(0x9ef) = CONST 
    0x36a: CALLPRIVATE v367(0x9ef), v366, v363, v355(0x1861e)

    Begin block 0x1861e
    prev=[0x354], succ=[]
    =================================
    0x1861f: STOP 

}

function balanceOf(address)() public {
    Begin block 0x36b
    prev=[], succ=[0x372, 0x376]
    =================================
    0x36c: v36c = CALLVALUE 
    0x36d: v36d = ISZERO v36c
    0x36e: v36e(0x376) = CONST 
    0x371: JUMPI v36e(0x376), v36d

    Begin block 0x372
    prev=[0x36b], succ=[]
    =================================
    0x372: v372(0x0) = CONST 
    0x375: REVERT v372(0x0), v372(0x0)

    Begin block 0x376
    prev=[0x36b], succ=[0xa28]
    =================================
    0x377: v377(0x1863f) = CONST 
    0x37a: v37a(0x1) = CONST 
    0x37c: v37c(0xa0) = CONST 
    0x37e: v37e(0x2) = CONST 
    0x380: v380(0x10000000000000000000000000000000000000000) = EXP v37e(0x2), v37c(0xa0)
    0x381: v381(0xffffffffffffffffffffffffffffffffffffffff) = SUB v380(0x10000000000000000000000000000000000000000), v37a(0x1)
    0x382: v382(0x4) = CONST 
    0x384: v384 = CALLDATALOAD v382(0x4)
    0x385: v385 = AND v384, v381(0xffffffffffffffffffffffffffffffffffffffff)
    0x386: v386(0xa28) = CONST 
    0x389: JUMP v386(0xa28)

    Begin block 0xa28
    prev=[0x376], succ=[0x1863f]
    =================================
    0xa29: va29(0x1) = CONST 
    0xa2b: va2b(0xa0) = CONST 
    0xa2d: va2d(0x2) = CONST 
    0xa2f: va2f(0x10000000000000000000000000000000000000000) = EXP va2d(0x2), va2b(0xa0)
    0xa30: va30(0xffffffffffffffffffffffffffffffffffffffff) = SUB va2f(0x10000000000000000000000000000000000000000), va29(0x1)
    0xa31: va31 = AND va30(0xffffffffffffffffffffffffffffffffffffffff), v385
    0xa32: va32(0x0) = CONST 
    0xa36: MSTORE va32(0x0), va31
    0xa37: va37(0x1) = CONST 
    0xa39: va39(0x20) = CONST 
    0xa3b: MSTORE va39(0x20), va37(0x1)
    0xa3c: va3c(0x40) = CONST 
    0xa3f: va3f = SHA3 va32(0x0), va3c(0x40)
    0xa40: va40 = SLOAD va3f
    0xa42: JUMP v377(0x1863f)

    Begin block 0x1863f
    prev=[0xa28], succ=[]
    =================================
    0x18640: v18640(0x40) = CONST 
    0x18642: v18642 = MLOAD v18640(0x40)
    0x18645: MSTORE v18642, va40
    0x18646: v18646(0x20) = CONST 
    0x18648: v18648 = ADD v18646(0x20), v18642
    0x18649: v18649(0x40) = CONST 
    0x1864b: v1864b = MLOAD v18649(0x40)
    0x1864e: v1864e = SUB v18648, v1864b
    0x18650: RETURN v1864b, v1864e

}

function walletLock(address,uint256,bool,bool)() public {
    Begin block 0x38a
    prev=[], succ=[0x391, 0x395]
    =================================
    0x38b: v38b = CALLVALUE 
    0x38c: v38c = ISZERO v38b
    0x38d: v38d(0x395) = CONST 
    0x390: JUMPI v38d(0x395), v38c

    Begin block 0x391
    prev=[0x38a], succ=[]
    =================================
    0x391: v391(0x0) = CONST 
    0x394: REVERT v391(0x0), v391(0x0)

    Begin block 0x395
    prev=[0x38a], succ=[0x18670]
    =================================
    0x396: v396(0x18670) = CONST 
    0x399: v399(0x1) = CONST 
    0x39b: v39b(0xa0) = CONST 
    0x39d: v39d(0x2) = CONST 
    0x39f: v39f(0x10000000000000000000000000000000000000000) = EXP v39d(0x2), v39b(0xa0)
    0x3a0: v3a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v39f(0x10000000000000000000000000000000000000000), v399(0x1)
    0x3a1: v3a1(0x4) = CONST 
    0x3a3: v3a3 = CALLDATALOAD v3a1(0x4)
    0x3a4: v3a4 = AND v3a3, v3a0(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a5: v3a5(0x24) = CONST 
    0x3a7: v3a7 = CALLDATALOAD v3a5(0x24)
    0x3a8: v3a8(0x44) = CONST 
    0x3aa: v3aa = CALLDATALOAD v3a8(0x44)
    0x3ab: v3ab = ISZERO v3aa
    0x3ac: v3ac = ISZERO v3ab
    0x3ad: v3ad(0x64) = CONST 
    0x3af: v3af = CALLDATALOAD v3ad(0x64)
    0x3b0: v3b0 = ISZERO v3af
    0x3b1: v3b1 = ISZERO v3b0
    0x3b2: v3b2(0xa43) = CONST 
    0x3b5: CALLPRIVATE v3b2(0xa43), v3b1, v3ac, v3a7, v3a4, v396(0x18670)

    Begin block 0x18670
    prev=[0x395], succ=[]
    =================================
    0x18671: STOP 

}

function isWalletLocked_Receive(address)() public {
    Begin block 0x3b6
    prev=[], succ=[0x3bd, 0x3c1]
    =================================
    0x3b7: v3b7 = CALLVALUE 
    0x3b8: v3b8 = ISZERO v3b7
    0x3b9: v3b9(0x3c1) = CONST 
    0x3bc: JUMPI v3b9(0x3c1), v3b8

    Begin block 0x3bd
    prev=[0x3b6], succ=[]
    =================================
    0x3bd: v3bd(0x0) = CONST 
    0x3c0: REVERT v3bd(0x0), v3bd(0x0)

    Begin block 0x3c1
    prev=[0x3b6], succ=[0x18691]
    =================================
    0x3c2: v3c2(0x18691) = CONST 
    0x3c5: v3c5(0x1) = CONST 
    0x3c7: v3c7(0xa0) = CONST 
    0x3c9: v3c9(0x2) = CONST 
    0x3cb: v3cb(0x10000000000000000000000000000000000000000) = EXP v3c9(0x2), v3c7(0xa0)
    0x3cc: v3cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cb(0x10000000000000000000000000000000000000000), v3c5(0x1)
    0x3cd: v3cd(0x4) = CONST 
    0x3cf: v3cf = CALLDATALOAD v3cd(0x4)
    0x3d0: v3d0 = AND v3cf, v3cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d1: v3d1(0xb5c) = CONST 
    0x3d4: v3d4_0, v3d4_1 = CALLPRIVATE v3d1(0xb5c), v3d0, v3c2(0x18691)

    Begin block 0x18691
    prev=[0x3c1], succ=[]
    =================================
    0x18692: v18692(0x40) = CONST 
    0x18694: v18694 = MLOAD v18692(0x40)
    0x18696: v18696 = ISZERO v3d4_1
    0x18697: v18697 = ISZERO v18696
    0x18699: MSTORE v18694, v18697
    0x1869a: v1869a(0x20) = CONST 
    0x1869d: v1869d = ADD v18694, v1869a(0x20)
    0x1869e: MSTORE v1869d, v3d4_0
    0x1869f: v1869f(0x40) = CONST 
    0x186a3: v186a3 = ADD v1869f(0x40), v18694
    0x186a5: v186a5 = MLOAD v1869f(0x40)
    0x186a8: v186a8 = SUB v186a3, v186a5
    0x186aa: RETURN v186a5, v186a8

}

function acceptOwnership()() public {
    Begin block 0x3ef
    prev=[], succ=[0x3f6, 0x3fa]
    =================================
    0x3f0: v3f0 = CALLVALUE 
    0x3f1: v3f1 = ISZERO v3f0
    0x3f2: v3f2(0x3fa) = CONST 
    0x3f5: JUMPI v3f2(0x3fa), v3f1

    Begin block 0x3f6
    prev=[0x3ef], succ=[]
    =================================
    0x3f6: v3f6(0x0) = CONST 
    0x3f9: REVERT v3f6(0x0), v3f6(0x0)

    Begin block 0x3fa
    prev=[0x3ef], succ=[0xbf1]
    =================================
    0x3fb: v3fb(0x186ca) = CONST 
    0x3fe: v3fe(0xbf1) = CONST 
    0x401: JUMP v3fe(0xbf1)

    Begin block 0xbf1
    prev=[0x3fa], succ=[0xc08, 0xc0c]
    =================================
    0xbf2: vbf2(0x4) = CONST 
    0xbf4: vbf4 = SLOAD vbf2(0x4)
    0xbf5: vbf5 = CALLER 
    0xbf6: vbf6(0x1) = CONST 
    0xbf8: vbf8(0xa0) = CONST 
    0xbfa: vbfa(0x2) = CONST 
    0xbfc: vbfc(0x10000000000000000000000000000000000000000) = EXP vbfa(0x2), vbf8(0xa0)
    0xbfd: vbfd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbfc(0x10000000000000000000000000000000000000000), vbf6(0x1)
    0xc00: vc00 = AND vbfd(0xffffffffffffffffffffffffffffffffffffffff), vbf5
    0xc02: vc02 = AND vbf4, vbfd(0xffffffffffffffffffffffffffffffffffffffff)
    0xc03: vc03 = EQ vc02, vc00
    0xc04: vc04(0xc0c) = CONST 
    0xc07: JUMPI vc04(0xc0c), vc03

    Begin block 0xc08
    prev=[0xbf1], succ=[]
    =================================
    0xc08: vc08(0x0) = CONST 
    0xc0b: REVERT vc08(0x0), vc08(0x0)

    Begin block 0xc0c
    prev=[0xbf1], succ=[0x186ca]
    =================================
    0xc0d: vc0d(0x4) = CONST 
    0xc0f: vc0f = SLOAD vc0d(0x4)
    0xc10: vc10(0x3) = CONST 
    0xc12: vc12 = SLOAD vc10(0x3)
    0xc13: vc13(0x1) = CONST 
    0xc15: vc15(0xa0) = CONST 
    0xc17: vc17(0x2) = CONST 
    0xc19: vc19(0x10000000000000000000000000000000000000000) = EXP vc17(0x2), vc15(0xa0)
    0xc1a: vc1a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc19(0x10000000000000000000000000000000000000000), vc13(0x1)
    0xc1d: vc1d = AND vc1a(0xffffffffffffffffffffffffffffffffffffffff), vc0f
    0xc1f: vc1f = AND vc1a(0xffffffffffffffffffffffffffffffffffffffff), vc12
    0xc20: vc20(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xc41: vc41(0x40) = CONST 
    0xc43: vc43 = MLOAD vc41(0x40)
    0xc44: vc44(0x40) = CONST 
    0xc46: vc46 = MLOAD vc44(0x40)
    0xc49: vc49 = SUB vc43, vc46
    0xc4b: LOG3 vc46, vc49, vc20(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vc1f, vc1d
    0xc4c: vc4c(0x4) = CONST 
    0xc4f: vc4f = SLOAD vc4c(0x4)
    0xc50: vc50(0x3) = CONST 
    0xc53: vc53 = SLOAD vc50(0x3)
    0xc54: vc54(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc69: vc69(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc54(0xffffffffffffffffffffffffffffffffffffffff)
    0xc6c: vc6c = AND vc69(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc53
    0xc6d: vc6d(0x1) = CONST 
    0xc6f: vc6f(0xa0) = CONST 
    0xc71: vc71(0x2) = CONST 
    0xc73: vc73(0x10000000000000000000000000000000000000000) = EXP vc71(0x2), vc6f(0xa0)
    0xc74: vc74(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc73(0x10000000000000000000000000000000000000000), vc6d(0x1)
    0xc76: vc76 = AND vc4f, vc74(0xffffffffffffffffffffffffffffffffffffffff)
    0xc77: vc77 = OR vc76, vc6c
    0xc7a: SSTORE vc50(0x3), vc77
    0xc7b: vc7b = AND vc69(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc4f
    0xc7d: SSTORE vc4c(0x4), vc7b
    0xc7e: JUMP v3fb(0x186ca)

    Begin block 0x186ca
    prev=[0xc0c], succ=[]
    =================================
    0x186cb: STOP 

}

function registerManoContract(address,bool)() public {
    Begin block 0x402
    prev=[], succ=[0x409, 0x40d]
    =================================
    0x403: v403 = CALLVALUE 
    0x404: v404 = ISZERO v403
    0x405: v405(0x40d) = CONST 
    0x408: JUMPI v405(0x40d), v404

    Begin block 0x409
    prev=[0x402], succ=[]
    =================================
    0x409: v409(0x0) = CONST 
    0x40c: REVERT v409(0x0), v409(0x0)

    Begin block 0x40d
    prev=[0x402], succ=[0xc7f]
    =================================
    0x40e: v40e(0x186eb) = CONST 
    0x411: v411(0x1) = CONST 
    0x413: v413(0xa0) = CONST 
    0x415: v415(0x2) = CONST 
    0x417: v417(0x10000000000000000000000000000000000000000) = EXP v415(0x2), v413(0xa0)
    0x418: v418(0xffffffffffffffffffffffffffffffffffffffff) = SUB v417(0x10000000000000000000000000000000000000000), v411(0x1)
    0x419: v419(0x4) = CONST 
    0x41b: v41b = CALLDATALOAD v419(0x4)
    0x41c: v41c = AND v41b, v418(0xffffffffffffffffffffffffffffffffffffffff)
    0x41d: v41d(0x24) = CONST 
    0x41f: v41f = CALLDATALOAD v41d(0x24)
    0x420: v420 = ISZERO v41f
    0x421: v421 = ISZERO v420
    0x422: v422(0xc7f) = CONST 
    0x425: JUMP v422(0xc7f)

    Begin block 0xc7f
    prev=[0x40d], succ=[0xc96, 0xc9a]
    =================================
    0xc80: vc80(0x3) = CONST 
    0xc82: vc82 = SLOAD vc80(0x3)
    0xc83: vc83 = CALLER 
    0xc84: vc84(0x1) = CONST 
    0xc86: vc86(0xa0) = CONST 
    0xc88: vc88(0x2) = CONST 
    0xc8a: vc8a(0x10000000000000000000000000000000000000000) = EXP vc88(0x2), vc86(0xa0)
    0xc8b: vc8b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc8a(0x10000000000000000000000000000000000000000), vc84(0x1)
    0xc8e: vc8e = AND vc8b(0xffffffffffffffffffffffffffffffffffffffff), vc83
    0xc90: vc90 = AND vc82, vc8b(0xffffffffffffffffffffffffffffffffffffffff)
    0xc91: vc91 = EQ vc90, vc8e
    0xc92: vc92(0xc9a) = CONST 
    0xc95: JUMPI vc92(0xc9a), vc91

    Begin block 0xc96
    prev=[0xc7f], succ=[]
    =================================
    0xc96: vc96(0x0) = CONST 
    0xc99: REVERT vc96(0x0), vc96(0x0)

    Begin block 0xc9a
    prev=[0xc7f], succ=[0x186eb]
    =================================
    0xc9b: vc9b(0x1) = CONST 
    0xc9d: vc9d(0xa0) = CONST 
    0xc9f: vc9f(0x2) = CONST 
    0xca1: vca1(0x10000000000000000000000000000000000000000) = EXP vc9f(0x2), vc9d(0xa0)
    0xca2: vca2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca1(0x10000000000000000000000000000000000000000), vc9b(0x1)
    0xca4: vca4 = AND v41c, vca2(0xffffffffffffffffffffffffffffffffffffffff)
    0xca5: vca5(0x0) = CONST 
    0xca9: MSTORE vca5(0x0), vca4
    0xcaa: vcaa(0x6) = CONST 
    0xcac: vcac(0x20) = CONST 
    0xcae: MSTORE vcac(0x20), vcaa(0x6)
    0xcaf: vcaf(0x40) = CONST 
    0xcb4: vcb4 = SHA3 vca5(0x0), vcaf(0x40)
    0xcb6: vcb6 = SLOAD vcb4
    0xcb7: vcb7(0xff) = CONST 
    0xcb9: vcb9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vcb7(0xff)
    0xcba: vcba = AND vcb9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vcb6
    0xcbc: vcbc = ISZERO v421
    0xcbd: vcbd = ISZERO vcbc
    0xcbe: vcbe = OR vcbd, vcba
    0xcc0: SSTORE vcb4, vcbe
    0xcc1: vcc1(0x1419fc91a0d31d7042ea1fc0fb24c255e2c68a9eda9e83715ad768761433a89e) = CONST 
    0xce7: vce7 = MLOAD vcaf(0x40)
    0xce8: vce8(0x1) = CONST 
    0xcea: vcea(0xa0) = CONST 
    0xcec: vcec(0x2) = CONST 
    0xcee: vcee(0x10000000000000000000000000000000000000000) = EXP vcec(0x2), vcea(0xa0)
    0xcef: vcef(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcee(0x10000000000000000000000000000000000000000), vce8(0x1)
    0xcf2: vcf2 = AND v41c, vcef(0xffffffffffffffffffffffffffffffffffffffff)
    0xcf4: MSTORE vce7, vcf2
    0xcf5: vcf5 = ISZERO v421
    0xcf6: vcf6 = ISZERO vcf5
    0xcf7: vcf7(0x20) = CONST 
    0xcfa: vcfa = ADD vce7, vcf7(0x20)
    0xcfb: MSTORE vcfa, vcf6
    0xcfc: vcfc(0x40) = CONST 
    0xd00: vd00 = ADD vcfc(0x40), vce7
    0xd02: vd02 = MLOAD vcfc(0x40)
    0xd05: vd05 = SUB vd00, vd02
    0xd07: LOG1 vd02, vd05, vcc1(0x1419fc91a0d31d7042ea1fc0fb24c255e2c68a9eda9e83715ad768761433a89e)
    0xd0a: JUMP v40e(0x186eb)

    Begin block 0x186eb
    prev=[0xc9a], succ=[]
    =================================
    0x186ec: STOP 

}

function transferAndLockUntil(address,uint256,uint256)() public {
    Begin block 0x426
    prev=[], succ=[0x42d, 0x431]
    =================================
    0x427: v427 = CALLVALUE 
    0x428: v428 = ISZERO v427
    0x429: v429(0x431) = CONST 
    0x42c: JUMPI v429(0x431), v428

    Begin block 0x42d
    prev=[0x426], succ=[]
    =================================
    0x42d: v42d(0x0) = CONST 
    0x430: REVERT v42d(0x0), v42d(0x0)

    Begin block 0x431
    prev=[0x426], succ=[0x1870c]
    =================================
    0x432: v432(0x1870c) = CONST 
    0x435: v435(0x1) = CONST 
    0x437: v437(0xa0) = CONST 
    0x439: v439(0x2) = CONST 
    0x43b: v43b(0x10000000000000000000000000000000000000000) = EXP v439(0x2), v437(0xa0)
    0x43c: v43c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v43b(0x10000000000000000000000000000000000000000), v435(0x1)
    0x43d: v43d(0x4) = CONST 
    0x43f: v43f = CALLDATALOAD v43d(0x4)
    0x440: v440 = AND v43f, v43c(0xffffffffffffffffffffffffffffffffffffffff)
    0x441: v441(0x24) = CONST 
    0x443: v443 = CALLDATALOAD v441(0x24)
    0x444: v444(0x44) = CONST 
    0x446: v446 = CALLDATALOAD v444(0x44)
    0x447: v447(0xd0b) = CONST 
    0x44a: CALLPRIVATE v447(0xd0b), v446, v443, v440, v432(0x1870c)

    Begin block 0x1870c
    prev=[0x431], succ=[]
    =================================
    0x1870d: STOP 

}

function owner()() public {
    Begin block 0x44b
    prev=[], succ=[0x452, 0x456]
    =================================
    0x44c: v44c = CALLVALUE 
    0x44d: v44d = ISZERO v44c
    0x44e: v44e(0x456) = CONST 
    0x451: JUMPI v44e(0x456), v44d

    Begin block 0x452
    prev=[0x44b], succ=[]
    =================================
    0x452: v452(0x0) = CONST 
    0x455: REVERT v452(0x0), v452(0x0)

    Begin block 0x456
    prev=[0x44b], succ=[0xd4a]
    =================================
    0x457: v457(0x1872d) = CONST 
    0x45a: v45a(0xd4a) = CONST 
    0x45d: JUMP v45a(0xd4a)

    Begin block 0xd4a
    prev=[0x456], succ=[0x1872d]
    =================================
    0xd4b: vd4b(0x3) = CONST 
    0xd4d: vd4d = SLOAD vd4b(0x3)
    0xd4e: vd4e(0x1) = CONST 
    0xd50: vd50(0xa0) = CONST 
    0xd52: vd52(0x2) = CONST 
    0xd54: vd54(0x10000000000000000000000000000000000000000) = EXP vd52(0x2), vd50(0xa0)
    0xd55: vd55(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd54(0x10000000000000000000000000000000000000000), vd4e(0x1)
    0xd56: vd56 = AND vd55(0xffffffffffffffffffffffffffffffffffffffff), vd4d
    0xd58: JUMP v457(0x1872d)

    Begin block 0x1872d
    prev=[0xd4a], succ=[]
    =================================
    0x1872e: v1872e(0x40) = CONST 
    0x18730: v18730 = MLOAD v1872e(0x40)
    0x18731: v18731(0x1) = CONST 
    0x18733: v18733(0xa0) = CONST 
    0x18735: v18735(0x2) = CONST 
    0x18737: v18737(0x10000000000000000000000000000000000000000) = EXP v18735(0x2), v18733(0xa0)
    0x18738: v18738(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18737(0x10000000000000000000000000000000000000000), v18731(0x1)
    0x1873b: v1873b = AND vd56, v18738(0xffffffffffffffffffffffffffffffffffffffff)
    0x1873d: MSTORE v18730, v1873b
    0x1873e: v1873e(0x20) = CONST 
    0x18740: v18740 = ADD v1873e(0x20), v18730
    0x18741: v18741(0x40) = CONST 
    0x18743: v18743 = MLOAD v18741(0x40)
    0x18746: v18746 = SUB v18740, v18743
    0x18748: RETURN v18743, v18746

}

function transfer(address,uint256)() public {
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
    prev=[0x47a], succ=[0x18768]
    =================================
    0x486: v486(0x18768) = CONST 
    0x489: v489(0x1) = CONST 
    0x48b: v48b(0xa0) = CONST 
    0x48d: v48d(0x2) = CONST 
    0x48f: v48f(0x10000000000000000000000000000000000000000) = EXP v48d(0x2), v48b(0xa0)
    0x490: v490(0xffffffffffffffffffffffffffffffffffffffff) = SUB v48f(0x10000000000000000000000000000000000000000), v489(0x1)
    0x491: v491(0x4) = CONST 
    0x493: v493 = CALLDATALOAD v491(0x4)
    0x494: v494 = AND v493, v490(0xffffffffffffffffffffffffffffffffffffffff)
    0x495: v495(0x24) = CONST 
    0x497: v497 = CALLDATALOAD v495(0x24)
    0x498: v498(0xd59) = CONST 
    0x49b: v49b_0 = CALLPRIVATE v498(0xd59), v497, v494, v486(0x18768)

    Begin block 0x18768
    prev=[0x485], succ=[]
    =================================
    0x18769: v18769(0x40) = CONST 
    0x1876b: v1876b = MLOAD v18769(0x40)
    0x1876d: v1876d = ISZERO v49b_0
    0x1876e: v1876e = ISZERO v1876d
    0x18770: MSTORE v1876b, v1876e
    0x18771: v18771(0x20) = CONST 
    0x18773: v18773 = ADD v18771(0x20), v1876b
    0x18774: v18774(0x40) = CONST 
    0x18776: v18776 = MLOAD v18774(0x40)
    0x18779: v18779 = SUB v18773, v18776
    0x1877b: RETURN v18776, v18779

}

function walletUnlock(address)() public {
    Begin block 0x49c
    prev=[], succ=[0x4a3, 0x4a7]
    =================================
    0x49d: v49d = CALLVALUE 
    0x49e: v49e = ISZERO v49d
    0x49f: v49f(0x4a7) = CONST 
    0x4a2: JUMPI v49f(0x4a7), v49e

    Begin block 0x4a3
    prev=[0x49c], succ=[]
    =================================
    0x4a3: v4a3(0x0) = CONST 
    0x4a6: REVERT v4a3(0x0), v4a3(0x0)

    Begin block 0x4a7
    prev=[0x49c], succ=[0x1879b]
    =================================
    0x4a8: v4a8(0x1879b) = CONST 
    0x4ab: v4ab(0x1) = CONST 
    0x4ad: v4ad(0xa0) = CONST 
    0x4af: v4af(0x2) = CONST 
    0x4b1: v4b1(0x10000000000000000000000000000000000000000) = EXP v4af(0x2), v4ad(0xa0)
    0x4b2: v4b2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b1(0x10000000000000000000000000000000000000000), v4ab(0x1)
    0x4b3: v4b3(0x4) = CONST 
    0x4b5: v4b5 = CALLDATALOAD v4b3(0x4)
    0x4b6: v4b6 = AND v4b5, v4b2(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b7: v4b7(0xf18) = CONST 
    0x4ba: CALLPRIVATE v4b7(0xf18), v4b6, v4a8(0x1879b)

    Begin block 0x1879b
    prev=[0x4a7], succ=[]
    =================================
    0x1879c: STOP 

}

function lockedWalletInfo(address)() public {
    Begin block 0x4bb
    prev=[], succ=[0x4c2, 0x4c6]
    =================================
    0x4bc: v4bc = CALLVALUE 
    0x4bd: v4bd = ISZERO v4bc
    0x4be: v4be(0x4c6) = CONST 
    0x4c1: JUMPI v4be(0x4c6), v4bd

    Begin block 0x4c2
    prev=[0x4bb], succ=[]
    =================================
    0x4c2: v4c2(0x0) = CONST 
    0x4c5: REVERT v4c2(0x0), v4c2(0x0)

    Begin block 0x4c6
    prev=[0x4bb], succ=[0xf41]
    =================================
    0x4c7: v4c7(0x4da) = CONST 
    0x4ca: v4ca(0x1) = CONST 
    0x4cc: v4cc(0xa0) = CONST 
    0x4ce: v4ce(0x2) = CONST 
    0x4d0: v4d0(0x10000000000000000000000000000000000000000) = EXP v4ce(0x2), v4cc(0xa0)
    0x4d1: v4d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d0(0x10000000000000000000000000000000000000000), v4ca(0x1)
    0x4d2: v4d2(0x4) = CONST 
    0x4d4: v4d4 = CALLDATALOAD v4d2(0x4)
    0x4d5: v4d5 = AND v4d4, v4d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d6: v4d6(0xf41) = CONST 
    0x4d9: JUMP v4d6(0xf41)

    Begin block 0xf41
    prev=[0x4c6], succ=[0x4da]
    =================================
    0xf42: vf42(0x5) = CONST 
    0xf44: vf44(0x20) = CONST 
    0xf46: MSTORE vf44(0x20), vf42(0x5)
    0xf47: vf47(0x0) = CONST 
    0xf4b: MSTORE vf47(0x0), v4d5
    0xf4c: vf4c(0x40) = CONST 
    0xf4f: vf4f = SHA3 vf47(0x0), vf4c(0x40)
    0xf51: vf51 = SLOAD vf4f
    0xf52: vf52(0x1) = CONST 
    0xf56: vf56 = ADD vf4f, vf52(0x1)
    0xf57: vf57 = SLOAD vf56
    0xf58: vf58(0xff) = CONST 
    0xf5c: vf5c = AND vf57, vf58(0xff)
    0xf5e: vf5e(0x100) = CONST 
    0xf62: vf62 = DIV vf57, vf5e(0x100)
    0xf63: vf63 = AND vf62, vf58(0xff)
    0xf65: JUMP v4c7(0x4da)

    Begin block 0x4da
    prev=[0xf41], succ=[]
    =================================
    0x4db: v4db(0x40) = CONST 
    0x4dd: v4dd = MLOAD v4db(0x40)
    0x4e0: MSTORE v4dd, vf51
    0x4e2: v4e2 = ISZERO vf5c
    0x4e3: v4e3 = ISZERO v4e2
    0x4e4: v4e4(0x20) = CONST 
    0x4e7: v4e7 = ADD v4dd, v4e4(0x20)
    0x4e8: MSTORE v4e7, v4e3
    0x4e9: v4e9 = ISZERO vf63
    0x4ea: v4ea = ISZERO v4e9
    0x4eb: v4eb(0x40) = CONST 
    0x4ef: v4ef = ADD v4dd, v4eb(0x40)
    0x4f3: MSTORE v4ef, v4ea
    0x4f4: v4f4(0x60) = CONST 
    0x4f8: v4f8 = ADD v4dd, v4f4(0x60)
    0x4fa: v4fa = MLOAD v4eb(0x40)
    0x4fd: v4fd = SUB v4f8, v4fa
    0x4ff: RETURN v4fa, v4fd

}

function newOwner()() public {
    Begin block 0x500
    prev=[], succ=[0x507, 0x50b]
    =================================
    0x501: v501 = CALLVALUE 
    0x502: v502 = ISZERO v501
    0x503: v503(0x50b) = CONST 
    0x506: JUMPI v503(0x50b), v502

    Begin block 0x507
    prev=[0x500], succ=[]
    =================================
    0x507: v507(0x0) = CONST 
    0x50a: REVERT v507(0x0), v507(0x0)

    Begin block 0x50b
    prev=[0x500], succ=[0xf66]
    =================================
    0x50c: v50c(0x187bc) = CONST 
    0x50f: v50f(0xf66) = CONST 
    0x512: JUMP v50f(0xf66)

    Begin block 0xf66
    prev=[0x50b], succ=[0x187bc]
    =================================
    0xf67: vf67(0x4) = CONST 
    0xf69: vf69 = SLOAD vf67(0x4)
    0xf6a: vf6a(0x1) = CONST 
    0xf6c: vf6c(0xa0) = CONST 
    0xf6e: vf6e(0x2) = CONST 
    0xf70: vf70(0x10000000000000000000000000000000000000000) = EXP vf6e(0x2), vf6c(0xa0)
    0xf71: vf71(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf70(0x10000000000000000000000000000000000000000), vf6a(0x1)
    0xf72: vf72 = AND vf71(0xffffffffffffffffffffffffffffffffffffffff), vf69
    0xf74: JUMP v50c(0x187bc)

    Begin block 0x187bc
    prev=[0xf66], succ=[]
    =================================
    0x187bd: v187bd(0x40) = CONST 
    0x187bf: v187bf = MLOAD v187bd(0x40)
    0x187c0: v187c0(0x1) = CONST 
    0x187c2: v187c2(0xa0) = CONST 
    0x187c4: v187c4(0x2) = CONST 
    0x187c6: v187c6(0x10000000000000000000000000000000000000000) = EXP v187c4(0x2), v187c2(0xa0)
    0x187c7: v187c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v187c6(0x10000000000000000000000000000000000000000), v187c0(0x1)
    0x187ca: v187ca = AND vf72, v187c7(0xffffffffffffffffffffffffffffffffffffffff)
    0x187cc: MSTORE v187bf, v187ca
    0x187cd: v187cd(0x20) = CONST 
    0x187cf: v187cf = ADD v187cd(0x20), v187bf
    0x187d0: v187d0(0x40) = CONST 
    0x187d2: v187d2 = MLOAD v187d0(0x40)
    0x187d5: v187d5 = SUB v187cf, v187d2
    0x187d7: RETURN v187d2, v187d5

}

function increaseApproval(address,uint256)() public {
    Begin block 0x513
    prev=[], succ=[0x51a, 0x51e]
    =================================
    0x514: v514 = CALLVALUE 
    0x515: v515 = ISZERO v514
    0x516: v516(0x51e) = CONST 
    0x519: JUMPI v516(0x51e), v515

    Begin block 0x51a
    prev=[0x513], succ=[]
    =================================
    0x51a: v51a(0x0) = CONST 
    0x51d: REVERT v51a(0x0), v51a(0x0)

    Begin block 0x51e
    prev=[0x513], succ=[0xf75]
    =================================
    0x51f: v51f(0x187f7) = CONST 
    0x522: v522(0x1) = CONST 
    0x524: v524(0xa0) = CONST 
    0x526: v526(0x2) = CONST 
    0x528: v528(0x10000000000000000000000000000000000000000) = EXP v526(0x2), v524(0xa0)
    0x529: v529(0xffffffffffffffffffffffffffffffffffffffff) = SUB v528(0x10000000000000000000000000000000000000000), v522(0x1)
    0x52a: v52a(0x4) = CONST 
    0x52c: v52c = CALLDATALOAD v52a(0x4)
    0x52d: v52d = AND v52c, v529(0xffffffffffffffffffffffffffffffffffffffff)
    0x52e: v52e(0x24) = CONST 
    0x530: v530 = CALLDATALOAD v52e(0x24)
    0x531: v531(0xf75) = CONST 
    0x534: JUMP v531(0xf75)

    Begin block 0xf75
    prev=[0x51e], succ=[0xfad]
    =================================
    0xf76: vf76(0x1) = CONST 
    0xf78: vf78(0xa0) = CONST 
    0xf7a: vf7a(0x2) = CONST 
    0xf7c: vf7c(0x10000000000000000000000000000000000000000) = EXP vf7a(0x2), vf78(0xa0)
    0xf7d: vf7d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf7c(0x10000000000000000000000000000000000000000), vf76(0x1)
    0xf7e: vf7e = CALLER 
    0xf80: vf80 = AND vf7d(0xffffffffffffffffffffffffffffffffffffffff), vf7e
    0xf81: vf81(0x0) = CONST 
    0xf85: MSTORE vf81(0x0), vf80
    0xf86: vf86(0x2) = CONST 
    0xf88: vf88(0x20) = CONST 
    0xf8c: MSTORE vf88(0x20), vf86(0x2)
    0xf8d: vf8d(0x40) = CONST 
    0xf91: vf91 = SHA3 vf81(0x0), vf8d(0x40)
    0xf94: vf94 = AND v52d, vf7d(0xffffffffffffffffffffffffffffffffffffffff)
    0xf96: MSTORE vf81(0x0), vf94
    0xf99: MSTORE vf88(0x20), vf91
    0xf9c: vf9c = SHA3 vf81(0x0), vf8d(0x40)
    0xf9d: vf9d = SLOAD vf9c
    0xf9e: vf9e(0xfad) = CONST 
    0xfa3: vfa3(0xffffffff) = CONST 
    0xfa8: vfa8(0x1197) = CONST 
    0xfab: vfab(0x1197) = AND vfa8(0x1197), vfa3(0xffffffff)
    0xfac: vfac_0 = CALLPRIVATE vfab(0x1197), v530, vf9d, vf9e(0xfad)

    Begin block 0xfad
    prev=[0xf75], succ=[0x187f7]
    =================================
    0xfae: vfae(0x1) = CONST 
    0xfb0: vfb0(0xa0) = CONST 
    0xfb2: vfb2(0x2) = CONST 
    0xfb4: vfb4(0x10000000000000000000000000000000000000000) = EXP vfb2(0x2), vfb0(0xa0)
    0xfb5: vfb5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfb4(0x10000000000000000000000000000000000000000), vfae(0x1)
    0xfb6: vfb6 = CALLER 
    0xfb8: vfb8 = AND vfb5(0xffffffffffffffffffffffffffffffffffffffff), vfb6
    0xfb9: vfb9(0x0) = CONST 
    0xfbd: MSTORE vfb9(0x0), vfb8
    0xfbe: vfbe(0x2) = CONST 
    0xfc0: vfc0(0x20) = CONST 
    0xfc4: MSTORE vfc0(0x20), vfbe(0x2)
    0xfc5: vfc5(0x40) = CONST 
    0xfc9: vfc9 = SHA3 vfb9(0x0), vfc5(0x40)
    0xfcc: vfcc = AND v52d, vfb5(0xffffffffffffffffffffffffffffffffffffffff)
    0xfcf: MSTORE vfb9(0x0), vfcc
    0xfd3: MSTORE vfc0(0x20), vfc9
    0xfd7: vfd7 = SHA3 vfb9(0x0), vfc5(0x40)
    0xfda: SSTORE vfd7, vfac_0
    0xfdf: vfdf(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1002: v1002 = MLOAD vfc5(0x40)
    0x1005: MSTORE v1002, vfac_0
    0x1006: v1006(0x20) = CONST 
    0x1008: v1008 = ADD v1006(0x20), v1002
    0x1009: v1009(0x40) = CONST 
    0x100b: v100b = MLOAD v1009(0x40)
    0x100e: v100e = SUB v1008, v100b
    0x1010: LOG3 v100b, v100e, vfdf(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vfb8, vfcc
    0x1012: v1012(0x1) = CONST 
    0x1018: JUMP v51f(0x187f7)

    Begin block 0x187f7
    prev=[0xfad], succ=[]
    =================================
    0x187f8: v187f8(0x40) = CONST 
    0x187fa: v187fa = MLOAD v187f8(0x40)
    0x187fc: v187fc = ISZERO v1012(0x1)
    0x187fd: v187fd = ISZERO v187fc
    0x187ff: MSTORE v187fa, v187fd
    0x18800: v18800(0x20) = CONST 
    0x18802: v18802 = ADD v18800(0x20), v187fa
    0x18803: v18803(0x40) = CONST 
    0x18805: v18805 = MLOAD v18803(0x40)
    0x18808: v18808 = SUB v18802, v18805
    0x1880a: RETURN v18805, v18808

}

function allowance(address,address)() public {
    Begin block 0x535
    prev=[], succ=[0x53c, 0x540]
    =================================
    0x536: v536 = CALLVALUE 
    0x537: v537 = ISZERO v536
    0x538: v538(0x540) = CONST 
    0x53b: JUMPI v538(0x540), v537

    Begin block 0x53c
    prev=[0x535], succ=[]
    =================================
    0x53c: v53c(0x0) = CONST 
    0x53f: REVERT v53c(0x0), v53c(0x0)

    Begin block 0x540
    prev=[0x535], succ=[0x1019]
    =================================
    0x541: v541(0x1882a) = CONST 
    0x544: v544(0x1) = CONST 
    0x546: v546(0xa0) = CONST 
    0x548: v548(0x2) = CONST 
    0x54a: v54a(0x10000000000000000000000000000000000000000) = EXP v548(0x2), v546(0xa0)
    0x54b: v54b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v54a(0x10000000000000000000000000000000000000000), v544(0x1)
    0x54c: v54c(0x4) = CONST 
    0x54e: v54e = CALLDATALOAD v54c(0x4)
    0x550: v550 = AND v54b(0xffffffffffffffffffffffffffffffffffffffff), v54e
    0x552: v552(0x24) = CONST 
    0x554: v554 = CALLDATALOAD v552(0x24)
    0x555: v555 = AND v554, v54b(0xffffffffffffffffffffffffffffffffffffffff)
    0x556: v556(0x1019) = CONST 
    0x559: JUMP v556(0x1019)

    Begin block 0x1019
    prev=[0x540], succ=[0x1882a]
    =================================
    0x101a: v101a(0x1) = CONST 
    0x101c: v101c(0xa0) = CONST 
    0x101e: v101e(0x2) = CONST 
    0x1020: v1020(0x10000000000000000000000000000000000000000) = EXP v101e(0x2), v101c(0xa0)
    0x1021: v1021(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1020(0x10000000000000000000000000000000000000000), v101a(0x1)
    0x1024: v1024 = AND v1021(0xffffffffffffffffffffffffffffffffffffffff), v550
    0x1025: v1025(0x0) = CONST 
    0x1029: MSTORE v1025(0x0), v1024
    0x102a: v102a(0x2) = CONST 
    0x102c: v102c(0x20) = CONST 
    0x1030: MSTORE v102c(0x20), v102a(0x2)
    0x1031: v1031(0x40) = CONST 
    0x1035: v1035 = SHA3 v1025(0x0), v1031(0x40)
    0x1039: v1039 = AND v1021(0xffffffffffffffffffffffffffffffffffffffff), v555
    0x103b: MSTORE v1025(0x0), v1039
    0x103f: MSTORE v102c(0x20), v1035
    0x1040: v1040 = SHA3 v1025(0x0), v1031(0x40)
    0x1041: v1041 = SLOAD v1040
    0x1043: JUMP v541(0x1882a)

    Begin block 0x1882a
    prev=[0x1019], succ=[]
    =================================
    0x1882b: v1882b(0x40) = CONST 
    0x1882d: v1882d = MLOAD v1882b(0x40)
    0x18830: MSTORE v1882d, v1041
    0x18831: v18831(0x20) = CONST 
    0x18833: v18833 = ADD v18831(0x20), v1882d
    0x18834: v18834(0x40) = CONST 
    0x18836: v18836 = MLOAD v18834(0x40)
    0x18839: v18839 = SUB v18833, v18836
    0x1883b: RETURN v18836, v18839

}

function isMyWalletLocked_Receive()() public {
    Begin block 0x55a
    prev=[], succ=[0x561, 0x565]
    =================================
    0x55b: v55b = CALLVALUE 
    0x55c: v55c = ISZERO v55b
    0x55d: v55d(0x565) = CONST 
    0x560: JUMPI v55d(0x565), v55c

    Begin block 0x561
    prev=[0x55a], succ=[]
    =================================
    0x561: v561(0x0) = CONST 
    0x564: REVERT v561(0x0), v561(0x0)

    Begin block 0x565
    prev=[0x55a], succ=[0x1885b]
    =================================
    0x566: v566(0x1885b) = CONST 
    0x569: v569(0x1044) = CONST 
    0x56c: v56c_0, v56c_1 = CALLPRIVATE v569(0x1044), v566(0x1885b)

    Begin block 0x1885b
    prev=[0x565], succ=[]
    =================================
    0x1885c: v1885c(0x40) = CONST 
    0x1885e: v1885e = MLOAD v1885c(0x40)
    0x18860: v18860 = ISZERO v56c_1
    0x18861: v18861 = ISZERO v18860
    0x18863: MSTORE v1885e, v18861
    0x18864: v18864(0x20) = CONST 
    0x18867: v18867 = ADD v1885e, v18864(0x20)
    0x18868: MSTORE v18867, v56c_0
    0x18869: v18869(0x40) = CONST 
    0x1886d: v1886d = ADD v18869(0x40), v1885e
    0x1886f: v1886f = MLOAD v18869(0x40)
    0x18872: v18872 = SUB v1886d, v1886f
    0x18874: RETURN v1886f, v18872

}

function isWalletLocked_Send(address)() public {
    Begin block 0x56d
    prev=[], succ=[0x574, 0x578]
    =================================
    0x56e: v56e = CALLVALUE 
    0x56f: v56f = ISZERO v56e
    0x570: v570(0x578) = CONST 
    0x573: JUMPI v570(0x578), v56f

    Begin block 0x574
    prev=[0x56d], succ=[]
    =================================
    0x574: v574(0x0) = CONST 
    0x577: REVERT v574(0x0), v574(0x0)

    Begin block 0x578
    prev=[0x56d], succ=[0x18894]
    =================================
    0x579: v579(0x18894) = CONST 
    0x57c: v57c(0x1) = CONST 
    0x57e: v57e(0xa0) = CONST 
    0x580: v580(0x2) = CONST 
    0x582: v582(0x10000000000000000000000000000000000000000) = EXP v580(0x2), v57e(0xa0)
    0x583: v583(0xffffffffffffffffffffffffffffffffffffffff) = SUB v582(0x10000000000000000000000000000000000000000), v57c(0x1)
    0x584: v584(0x4) = CONST 
    0x586: v586 = CALLDATALOAD v584(0x4)
    0x587: v587 = AND v586, v583(0xffffffffffffffffffffffffffffffffffffffff)
    0x588: v588(0x1058) = CONST 
    0x58b: v58b_0, v58b_1 = CALLPRIVATE v588(0x1058), v587, v579(0x18894)

    Begin block 0x18894
    prev=[0x578], succ=[]
    =================================
    0x18895: v18895(0x40) = CONST 
    0x18897: v18897 = MLOAD v18895(0x40)
    0x18899: v18899 = ISZERO v58b_1
    0x1889a: v1889a = ISZERO v18899
    0x1889c: MSTORE v18897, v1889a
    0x1889d: v1889d(0x20) = CONST 
    0x188a0: v188a0 = ADD v18897, v1889d(0x20)
    0x188a1: MSTORE v188a0, v58b_0
    0x188a2: v188a2(0x40) = CONST 
    0x188a6: v188a6 = ADD v188a2(0x40), v18897
    0x188a8: v188a8 = MLOAD v188a2(0x40)
    0x188ab: v188ab = SUB v188a6, v188a8
    0x188ad: RETURN v188a8, v188ab

}

function transferOwnership(address)() public {
    Begin block 0x58c
    prev=[], succ=[0x593, 0x597]
    =================================
    0x58d: v58d = CALLVALUE 
    0x58e: v58e = ISZERO v58d
    0x58f: v58f(0x597) = CONST 
    0x592: JUMPI v58f(0x597), v58e

    Begin block 0x593
    prev=[0x58c], succ=[]
    =================================
    0x593: v593(0x0) = CONST 
    0x596: REVERT v593(0x0), v593(0x0)

    Begin block 0x597
    prev=[0x58c], succ=[0x10de]
    =================================
    0x598: v598(0x188cd) = CONST 
    0x59b: v59b(0x1) = CONST 
    0x59d: v59d(0xa0) = CONST 
    0x59f: v59f(0x2) = CONST 
    0x5a1: v5a1(0x10000000000000000000000000000000000000000) = EXP v59f(0x2), v59d(0xa0)
    0x5a2: v5a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5a1(0x10000000000000000000000000000000000000000), v59b(0x1)
    0x5a3: v5a3(0x4) = CONST 
    0x5a5: v5a5 = CALLDATALOAD v5a3(0x4)
    0x5a6: v5a6 = AND v5a5, v5a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x5a7: v5a7(0x10de) = CONST 
    0x5aa: JUMP v5a7(0x10de)

    Begin block 0x10de
    prev=[0x597], succ=[0x10f5, 0x10f9]
    =================================
    0x10df: v10df(0x3) = CONST 
    0x10e1: v10e1 = SLOAD v10df(0x3)
    0x10e2: v10e2 = CALLER 
    0x10e3: v10e3(0x1) = CONST 
    0x10e5: v10e5(0xa0) = CONST 
    0x10e7: v10e7(0x2) = CONST 
    0x10e9: v10e9(0x10000000000000000000000000000000000000000) = EXP v10e7(0x2), v10e5(0xa0)
    0x10ea: v10ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10e9(0x10000000000000000000000000000000000000000), v10e3(0x1)
    0x10ed: v10ed = AND v10ea(0xffffffffffffffffffffffffffffffffffffffff), v10e2
    0x10ef: v10ef = AND v10e1, v10ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x10f0: v10f0 = EQ v10ef, v10ed
    0x10f1: v10f1(0x10f9) = CONST 
    0x10f4: JUMPI v10f1(0x10f9), v10f0

    Begin block 0x10f5
    prev=[0x10de], succ=[]
    =================================
    0x10f5: v10f5(0x0) = CONST 
    0x10f8: REVERT v10f5(0x0), v10f5(0x0)

    Begin block 0x10f9
    prev=[0x10de], succ=[0x110a, 0x110e]
    =================================
    0x10fa: v10fa(0x1) = CONST 
    0x10fc: v10fc(0xa0) = CONST 
    0x10fe: v10fe(0x2) = CONST 
    0x1100: v1100(0x10000000000000000000000000000000000000000) = EXP v10fe(0x2), v10fc(0xa0)
    0x1101: v1101(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1100(0x10000000000000000000000000000000000000000), v10fa(0x1)
    0x1103: v1103 = AND v5a6, v1101(0xffffffffffffffffffffffffffffffffffffffff)
    0x1104: v1104 = ISZERO v1103
    0x1105: v1105 = ISZERO v1104
    0x1106: v1106(0x110e) = CONST 
    0x1109: JUMPI v1106(0x110e), v1105

    Begin block 0x110a
    prev=[0x10f9], succ=[]
    =================================
    0x110a: v110a(0x0) = CONST 
    0x110d: REVERT v110a(0x0), v110a(0x0)

    Begin block 0x110e
    prev=[0x10f9], succ=[0x188cd]
    =================================
    0x110f: v110f(0x3) = CONST 
    0x1111: v1111 = SLOAD v110f(0x3)
    0x1112: v1112(0x1) = CONST 
    0x1114: v1114(0xa0) = CONST 
    0x1116: v1116(0x2) = CONST 
    0x1118: v1118(0x10000000000000000000000000000000000000000) = EXP v1116(0x2), v1114(0xa0)
    0x1119: v1119(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1118(0x10000000000000000000000000000000000000000), v1112(0x1)
    0x111c: v111c = AND v5a6, v1119(0xffffffffffffffffffffffffffffffffffffffff)
    0x111e: v111e = AND v1111, v1119(0xffffffffffffffffffffffffffffffffffffffff)
    0x111f: v111f(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x1140: v1140(0x40) = CONST 
    0x1142: v1142 = MLOAD v1140(0x40)
    0x1143: v1143(0x40) = CONST 
    0x1145: v1145 = MLOAD v1143(0x40)
    0x1148: v1148 = SUB v1142, v1145
    0x114a: LOG3 v1145, v1148, v111f(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v111e, v111c
    0x114b: v114b(0x4) = CONST 
    0x114e: v114e = SLOAD v114b(0x4)
    0x114f: v114f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1164: v1164(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v114f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1165: v1165 = AND v1164(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v114e
    0x1166: v1166(0x1) = CONST 
    0x1168: v1168(0xa0) = CONST 
    0x116a: v116a(0x2) = CONST 
    0x116c: v116c(0x10000000000000000000000000000000000000000) = EXP v116a(0x2), v1168(0xa0)
    0x116d: v116d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v116c(0x10000000000000000000000000000000000000000), v1166(0x1)
    0x1171: v1171 = AND v116d(0xffffffffffffffffffffffffffffffffffffffff), v5a6
    0x1175: v1175 = OR v1171, v1165
    0x1177: SSTORE v114b(0x4), v1175
    0x1178: JUMP v598(0x188cd)

    Begin block 0x188cd
    prev=[0x110e], succ=[]
    =================================
    0x188ce: STOP 

}

function isMyWalletLocked_Send()() public {
    Begin block 0x5ab
    prev=[], succ=[0x5b2, 0x5b6]
    =================================
    0x5ac: v5ac = CALLVALUE 
    0x5ad: v5ad = ISZERO v5ac
    0x5ae: v5ae(0x5b6) = CONST 
    0x5b1: JUMPI v5ae(0x5b6), v5ad

    Begin block 0x5b2
    prev=[0x5ab], succ=[]
    =================================
    0x5b2: v5b2(0x0) = CONST 
    0x5b5: REVERT v5b2(0x0), v5b2(0x0)

    Begin block 0x5b6
    prev=[0x5ab], succ=[0x188ee]
    =================================
    0x5b7: v5b7(0x188ee) = CONST 
    0x5ba: v5ba(0x1179) = CONST 
    0x5bd: v5bd_0, v5bd_1 = CALLPRIVATE v5ba(0x1179), v5b7(0x188ee)

    Begin block 0x188ee
    prev=[0x5b6], succ=[]
    =================================
    0x188ef: v188ef(0x40) = CONST 
    0x188f1: v188f1 = MLOAD v188ef(0x40)
    0x188f3: v188f3 = ISZERO v5bd_1
    0x188f4: v188f4 = ISZERO v188f3
    0x188f6: MSTORE v188f1, v188f4
    0x188f7: v188f7(0x20) = CONST 
    0x188fa: v188fa = ADD v188f1, v188f7(0x20)
    0x188fb: MSTORE v188fa, v5bd_0
    0x188fc: v188fc(0x40) = CONST 
    0x18900: v18900 = ADD v188fc(0x40), v188f1
    0x18902: v18902 = MLOAD v188fc(0x40)
    0x18905: v18905 = SUB v18900, v18902
    0x18907: RETURN v18902, v18905

}

function 0x5be(v5bearg0, v5bearg1, v5bearg2) private {
    Begin block 0x5be
    prev=[], succ=[0x5d5, 0x5d9]
    =================================
    0x5bf: v5bf(0x3) = CONST 
    0x5c1: v5c1 = SLOAD v5bf(0x3)
    0x5c2: v5c2 = CALLER 
    0x5c3: v5c3(0x1) = CONST 
    0x5c5: v5c5(0xa0) = CONST 
    0x5c7: v5c7(0x2) = CONST 
    0x5c9: v5c9(0x10000000000000000000000000000000000000000) = EXP v5c7(0x2), v5c5(0xa0)
    0x5ca: v5ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c9(0x10000000000000000000000000000000000000000), v5c3(0x1)
    0x5cd: v5cd = AND v5ca(0xffffffffffffffffffffffffffffffffffffffff), v5c2
    0x5cf: v5cf = AND v5c1, v5ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d0: v5d0 = EQ v5cf, v5cd
    0x5d1: v5d1(0x5d9) = CONST 
    0x5d4: JUMPI v5d1(0x5d9), v5d0

    Begin block 0x5d5
    prev=[0x5be], succ=[]
    =================================
    0x5d5: v5d5(0x0) = CONST 
    0x5d8: REVERT v5d5(0x0), v5d5(0x0)

    Begin block 0x5d9
    prev=[0x5be], succ=[0x18927]
    =================================
    0x5da: v5da(0x18927) = CONST 
    0x5df: v5df(0x1) = CONST 
    0x5e2: v5e2(0xa43) = CONST 
    0x5e5: CALLPRIVATE v5e2(0xa43), v5df(0x1), v5df(0x1), v5bearg0, v5bearg1, v5da(0x18927)

    Begin block 0x18927
    prev=[0x5d9], succ=[]
    =================================
    0x1892a: RETURNPRIVATE v5bearg2

}

function 0x621(v621arg0, v621arg1, v621arg2) private {
    Begin block 0x621
    prev=[], succ=[0x27363]
    =================================
    0x622: v622(0x1) = CONST 
    0x624: v624(0xa0) = CONST 
    0x626: v626(0x2) = CONST 
    0x628: v628(0x10000000000000000000000000000000000000000) = EXP v626(0x2), v624(0xa0)
    0x629: v629(0xffffffffffffffffffffffffffffffffffffffff) = SUB v628(0x10000000000000000000000000000000000000000), v622(0x1)
    0x62a: v62a = CALLER 
    0x62c: v62c = AND v629(0xffffffffffffffffffffffffffffffffffffffff), v62a
    0x62d: v62d(0x0) = CONST 
    0x631: MSTORE v62d(0x0), v62c
    0x632: v632(0x2) = CONST 
    0x634: v634(0x20) = CONST 
    0x638: MSTORE v634(0x20), v632(0x2)
    0x639: v639(0x40) = CONST 
    0x63d: v63d = SHA3 v62d(0x0), v639(0x40)
    0x640: v640 = AND v621arg1, v629(0xffffffffffffffffffffffffffffffffffffffff)
    0x643: MSTORE v62d(0x0), v640
    0x647: MSTORE v634(0x20), v63d
    0x64a: v64a = SHA3 v62d(0x0), v639(0x40)
    0x64d: SSTORE v64a, v621arg0
    0x652: v652(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x676: v676 = MLOAD v639(0x40)
    0x679: MSTORE v676, v621arg0
    0x67a: v67a(0x20) = CONST 
    0x67c: v67c = ADD v67a(0x20), v676
    0x67d: v67d(0x40) = CONST 
    0x67f: v67f = MLOAD v67d(0x40)
    0x682: v682 = SUB v67c, v67f
    0x684: LOG3 v67f, v682, v652(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v62c, v640
    0x686: v686(0x1) = CONST 
    0x43c6: v43c6(0x27363) = CONST 
    0x43e6: JUMP v43c6(0x27363)

    Begin block 0x27363
    prev=[0x621], succ=[]
    =================================
    0x27368: RETURNPRIVATE v621arg2, v686(0x1)

}

function 0x816(v816arg0, v816arg1) private {
    Begin block 0x816
    prev=[], succ=[0x82d, 0x831]
    =================================
    0x817: v817(0x3) = CONST 
    0x819: v819 = SLOAD v817(0x3)
    0x81a: v81a = CALLER 
    0x81b: v81b(0x1) = CONST 
    0x81d: v81d(0xa0) = CONST 
    0x81f: v81f(0x2) = CONST 
    0x821: v821(0x10000000000000000000000000000000000000000) = EXP v81f(0x2), v81d(0xa0)
    0x822: v822(0xffffffffffffffffffffffffffffffffffffffff) = SUB v821(0x10000000000000000000000000000000000000000), v81b(0x1)
    0x825: v825 = AND v822(0xffffffffffffffffffffffffffffffffffffffff), v81a
    0x827: v827 = AND v819, v822(0xffffffffffffffffffffffffffffffffffffffff)
    0x828: v828 = EQ v827, v825
    0x829: v829(0x831) = CONST 
    0x82c: JUMPI v829(0x831), v828

    Begin block 0x82d
    prev=[0x816], succ=[]
    =================================
    0x82d: v82d(0x0) = CONST 
    0x830: REVERT v82d(0x0), v82d(0x0)

    Begin block 0x831
    prev=[0x816], succ=[0x1894a]
    =================================
    0x832: v832(0x1894a) = CONST 
    0x836: v836(0xe8d4a50fff) = CONST 
    0x83c: v83c(0x1) = CONST 
    0x83f: v83f(0xa43) = CONST 
    0x842: CALLPRIVATE v83f(0xa43), v83c(0x1), v83c(0x1), v836(0xe8d4a50fff), v816arg0, v832(0x1894a)

    Begin block 0x1894a
    prev=[0x831], succ=[]
    =================================
    0x1894c: RETURNPRIVATE v816arg1

}

function 0x9ef(v9efarg0, v9efarg1, v9efarg2) private {
    Begin block 0x9ef
    prev=[], succ=[0xa06, 0xa0a]
    =================================
    0x9f0: v9f0(0x3) = CONST 
    0x9f2: v9f2 = SLOAD v9f0(0x3)
    0x9f3: v9f3 = CALLER 
    0x9f4: v9f4(0x1) = CONST 
    0x9f6: v9f6(0xa0) = CONST 
    0x9f8: v9f8(0x2) = CONST 
    0x9fa: v9fa(0x10000000000000000000000000000000000000000) = EXP v9f8(0x2), v9f6(0xa0)
    0x9fb: v9fb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9fa(0x10000000000000000000000000000000000000000), v9f4(0x1)
    0x9fe: v9fe = AND v9fb(0xffffffffffffffffffffffffffffffffffffffff), v9f3
    0xa00: va00 = AND v9f2, v9fb(0xffffffffffffffffffffffffffffffffffffffff)
    0xa01: va01 = EQ va00, v9fe
    0xa02: va02(0xa0a) = CONST 
    0xa05: JUMPI va02(0xa0a), va01

    Begin block 0xa06
    prev=[0x9ef], succ=[]
    =================================
    0xa06: va06(0x0) = CONST 
    0xa09: REVERT va06(0x0), va06(0x0)

    Begin block 0xa0a
    prev=[0x9ef], succ=[0xa14]
    =================================
    0xa0b: va0b(0xa14) = CONST 
    0xa10: va10(0xd59) = CONST 
    0xa13: va13_0 = CALLPRIVATE va10(0xd59), v9efarg0, v9efarg1, va0b(0xa14)

    Begin block 0xa14
    prev=[0xa0a], succ=[0xa1b, 0xa1f]
    =================================
    0xa15: va15 = ISZERO va13_0
    0xa16: va16 = ISZERO va15
    0xa17: va17(0xa1f) = CONST 
    0xa1a: JUMPI va17(0xa1f), va16

    Begin block 0xa1b
    prev=[0xa14], succ=[]
    =================================
    0xa1b: va1b(0x0) = CONST 
    0xa1e: REVERT va1b(0x0), va1b(0x0)

    Begin block 0xa1f
    prev=[0xa14], succ=[0x1896c]
    =================================
    0xa20: va20(0x1896c) = CONST 
    0xa24: va24(0x816) = CONST 
    0xa27: CALLPRIVATE va24(0x816), v9efarg1, va20(0x1896c)

    Begin block 0x1896c
    prev=[0xa1f], succ=[]
    =================================
    0x1896f: RETURNPRIVATE v9efarg2

}

function 0xa43(va43arg0, va43arg1, va43arg2, va43arg3, va43arg4) private {
    Begin block 0xa43
    prev=[], succ=[0xa5a, 0xa5e]
    =================================
    0xa44: va44(0x3) = CONST 
    0xa46: va46 = SLOAD va44(0x3)
    0xa47: va47 = CALLER 
    0xa48: va48(0x1) = CONST 
    0xa4a: va4a(0xa0) = CONST 
    0xa4c: va4c(0x2) = CONST 
    0xa4e: va4e(0x10000000000000000000000000000000000000000) = EXP va4c(0x2), va4a(0xa0)
    0xa4f: va4f(0xffffffffffffffffffffffffffffffffffffffff) = SUB va4e(0x10000000000000000000000000000000000000000), va48(0x1)
    0xa52: va52 = AND va4f(0xffffffffffffffffffffffffffffffffffffffff), va47
    0xa54: va54 = AND va46, va4f(0xffffffffffffffffffffffffffffffffffffffff)
    0xa55: va55 = EQ va54, va52
    0xa56: va56(0xa5e) = CONST 
    0xa59: JUMPI va56(0xa5e), va55

    Begin block 0xa5a
    prev=[0xa43], succ=[]
    =================================
    0xa5a: va5a(0x0) = CONST 
    0xa5d: REVERT va5a(0x0), va5a(0x0)

    Begin block 0xa5e
    prev=[0xa43], succ=[0xa6f, 0xa73]
    =================================
    0xa5f: va5f(0x1) = CONST 
    0xa61: va61(0xa0) = CONST 
    0xa63: va63(0x2) = CONST 
    0xa65: va65(0x10000000000000000000000000000000000000000) = EXP va63(0x2), va61(0xa0)
    0xa66: va66(0xffffffffffffffffffffffffffffffffffffffff) = SUB va65(0x10000000000000000000000000000000000000000), va5f(0x1)
    0xa68: va68 = AND va43arg3, va66(0xffffffffffffffffffffffffffffffffffffffff)
    0xa69: va69 = ISZERO va68
    0xa6a: va6a = ISZERO va69
    0xa6b: va6b(0xa73) = CONST 
    0xa6e: JUMPI va6b(0xa73), va6a

    Begin block 0xa6f
    prev=[0xa5e], succ=[]
    =================================
    0xa6f: va6f(0x0) = CONST 
    0xa72: REVERT va6f(0x0), va6f(0x0)

    Begin block 0xa73
    prev=[0xa5e], succ=[0xa7c, 0xa7f]
    =================================
    0xa75: va75 = ISZERO va43arg1
    0xa77: va77 = ISZERO va75
    0xa78: va78(0xa7f) = CONST 
    0xa7b: JUMPI va78(0xa7f), va77

    Begin block 0xa7c
    prev=[0xa73], succ=[0xa7f]
    =================================
    0xa7e: va7e = ISZERO va43arg0
    0x57c6: v57c6(0xa7f) = CONST 
    0x57e6: JUMP v57c6(0xa7f)

    Begin block 0xa7f
    prev=[0xa73, 0xa7c], succ=[0xa85, 0xa89]
    =================================
    0xa7f_0x0: va7f_0 = PHI va75, va7e
    0xa80: va80 = ISZERO va7f_0
    0xa81: va81(0xa89) = CONST 
    0xa84: JUMPI va81(0xa89), va80

    Begin block 0xa85
    prev=[0xa7f], succ=[0xa89]
    =================================
    0xa85: va85(0x0) = CONST 
    0x61c6: v61c6(0xa89) = CONST 
    0x61e6: JUMP v61c6(0xa89)

    Begin block 0xa89
    prev=[0xa7f, 0xa85], succ=[0xac8, 0xb1f]
    =================================
    0xa89_0x2: va89_2 = PHI va85(0x0), va43arg2
    0xa8a: va8a(0x1) = CONST 
    0xa8c: va8c(0xa0) = CONST 
    0xa8e: va8e(0x2) = CONST 
    0xa90: va90(0x10000000000000000000000000000000000000000) = EXP va8e(0x2), va8c(0xa0)
    0xa91: va91(0xffffffffffffffffffffffffffffffffffffffff) = SUB va90(0x10000000000000000000000000000000000000000), va8a(0x1)
    0xa93: va93 = AND va43arg3, va91(0xffffffffffffffffffffffffffffffffffffffff)
    0xa94: va94(0x0) = CONST 
    0xa98: MSTORE va94(0x0), va93
    0xa99: va99(0x5) = CONST 
    0xa9b: va9b(0x20) = CONST 
    0xa9d: MSTORE va9b(0x20), va99(0x5)
    0xa9e: va9e(0x40) = CONST 
    0xaa1: vaa1 = SHA3 va94(0x0), va9e(0x40)
    0xaa4: SSTORE vaa1, va89_2
    0xaa5: vaa5(0x1) = CONST 
    0xaa7: vaa7 = ADD vaa5(0x1), vaa1
    0xaa9: vaa9 = SLOAD vaa7
    0xaaa: vaaa(0xff) = CONST 
    0xaac: vaac(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vaaa(0xff)
    0xaad: vaad = AND vaac(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vaa9
    0xaaf: vaaf = ISZERO va43arg1
    0xab0: vab0 = ISZERO vaaf
    0xab1: vab1 = OR vab0, vaad
    0xab2: vab2(0xff00) = CONST 
    0xab5: vab5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT vab2(0xff00)
    0xab6: vab6 = AND vab5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), vab1
    0xab7: vab7(0x100) = CONST 
    0xabb: vabb = ISZERO va43arg0
    0xabc: vabc = ISZERO vabb
    0xabd: vabd = MUL vabc, vab7(0x100)
    0xabe: vabe = OR vabd, vab6
    0xac0: SSTORE vaa7, vabe
    0xac2: vac2 = GT va89_2, va94(0x0)
    0xac3: vac3 = ISZERO vac2
    0xac4: vac4(0xb1f) = CONST 
    0xac7: JUMPI vac4(0xb1f), vac3

    Begin block 0xac8
    prev=[0xa89], succ=[0x1898f]
    =================================
    0xac8_0x2: vac8_2 = PHI va85(0x0), va43arg2
    0xac9: vac9(0x1) = CONST 
    0xacb: vacb(0xa0) = CONST 
    0xacd: vacd(0x2) = CONST 
    0xacf: vacf(0x10000000000000000000000000000000000000000) = EXP vacd(0x2), vacb(0xa0)
    0xad0: vad0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vacf(0x10000000000000000000000000000000000000000), vac9(0x1)
    0xad1: vad1 = AND vad0(0xffffffffffffffffffffffffffffffffffffffff), va43arg3
    0xad2: vad2(0x9a26d7aa8d0b0885c3a5cce1b95072a26bc415306c652f20e7b507c07a3914d5) = CONST 
    0xaf6: vaf6(0x40) = CONST 
    0xaf8: vaf8 = MLOAD vaf6(0x40)
    0xafb: MSTORE vaf8, vac8_2
    0xafd: vafd = ISZERO va43arg1
    0xafe: vafe = ISZERO vafd
    0xaff: vaff(0x20) = CONST 
    0xb02: vb02 = ADD vaf8, vaff(0x20)
    0xb03: MSTORE vb02, vafe
    0xb04: vb04 = ISZERO va43arg0
    0xb05: vb05 = ISZERO vb04
    0xb06: vb06(0x40) = CONST 
    0xb0a: vb0a = ADD vaf8, vb06(0x40)
    0xb0e: MSTORE vb0a, vb05
    0xb0f: vb0f(0x60) = CONST 
    0xb13: vb13 = ADD vaf8, vb0f(0x60)
    0xb15: vb15 = MLOAD vb06(0x40)
    0xb18: vb18 = SUB vb13, vb15
    0xb1a: LOG2 vb15, vb18, vad2(0x9a26d7aa8d0b0885c3a5cce1b95072a26bc415306c652f20e7b507c07a3914d5), vad1
    0xb1b: vb1b(0x1898f) = CONST 
    0xb1e: JUMP vb1b(0x1898f)

    Begin block 0x1898f
    prev=[0xac8], succ=[]
    =================================
    0x18994: RETURNPRIVATE va43arg4

    Begin block 0xb1f
    prev=[0xa89], succ=[0x27388]
    =================================
    0xb21: vb21(0x1) = CONST 
    0xb23: vb23(0xa0) = CONST 
    0xb25: vb25(0x2) = CONST 
    0xb27: vb27(0x10000000000000000000000000000000000000000) = EXP vb25(0x2), vb23(0xa0)
    0xb28: vb28(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb27(0x10000000000000000000000000000000000000000), vb21(0x1)
    0xb29: vb29 = AND vb28(0xffffffffffffffffffffffffffffffffffffffff), va43arg3
    0xb2a: vb2a(0x7e6adfec7e3f286831a0200a754127c171a2da564078722cb97704741bbdb0ea) = CONST 
    0xb4b: vb4b(0x40) = CONST 
    0xb4d: vb4d = MLOAD vb4b(0x40)
    0xb4e: vb4e(0x40) = CONST 
    0xb50: vb50 = MLOAD vb4e(0x40)
    0xb53: vb53 = SUB vb4d, vb50
    0xb55: LOG2 vb50, vb53, vb2a(0x7e6adfec7e3f286831a0200a754127c171a2da564078722cb97704741bbdb0ea), vb29
    0x6bc6: v6bc6(0x27388) = CONST 
    0x6be6: JUMP v6bc6(0x27388)

    Begin block 0x27388
    prev=[0xb1f], succ=[]
    =================================
    0x2738d: RETURNPRIVATE va43arg4

}

function 0xb5c(vb5carg0, vb5carg1) private {
    Begin block 0xb5c
    prev=[], succ=[0xb70, 0xb74]
    =================================
    0xb5d: vb5d(0x0) = CONST 
    0xb60: vb60(0x1) = CONST 
    0xb62: vb62(0xa0) = CONST 
    0xb64: vb64(0x2) = CONST 
    0xb66: vb66(0x10000000000000000000000000000000000000000) = EXP vb64(0x2), vb62(0xa0)
    0xb67: vb67(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb66(0x10000000000000000000000000000000000000000), vb60(0x1)
    0xb69: vb69 = AND vb5carg0, vb67(0xffffffffffffffffffffffffffffffffffffffff)
    0xb6a: vb6a = ISZERO vb69
    0xb6b: vb6b = ISZERO vb6a
    0xb6c: vb6c(0xb74) = CONST 
    0xb6f: JUMPI vb6c(0xb74), vb6b

    Begin block 0xb70
    prev=[0xb5c], succ=[]
    =================================
    0xb70: vb70(0x0) = CONST 
    0xb73: REVERT vb70(0x0), vb70(0x0)

    Begin block 0xb74
    prev=[0xb5c], succ=[0xb97, 0xbc10xb5c]
    =================================
    0xb75: vb75(0x1) = CONST 
    0xb77: vb77(0xa0) = CONST 
    0xb79: vb79(0x2) = CONST 
    0xb7b: vb7b(0x10000000000000000000000000000000000000000) = EXP vb79(0x2), vb77(0xa0)
    0xb7c: vb7c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb7b(0x10000000000000000000000000000000000000000), vb75(0x1)
    0xb7e: vb7e = AND vb5carg0, vb7c(0xffffffffffffffffffffffffffffffffffffffff)
    0xb7f: vb7f(0x0) = CONST 
    0xb83: MSTORE vb7f(0x0), vb7e
    0xb84: vb84(0x5) = CONST 
    0xb86: vb86(0x20) = CONST 
    0xb88: MSTORE vb86(0x20), vb84(0x5)
    0xb89: vb89(0x40) = CONST 
    0xb8c: vb8c = SHA3 vb7f(0x0), vb89(0x40)
    0xb8d: vb8d = SLOAD vb8c
    0xb8e: vb8e = TIMESTAMP 
    0xb90: vb90 = GT vb8d, vb8e
    0xb92: vb92 = ISZERO vb90
    0xb93: vb93(0xbc1) = CONST 
    0xb96: JUMPI vb93(0xbc1), vb92

    Begin block 0xb97
    prev=[0xb74], succ=[0xbc10xb5c]
    =================================
    0xb98: vb98(0x1) = CONST 
    0xb9a: vb9a(0xa0) = CONST 
    0xb9c: vb9c(0x2) = CONST 
    0xb9e: vb9e(0x10000000000000000000000000000000000000000) = EXP vb9c(0x2), vb9a(0xa0)
    0xb9f: vb9f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb9e(0x10000000000000000000000000000000000000000), vb98(0x1)
    0xba1: vba1 = AND vb5carg0, vb9f(0xffffffffffffffffffffffffffffffffffffffff)
    0xba2: vba2(0x0) = CONST 
    0xba6: MSTORE vba2(0x0), vba1
    0xba7: vba7(0x5) = CONST 
    0xba9: vba9(0x20) = CONST 
    0xbab: MSTORE vba9(0x20), vba7(0x5)
    0xbac: vbac(0x40) = CONST 
    0xbaf: vbaf = SHA3 vba2(0x0), vbac(0x40)
    0xbb0: vbb0(0x1) = CONST 
    0xbb4: vbb4 = ADD vbb0(0x1), vbaf
    0xbb5: vbb5 = SLOAD vbb4
    0xbb6: vbb6(0x100) = CONST 
    0xbba: vbba = DIV vbb5, vbb6(0x100)
    0xbbb: vbbb(0xff) = CONST 
    0xbbd: vbbd = AND vbbb(0xff), vbba
    0xbbe: vbbe = ISZERO vbbd
    0xbbf: vbbf = ISZERO vbbe
    0xbc0: vbc0 = EQ vbbf, vbb0(0x1)
    0x75c6: v75c6(0xbc1) = CONST 
    0x75e6: JUMP v75c6(0xbc1)

    Begin block 0xbc10xb5c
    prev=[0xb74, 0xb97], succ=[0x189b40xb5c, 0xbca0xb5c]
    =================================
    0xbc10xb5c_0x0: vbc1b5c_0 = PHI vb90, vbc0
    0xbc50xb5c: vb5cbc5 = ISZERO vbc1b5c_0
    0xbc60xb5c: vb5cbc6(0x189b4) = CONST 
    0xbc90xb5c: JUMPI vb5cbc6(0x189b4), vb5cbc5

    Begin block 0x189b40xb5c
    prev=[0xbc10xb5c], succ=[0x273f60xb5c]
    =================================
    0x189b60xb5c: vb5c189b6(0x0) = CONST 
    0x1fd920xb5c: vb5c1fd92(0x273f6) = CONST 
    0x1fdb20xb5c: JUMP vb5c1fd92(0x273f6)

    Begin block 0x273f60xb5c
    prev=[0x189b40xb5c], succ=[]
    =================================
    0x273f60xb5c_0x1: v273f6b5c_1 = PHI vb90, vbc0
    0x273fa0xb5c: RETURNPRIVATE vb5carg1, vb5c189b6(0x0), v273f6b5c_1

    Begin block 0xbca0xb5c
    prev=[0xbc10xb5c], succ=[0x1fdd20xb5c]
    =================================
    0xbcb0xb5c: vb5cbcb(0x1) = CONST 
    0xbcd0xb5c: vb5cbcd(0xa0) = CONST 
    0xbcf0xb5c: vb5cbcf(0x2) = CONST 
    0xbd10xb5c: vb5cbd1(0x10000000000000000000000000000000000000000) = EXP vb5cbcf(0x2), vb5cbcd(0xa0)
    0xbd20xb5c: vb5cbd2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb5cbd1(0x10000000000000000000000000000000000000000), vb5cbcb(0x1)
    0xbd40xb5c: vb5cbd4 = AND vb5carg0, vb5cbd2(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd50xb5c: vb5cbd5(0x0) = CONST 
    0xbd90xb5c: MSTORE vb5cbd5(0x0), vb5cbd4
    0xbda0xb5c: vb5cbda(0x5) = CONST 
    0xbdc0xb5c: vb5cbdc(0x20) = CONST 
    0xbde0xb5c: MSTORE vb5cbdc(0x20), vb5cbda(0x5)
    0xbdf0xb5c: vb5cbdf(0x40) = CONST 
    0xbe20xb5c: vb5cbe2 = SHA3 vb5cbd5(0x0), vb5cbdf(0x40)
    0xbe30xb5c: vb5cbe3 = SLOAD vb5cbe2
    0xbe40xb5c: vb5cbe4(0x1fdd2) = CONST 
    0xbe70xb5c: JUMP vb5cbe4(0x1fdd2)

    Begin block 0x1fdd20xb5c
    prev=[0xbca0xb5c], succ=[]
    =================================
    0x1fdd20xb5c_0x1: v1fdd2b5c_1 = PHI vb90, vbc0
    0x1fdd60xb5c: RETURNPRIVATE vb5carg1, vb5cbe3, v1fdd2b5c_1

}

function 0xd0b(vd0barg0, vd0barg1, vd0barg2, vd0barg3) private {
    Begin block 0xd0b
    prev=[], succ=[0xd22, 0xd26]
    =================================
    0xd0c: vd0c(0x3) = CONST 
    0xd0e: vd0e = SLOAD vd0c(0x3)
    0xd0f: vd0f = CALLER 
    0xd10: vd10(0x1) = CONST 
    0xd12: vd12(0xa0) = CONST 
    0xd14: vd14(0x2) = CONST 
    0xd16: vd16(0x10000000000000000000000000000000000000000) = EXP vd14(0x2), vd12(0xa0)
    0xd17: vd17(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd16(0x10000000000000000000000000000000000000000), vd10(0x1)
    0xd1a: vd1a = AND vd17(0xffffffffffffffffffffffffffffffffffffffff), vd0f
    0xd1c: vd1c = AND vd0e, vd17(0xffffffffffffffffffffffffffffffffffffffff)
    0xd1d: vd1d = EQ vd1c, vd1a
    0xd1e: vd1e(0xd26) = CONST 
    0xd21: JUMPI vd1e(0xd26), vd1d

    Begin block 0xd22
    prev=[0xd0b], succ=[]
    =================================
    0xd22: vd22(0x0) = CONST 
    0xd25: REVERT vd22(0x0), vd22(0x0)

    Begin block 0xd26
    prev=[0xd0b], succ=[0xd30]
    =================================
    0xd27: vd27(0xd30) = CONST 
    0xd2c: vd2c(0xd59) = CONST 
    0xd2f: vd2f_0 = CALLPRIVATE vd2c(0xd59), vd0barg1, vd0barg2, vd27(0xd30)

    Begin block 0xd30
    prev=[0xd26], succ=[0xd37, 0xd3b]
    =================================
    0xd31: vd31 = ISZERO vd2f_0
    0xd32: vd32 = ISZERO vd31
    0xd33: vd33(0xd3b) = CONST 
    0xd36: JUMPI vd33(0xd3b), vd32

    Begin block 0xd37
    prev=[0xd30], succ=[]
    =================================
    0xd37: vd37(0x0) = CONST 
    0xd3a: REVERT vd37(0x0), vd37(0x0)

    Begin block 0xd3b
    prev=[0xd30], succ=[0xd45]
    =================================
    0xd3c: vd3c(0xd45) = CONST 
    0xd41: vd41(0x5be) = CONST 
    0xd44: CALLPRIVATE vd41(0x5be), vd0barg0, vd0barg2, vd3c(0xd45)

    Begin block 0xd45
    prev=[0xd3b], succ=[]
    =================================
    0xd49: RETURNPRIVATE vd0barg3

}

function 0xd59(vd59arg0, vd59arg1, vd59arg2) private {
    Begin block 0xd59
    prev=[], succ=[0xd78, 0xd7c]
    =================================
    0xd5a: vd5a(0x0) = CONST 
    0xd5c: vd5c = ADDRESS 
    0xd5d: vd5d(0x1) = CONST 
    0xd5f: vd5f(0xa0) = CONST 
    0xd61: vd61(0x2) = CONST 
    0xd63: vd63(0x10000000000000000000000000000000000000000) = EXP vd61(0x2), vd5f(0xa0)
    0xd64: vd64(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd63(0x10000000000000000000000000000000000000000), vd5d(0x1)
    0xd65: vd65 = AND vd64(0xffffffffffffffffffffffffffffffffffffffff), vd5c
    0xd67: vd67(0x1) = CONST 
    0xd69: vd69(0xa0) = CONST 
    0xd6b: vd6b(0x2) = CONST 
    0xd6d: vd6d(0x10000000000000000000000000000000000000000) = EXP vd6b(0x2), vd69(0xa0)
    0xd6e: vd6e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd6d(0x10000000000000000000000000000000000000000), vd67(0x1)
    0xd6f: vd6f = AND vd6e(0xffffffffffffffffffffffffffffffffffffffff), vd59arg1
    0xd70: vd70 = EQ vd6f, vd65
    0xd71: vd71 = ISZERO vd70
    0xd72: vd72 = ISZERO vd71
    0xd73: vd73 = ISZERO vd72
    0xd74: vd74(0xd7c) = CONST 
    0xd77: JUMPI vd74(0xd7c), vd73

    Begin block 0xd78
    prev=[0xd59], succ=[]
    =================================
    0xd78: vd78(0x0) = CONST 
    0xd7b: REVERT vd78(0x0), vd78(0x0)

    Begin block 0xd7c
    prev=[0xd59], succ=[0xd9e, 0xdbb]
    =================================
    0xd7d: vd7d(0x1) = CONST 
    0xd7f: vd7f(0xa0) = CONST 
    0xd81: vd81(0x2) = CONST 
    0xd83: vd83(0x10000000000000000000000000000000000000000) = EXP vd81(0x2), vd7f(0xa0)
    0xd84: vd84(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd83(0x10000000000000000000000000000000000000000), vd7d(0x1)
    0xd85: vd85 = CALLER 
    0xd86: vd86 = AND vd85, vd84(0xffffffffffffffffffffffffffffffffffffffff)
    0xd87: vd87(0x0) = CONST 
    0xd8b: MSTORE vd87(0x0), vd86
    0xd8c: vd8c(0x6) = CONST 
    0xd8e: vd8e(0x20) = CONST 
    0xd90: MSTORE vd8e(0x20), vd8c(0x6)
    0xd91: vd91(0x40) = CONST 
    0xd94: vd94 = SHA3 vd87(0x0), vd91(0x40)
    0xd95: vd95 = SLOAD vd94
    0xd96: vd96(0xff) = CONST 
    0xd98: vd98 = AND vd96(0xff), vd95
    0xd9a: vd9a(0xdbb) = CONST 
    0xd9d: JUMPI vd9a(0xdbb), vd98

    Begin block 0xd9e
    prev=[0xd7c], succ=[0xdbb]
    =================================
    0xd9f: vd9f(0x1) = CONST 
    0xda1: vda1(0xa0) = CONST 
    0xda3: vda3(0x2) = CONST 
    0xda5: vda5(0x10000000000000000000000000000000000000000) = EXP vda3(0x2), vda1(0xa0)
    0xda6: vda6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vda5(0x10000000000000000000000000000000000000000), vd9f(0x1)
    0xda8: vda8 = AND vd59arg1, vda6(0xffffffffffffffffffffffffffffffffffffffff)
    0xda9: vda9(0x0) = CONST 
    0xdad: MSTORE vda9(0x0), vda8
    0xdae: vdae(0x6) = CONST 
    0xdb0: vdb0(0x20) = CONST 
    0xdb2: MSTORE vdb0(0x20), vdae(0x6)
    0xdb3: vdb3(0x40) = CONST 
    0xdb6: vdb6 = SHA3 vda9(0x0), vdb3(0x40)
    0xdb7: vdb7 = SLOAD vdb6
    0xdb8: vdb8(0xff) = CONST 
    0xdba: vdba = AND vdb8(0xff), vdb7
    0x89c6: v89c6(0xdbb) = CONST 
    0x89e6: JUMP v89c6(0xdbb)

    Begin block 0xdbb
    prev=[0xd7c, 0xd9e], succ=[0xdc1, 0xdd1]
    =================================
    0xdbb_0x0: vdbb_0 = PHI vd98, vdba
    0xdbc: vdbc = ISZERO vdbb_0
    0xdbd: vdbd(0xdd1) = CONST 
    0xdc0: JUMPI vdbd(0xdd1), vdbc

    Begin block 0xdc1
    prev=[0xdbb], succ=[0x1fdf6]
    =================================
    0xdc1: vdc1(0x1fdf6) = CONST 
    0xdc6: vdc6(0x11ad) = CONST 
    0xdc9: vdc9_0 = CALLPRIVATE vdc6(0x11ad), vd59arg0, vd59arg1, vdc1(0x1fdf6)

    Begin block 0x1fdf6
    prev=[0xdc1], succ=[0x2741a]
    =================================
    0x1fdf9: v1fdf9(0x2741a) = CONST 
    0x1fdfc: JUMP v1fdf9(0x2741a)

    Begin block 0x2741a
    prev=[0x1fdf6], succ=[]
    =================================
    0x2741f: RETURNPRIVATE vd59arg2, vdc9_0

    Begin block 0xdd1
    prev=[0xdbb], succ=[0xdf4, 0xe19]
    =================================
    0xdd2: vdd2(0x1) = CONST 
    0xdd4: vdd4(0xa0) = CONST 
    0xdd6: vdd6(0x2) = CONST 
    0xdd8: vdd8(0x10000000000000000000000000000000000000000) = EXP vdd6(0x2), vdd4(0xa0)
    0xdd9: vdd9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdd8(0x10000000000000000000000000000000000000000), vdd2(0x1)
    0xdda: vdda = CALLER 
    0xddb: vddb = AND vdda, vdd9(0xffffffffffffffffffffffffffffffffffffffff)
    0xddc: vddc(0x0) = CONST 
    0xde0: MSTORE vddc(0x0), vddb
    0xde1: vde1(0x5) = CONST 
    0xde3: vde3(0x20) = CONST 
    0xde5: MSTORE vde3(0x20), vde1(0x5)
    0xde6: vde6(0x40) = CONST 
    0xde9: vde9 = SHA3 vddc(0x0), vde6(0x40)
    0xdea: vdea = SLOAD vde9
    0xdeb: vdeb = TIMESTAMP 
    0xded: vded = GT vdea, vdeb
    0xdef: vdef = ISZERO vded
    0xdf0: vdf0(0xe19) = CONST 
    0xdf3: JUMPI vdf0(0xe19), vdef

    Begin block 0xdf4
    prev=[0xdd1], succ=[0xe19]
    =================================
    0xdf5: vdf5(0x1) = CONST 
    0xdf7: vdf7(0xa0) = CONST 
    0xdf9: vdf9(0x2) = CONST 
    0xdfb: vdfb(0x10000000000000000000000000000000000000000) = EXP vdf9(0x2), vdf7(0xa0)
    0xdfc: vdfc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdfb(0x10000000000000000000000000000000000000000), vdf5(0x1)
    0xdfd: vdfd = CALLER 
    0xdfe: vdfe = AND vdfd, vdfc(0xffffffffffffffffffffffffffffffffffffffff)
    0xdff: vdff(0x0) = CONST 
    0xe03: MSTORE vdff(0x0), vdfe
    0xe04: ve04(0x5) = CONST 
    0xe06: ve06(0x20) = CONST 
    0xe08: MSTORE ve06(0x20), ve04(0x5)
    0xe09: ve09(0x40) = CONST 
    0xe0c: ve0c = SHA3 vdff(0x0), ve09(0x40)
    0xe0d: ve0d(0x1) = CONST 
    0xe11: ve11 = ADD ve0d(0x1), ve0c
    0xe12: ve12 = SLOAD ve11
    0xe13: ve13(0xff) = CONST 
    0xe15: ve15 = AND ve13(0xff), ve12
    0xe16: ve16 = ISZERO ve15
    0xe17: ve17 = ISZERO ve16
    0xe18: ve18 = EQ ve17, ve0d(0x1)
    0x93c6: v93c6(0xe19) = CONST 
    0x93e6: JUMP v93c6(0xe19)

    Begin block 0xe19
    prev=[0xdd1, 0xdf4], succ=[0xe1f, 0xe6d]
    =================================
    0xe19_0x0: ve19_0 = PHI vded, ve18
    0xe1a: ve1a = ISZERO ve19_0
    0xe1b: ve1b(0xe6d) = CONST 
    0xe1e: JUMPI ve1b(0xe6d), ve1a

    Begin block 0xe1f
    prev=[0xe19], succ=[0x1fe41]
    =================================
    0xe20: ve20(0x1) = CONST 
    0xe22: ve22(0xa0) = CONST 
    0xe24: ve24(0x2) = CONST 
    0xe26: ve26(0x10000000000000000000000000000000000000000) = EXP ve24(0x2), ve22(0xa0)
    0xe27: ve27(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve26(0x10000000000000000000000000000000000000000), ve20(0x1)
    0xe28: ve28 = AND ve27(0xffffffffffffffffffffffffffffffffffffffff), vd59arg1
    0xe29: ve29 = CALLER 
    0xe2a: ve2a(0x1) = CONST 
    0xe2c: ve2c(0xa0) = CONST 
    0xe2e: ve2e(0x2) = CONST 
    0xe30: ve30(0x10000000000000000000000000000000000000000) = EXP ve2e(0x2), ve2c(0xa0)
    0xe31: ve31(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve30(0x10000000000000000000000000000000000000000), ve2a(0x1)
    0xe32: ve32 = AND ve31(0xffffffffffffffffffffffffffffffffffffffff), ve29
    0xe33: ve33(0x77c483e4ff749a73be4f6404c2ecea502a159772ef1cd46e475516a4cdf0eb0d) = CONST 
    0xe55: ve55(0x40) = CONST 
    0xe57: ve57 = MLOAD ve55(0x40)
    0xe5a: MSTORE ve57, vd59arg0
    0xe5b: ve5b(0x20) = CONST 
    0xe5d: ve5d = ADD ve5b(0x20), ve57
    0xe5e: ve5e(0x40) = CONST 
    0xe60: ve60 = MLOAD ve5e(0x40)
    0xe63: ve63 = SUB ve5d, ve60
    0xe65: LOG3 ve60, ve63, ve33(0x77c483e4ff749a73be4f6404c2ecea502a159772ef1cd46e475516a4cdf0eb0d), ve32, ve28
    0xe67: ve67(0x0) = CONST 
    0xe69: ve69(0x1fe41) = CONST 
    0xe6c: JUMP ve69(0x1fe41)

    Begin block 0x1fe41
    prev=[0xe1f], succ=[]
    =================================
    0x1fe46: RETURNPRIVATE vd59arg2, ve67(0x0)

    Begin block 0xe6d
    prev=[0xe19], succ=[0xe90, 0xeba]
    =================================
    0xe6e: ve6e(0x1) = CONST 
    0xe70: ve70(0xa0) = CONST 
    0xe72: ve72(0x2) = CONST 
    0xe74: ve74(0x10000000000000000000000000000000000000000) = EXP ve72(0x2), ve70(0xa0)
    0xe75: ve75(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve74(0x10000000000000000000000000000000000000000), ve6e(0x1)
    0xe77: ve77 = AND vd59arg1, ve75(0xffffffffffffffffffffffffffffffffffffffff)
    0xe78: ve78(0x0) = CONST 
    0xe7c: MSTORE ve78(0x0), ve77
    0xe7d: ve7d(0x5) = CONST 
    0xe7f: ve7f(0x20) = CONST 
    0xe81: MSTORE ve7f(0x20), ve7d(0x5)
    0xe82: ve82(0x40) = CONST 
    0xe85: ve85 = SHA3 ve78(0x0), ve82(0x40)
    0xe86: ve86 = SLOAD ve85
    0xe87: ve87 = TIMESTAMP 
    0xe89: ve89 = GT ve86, ve87
    0xe8b: ve8b = ISZERO ve89
    0xe8c: ve8c(0xeba) = CONST 
    0xe8f: JUMPI ve8c(0xeba), ve8b

    Begin block 0xe90
    prev=[0xe6d], succ=[0xeba]
    =================================
    0xe91: ve91(0x1) = CONST 
    0xe93: ve93(0xa0) = CONST 
    0xe95: ve95(0x2) = CONST 
    0xe97: ve97(0x10000000000000000000000000000000000000000) = EXP ve95(0x2), ve93(0xa0)
    0xe98: ve98(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve97(0x10000000000000000000000000000000000000000), ve91(0x1)
    0xe9a: ve9a = AND vd59arg1, ve98(0xffffffffffffffffffffffffffffffffffffffff)
    0xe9b: ve9b(0x0) = CONST 
    0xe9f: MSTORE ve9b(0x0), ve9a
    0xea0: vea0(0x5) = CONST 
    0xea2: vea2(0x20) = CONST 
    0xea4: MSTORE vea2(0x20), vea0(0x5)
    0xea5: vea5(0x40) = CONST 
    0xea8: vea8 = SHA3 ve9b(0x0), vea5(0x40)
    0xea9: vea9(0x1) = CONST 
    0xead: vead = ADD vea9(0x1), vea8
    0xeae: veae = SLOAD vead
    0xeaf: veaf(0x100) = CONST 
    0xeb3: veb3 = DIV veae, veaf(0x100)
    0xeb4: veb4(0xff) = CONST 
    0xeb6: veb6 = AND veb4(0xff), veb3
    0xeb7: veb7 = ISZERO veb6
    0xeb8: veb8 = ISZERO veb7
    0xeb9: veb9 = EQ veb8, vea9(0x1)
    0x9dc6: v9dc6(0xeba) = CONST 
    0x9de6: JUMP v9dc6(0xeba)

    Begin block 0xeba
    prev=[0xe6d, 0xe90], succ=[0xec0, 0xf0e]
    =================================
    0xeba_0x0: veba_0 = PHI ve89, veb9
    0xebb: vebb = ISZERO veba_0
    0xebc: vebc(0xf0e) = CONST 
    0xebf: JUMPI vebc(0xf0e), vebb

    Begin block 0xec0
    prev=[0xeba], succ=[0x1fe66]
    =================================
    0xec1: vec1(0x1) = CONST 
    0xec3: vec3(0xa0) = CONST 
    0xec5: vec5(0x2) = CONST 
    0xec7: vec7(0x10000000000000000000000000000000000000000) = EXP vec5(0x2), vec3(0xa0)
    0xec8: vec8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vec7(0x10000000000000000000000000000000000000000), vec1(0x1)
    0xec9: vec9 = AND vec8(0xffffffffffffffffffffffffffffffffffffffff), vd59arg1
    0xeca: veca = CALLER 
    0xecb: vecb(0x1) = CONST 
    0xecd: vecd(0xa0) = CONST 
    0xecf: vecf(0x2) = CONST 
    0xed1: ved1(0x10000000000000000000000000000000000000000) = EXP vecf(0x2), vecd(0xa0)
    0xed2: ved2(0xffffffffffffffffffffffffffffffffffffffff) = SUB ved1(0x10000000000000000000000000000000000000000), vecb(0x1)
    0xed3: ved3 = AND ved2(0xffffffffffffffffffffffffffffffffffffffff), veca
    0xed4: ved4(0x9afa4bbee84237d6edfd62a23e6fe062ff3073a421c564307d695b24b5e50d73) = CONST 
    0xef6: vef6(0x40) = CONST 
    0xef8: vef8 = MLOAD vef6(0x40)
    0xefb: MSTORE vef8, vd59arg0
    0xefc: vefc(0x20) = CONST 
    0xefe: vefe = ADD vefc(0x20), vef8
    0xeff: veff(0x40) = CONST 
    0xf01: vf01 = MLOAD veff(0x40)
    0xf04: vf04 = SUB vefe, vf01
    0xf06: LOG3 vf01, vf04, ved4(0x9afa4bbee84237d6edfd62a23e6fe062ff3073a421c564307d695b24b5e50d73), ved3, vec9
    0xf08: vf08(0x0) = CONST 
    0xf0a: vf0a(0x1fe66) = CONST 
    0xf0d: JUMP vf0a(0x1fe66)

    Begin block 0x1fe66
    prev=[0xec0], succ=[]
    =================================
    0x1fe6b: RETURNPRIVATE vd59arg2, vf08(0x0)

    Begin block 0xf0e
    prev=[0xeba], succ=[0x1fe8b]
    =================================
    0xf0f: vf0f(0x1fe8b) = CONST 
    0xf14: vf14(0x11ad) = CONST 
    0xf17: vf17_0 = CALLPRIVATE vf14(0x11ad), vd59arg0, vd59arg1, vf0f(0x1fe8b)

    Begin block 0x1fe8b
    prev=[0xf0e], succ=[0x273d1]
    =================================
    0x1fe8e: v1fe8e(0x273d1) = CONST 
    0x1fe91: JUMP v1fe8e(0x273d1)

    Begin block 0x273d1
    prev=[0x1fe8b], succ=[]
    =================================
    0x273d6: RETURNPRIVATE vd59arg2, vf17_0

}

function 0xf18(vf18arg0, vf18arg1) private {
    Begin block 0xf18
    prev=[], succ=[0xf2f, 0xf33]
    =================================
    0xf19: vf19(0x3) = CONST 
    0xf1b: vf1b = SLOAD vf19(0x3)
    0xf1c: vf1c = CALLER 
    0xf1d: vf1d(0x1) = CONST 
    0xf1f: vf1f(0xa0) = CONST 
    0xf21: vf21(0x2) = CONST 
    0xf23: vf23(0x10000000000000000000000000000000000000000) = EXP vf21(0x2), vf1f(0xa0)
    0xf24: vf24(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf23(0x10000000000000000000000000000000000000000), vf1d(0x1)
    0xf27: vf27 = AND vf24(0xffffffffffffffffffffffffffffffffffffffff), vf1c
    0xf29: vf29 = AND vf1b, vf24(0xffffffffffffffffffffffffffffffffffffffff)
    0xf2a: vf2a = EQ vf29, vf27
    0xf2b: vf2b(0xf33) = CONST 
    0xf2e: JUMPI vf2b(0xf33), vf2a

    Begin block 0xf2f
    prev=[0xf18], succ=[]
    =================================
    0xf2f: vf2f(0x0) = CONST 
    0xf32: REVERT vf2f(0x0), vf2f(0x0)

    Begin block 0xf33
    prev=[0xf18], succ=[0x1feb1]
    =================================
    0xf34: vf34(0x1feb1) = CONST 
    0xf38: vf38(0x0) = CONST 
    0xf3b: vf3b(0x0) = CONST 
    0xf3d: vf3d(0xa43) = CONST 
    0xf40: CALLPRIVATE vf3d(0xa43), vf3b(0x0), vf38(0x0), vf38(0x0), vf18arg0, vf34(0x1feb1)

    Begin block 0x1feb1
    prev=[0xf33], succ=[]
    =================================
    0x1feb3: RETURNPRIVATE vf18arg1

}

