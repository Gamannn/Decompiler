// ---- Gigahorse recovered facts ----
// Contract: b05_contract_169
// Public functions (20):
//   TRANSFER_PROXY()  [0x96d6401d]
//   addSigner(address)  [0xeb12d61e]
//   allowance(address,address)  [0xdd62ed3e]
//   balanceOf(address)  [0x70a08231]
//   balances(address)  [0x27e235e3]
//   decimals()  [0x313ce567]
//   deposit(uint256,uint256)  [0xe2bbb158]
//   depositLock(address)  [0xcc891023]
//   fallback()  [0x00000000]
//   isValidSignature(bytes32,uint8,bytes32,bytes32)  [0x8b257d3d]
//   keccak(address,address,uint256)  [0x74f1d6ce]
//   name()  [0x6fdde03]
//   originalToken()  [0xe7c1cb5]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw(uint8,bytes32,bytes32,uint256,uint256)  [0x9a0d6247]
// Storage (10 entries):
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (5):
//   addSigner(address) guarded by 0x4
//   deposit(uint256,uint256) guarded by 0x9
//   transferFrom(address,address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x2_0_19 [owner/access-guarded]
//   withdraw(uint8,bytes32,bytes32,uint256,uint256) guarded by 0x9
//   withdraw(uint8,bytes32,bytes32,uint256,uint256) guarded by 0xa
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x26d62]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1a562: v1a562(0x26d62) = CONST 
    0x1a582: JUMPI v1a562(0x26d62), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x27762]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x1af62: v1af62(0x27762) = CONST 
    0x1af82: JUMPI v1af62(0x27762), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x28162]
    =================================
    0x41: v41(0xe7c1cb5) = CONST 
    0x46: v46 = EQ v41(0xe7c1cb5), v34
    0x1b962: v1b962(0x28162) = CONST 
    0x1b982: JUMPI v1b962(0x28162), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x28b62]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x1c362: v1c362(0x28b62) = CONST 
    0x1c382: JUMPI v1c362(0x28b62), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x29562]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x1cd62: v1cd62(0x29562) = CONST 
    0x1cd82: JUMPI v1cd62(0x29562), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x29f62]
    =================================
    0x62: v62(0x27e235e3) = CONST 
    0x67: v67 = EQ v62(0x27e235e3), v34
    0x1d762: v1d762(0x29f62) = CONST 
    0x1d782: JUMPI v1d762(0x29f62), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2a962]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x1e162: v1e162(0x2a962) = CONST 
    0x1e182: JUMPI v1e162(0x2a962), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2b362]
    =================================
    0x78: v78(0x70a08231) = CONST 
    0x7d: v7d = EQ v78(0x70a08231), v34
    0x1eb62: v1eb62(0x2b362) = CONST 
    0x1eb82: JUMPI v1eb62(0x2b362), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2bd62]
    =================================
    0x83: v83(0x74f1d6ce) = CONST 
    0x88: v88 = EQ v83(0x74f1d6ce), v34
    0x1f562: v1f562(0x2bd62) = CONST 
    0x1f582: JUMPI v1f562(0x2bd62), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2c762]
    =================================
    0x8e: v8e(0x8b257d3d) = CONST 
    0x93: v93 = EQ v8e(0x8b257d3d), v34
    0x1ff62: v1ff62(0x2c762) = CONST 
    0x1ff82: JUMPI v1ff62(0x2c762), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2d162]
    =================================
    0x99: v99(0x8da5cb5b) = CONST 
    0x9e: v9e = EQ v99(0x8da5cb5b), v34
    0x20962: v20962(0x2d162) = CONST 
    0x20982: JUMPI v20962(0x2d162), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2db62]
    =================================
    0xa4: va4(0x95d89b41) = CONST 
    0xa9: va9 = EQ va4(0x95d89b41), v34
    0x21362: v21362(0x2db62) = CONST 
    0x21382: JUMPI v21362(0x2db62), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2e562]
    =================================
    0xaf: vaf(0x96d6401d) = CONST 
    0xb4: vb4 = EQ vaf(0x96d6401d), v34
    0x21d62: v21d62(0x2e562) = CONST 
    0x21d82: JUMPI v21d62(0x2e562), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2ef62]
    =================================
    0xba: vba(0x9a0d6247) = CONST 
    0xbf: vbf = EQ vba(0x9a0d6247), v34
    0x22762: v22762(0x2ef62) = CONST 
    0x22782: JUMPI v22762(0x2ef62), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2f962]
    =================================
    0xc5: vc5(0xa9059cbb) = CONST 
    0xca: vca = EQ vc5(0xa9059cbb), v34
    0x23162: v23162(0x2f962) = CONST 
    0x23182: JUMPI v23162(0x2f962), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x30362]
    =================================
    0xd0: vd0(0xcc891023) = CONST 
    0xd5: vd5 = EQ vd0(0xcc891023), v34
    0x23b62: v23b62(0x30362) = CONST 
    0x23b82: JUMPI v23b62(0x30362), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x30d62]
    =================================
    0xdb: vdb(0xdd62ed3e) = CONST 
    0xe0: ve0 = EQ vdb(0xdd62ed3e), v34
    0x24562: v24562(0x30d62) = CONST 
    0x24582: JUMPI v24562(0x30d62), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x31762]
    =================================
    0xe6: ve6(0xe2bbb158) = CONST 
    0xeb: veb = EQ ve6(0xe2bbb158), v34
    0x24f62: v24f62(0x31762) = CONST 
    0x24f82: JUMPI v24f62(0x31762), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x32162]
    =================================
    0xf1: vf1(0xeb12d61e) = CONST 
    0xf6: vf6 = EQ vf1(0xeb12d61e), v34
    0x25962: v25962(0x32162) = CONST 
    0x25982: JUMPI v25962(0x32162), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x26d62, 0x32b62]
    =================================
    0xfc: vfc(0xf2fde38b) = CONST 
    0x101: v101 = EQ vfc(0xf2fde38b), v34
    0x26362: v26362(0x32b62) = CONST 
    0x26382: JUMPI v26362(0x32b62), v101

    Begin block 0x26d62
    prev=[0x0, 0xfb], succ=[]
    =================================
    0x26d82: v26d82(0x106) = CONST 
    0x26da2: CALLPRIVATE v26d82(0x106)

    Begin block 0x32b62
    prev=[0xfb], succ=[]
    =================================
    0x32b82: v32b82(0x3d3) = CONST 
    0x32ba2: CALLPRIVATE v32b82(0x3d3)

    Begin block 0x32162
    prev=[0xf0], succ=[]
    =================================
    0x32182: v32182(0x3b2) = CONST 
    0x321a2: CALLPRIVATE v32182(0x3b2)

    Begin block 0x31762
    prev=[0xe5], succ=[]
    =================================
    0x31782: v31782(0x3a4) = CONST 
    0x317a2: CALLPRIVATE v31782(0x3a4)

    Begin block 0x30d62
    prev=[0xda], succ=[]
    =================================
    0x30d82: v30d82(0x37d) = CONST 
    0x30da2: CALLPRIVATE v30d82(0x37d)

    Begin block 0x30362
    prev=[0xcf], succ=[]
    =================================
    0x30382: v30382(0x35c) = CONST 
    0x303a2: CALLPRIVATE v30382(0x35c)

    Begin block 0x2f962
    prev=[0xc4], succ=[]
    =================================
    0x2f982: v2f982(0x338) = CONST 
    0x2f9a2: CALLPRIVATE v2f982(0x338)

    Begin block 0x2ef62
    prev=[0xb9], succ=[]
    =================================
    0x2ef82: v2ef82(0x311) = CONST 
    0x2efa2: CALLPRIVATE v2ef82(0x311)

    Begin block 0x2e562
    prev=[0xae], succ=[]
    =================================
    0x2e582: v2e582(0x2fc) = CONST 
    0x2e5a2: CALLPRIVATE v2e582(0x2fc)

    Begin block 0x2db62
    prev=[0xa3], succ=[]
    =================================
    0x2db82: v2db82(0x2e7) = CONST 
    0x2dba2: CALLPRIVATE v2db82(0x2e7)

    Begin block 0x2d162
    prev=[0x98], succ=[]
    =================================
    0x2d182: v2d182(0x2d2) = CONST 
    0x2d1a2: CALLPRIVATE v2d182(0x2d2)

    Begin block 0x2c762
    prev=[0x8d], succ=[]
    =================================
    0x2c782: v2c782(0x29a) = CONST 
    0x2c7a2: CALLPRIVATE v2c782(0x29a)

    Begin block 0x2bd62
    prev=[0x82], succ=[]
    =================================
    0x2bd82: v2bd82(0x270) = CONST 
    0x2bda2: CALLPRIVATE v2bd82(0x270)

    Begin block 0x2b362
    prev=[0x77], succ=[]
    =================================
    0x2b382: v2b382(0x24f) = CONST 
    0x2b3a2: CALLPRIVATE v2b382(0x24f)

    Begin block 0x2a962
    prev=[0x6c], succ=[]
    =================================
    0x2a982: v2a982(0x23a) = CONST 
    0x2a9a2: CALLPRIVATE v2a982(0x23a)

    Begin block 0x29f62
    prev=[0x61], succ=[]
    =================================
    0x29f82: v29f82(0x219) = CONST 
    0x29fa2: CALLPRIVATE v29f82(0x219)

    Begin block 0x29562
    prev=[0x56], succ=[]
    =================================
    0x29582: v29582(0x1ed) = CONST 
    0x295a2: CALLPRIVATE v29582(0x1ed)

    Begin block 0x28b62
    prev=[0x4b], succ=[]
    =================================
    0x28b82: v28b82(0x1c6) = CONST 
    0x28ba2: CALLPRIVATE v28b82(0x1c6)

    Begin block 0x28162
    prev=[0x40], succ=[]
    =================================
    0x28182: v28182(0x195) = CONST 
    0x281a2: CALLPRIVATE v28182(0x195)

    Begin block 0x27762
    prev=[0xd], succ=[]
    =================================
    0x27782: v27782(0x10b) = CONST 
    0x277a2: CALLPRIVATE v27782(0x10b)

}

function fallback()() public {
    Begin block 0x106
    prev=[], succ=[]
    =================================
    0x107: v107(0x0) = CONST 
    0x10a: REVERT v107(0x0), v107(0x0)

}

function name()() public {
    Begin block 0x10b
    prev=[], succ=[0x113, 0x117]
    =================================
    0x10c: v10c = CALLVALUE 
    0x10e: v10e = ISZERO v10c
    0x10f: v10f(0x117) = CONST 
    0x112: JUMPI v10f(0x117), v10e

    Begin block 0x113
    prev=[0x10b], succ=[]
    =================================
    0x113: v113(0x0) = CONST 
    0x116: REVERT v113(0x0), v113(0x0)

    Begin block 0x117
    prev=[0x10b], succ=[0xa43c]
    =================================
    0x119: v119(0xa43c) = CONST 
    0x11c: v11c(0x3f4) = CONST 
    0x11f: v11f_0, v11f_1 = CALLPRIVATE v11c(0x3f4), v119(0xa43c)

    Begin block 0xa43c
    prev=[0x117], succ=[0x1420x10b]
    =================================
    0xa43d: va43d(0x40) = CONST 
    0xa440: va440 = MLOAD va43d(0x40)
    0xa441: va441(0x20) = CONST 
    0xa445: MSTORE va440, va441(0x20)
    0xa447: va447 = MLOAD v11f_0
    0xa44a: va44a = ADD va440, va441(0x20)
    0xa44b: MSTORE va44a, va447
    0xa44d: va44d = MLOAD v11f_0
    0xa454: va454 = ADD va440, va43d(0x40)
    0xa457: va457 = ADD v11f_0, va441(0x20)
    0xa45c: va45c(0x0) = CONST 
    0xb90a: vb90a(0x142) = CONST 
    0xb92a: JUMP vb90a(0x142)

    Begin block 0x1420x10b
    prev=[0xa43c, 0x14b0x10b], succ=[0x14b0x10b, 0x15a0x10b]
    =================================
    0x1420x10b_0x0: v14210b_0 = PHI va45c(0x0), v10b155
    0x1450x10b: v10b145 = LT v14210b_0, va44d
    0x1460x10b: v10b146 = ISZERO v10b145
    0x1470x10b: v10b147(0x15a) = CONST 
    0x14a0x10b: JUMPI v10b147(0x15a), v10b146

    Begin block 0x14b0x10b
    prev=[0x1420x10b], succ=[0x1420x10b]
    =================================
    0x14b0x10b_0x0: v14b10b_0 = PHI va45c(0x0), v10b155
    0x14d0x10b: v10b14d = ADD v14b10b_0, va457
    0x14e0x10b: v10b14e = MLOAD v10b14d
    0x1510x10b: v10b151 = ADD v14b10b_0, va454
    0x1520x10b: MSTORE v10b151, v10b14e
    0x1530x10b: v10b153(0x20) = CONST 
    0x1550x10b: v10b155 = ADD v10b153(0x20), v14b10b_0
    0x1560x10b: v10b156(0x142) = CONST 
    0x1590x10b: JUMP v10b156(0x142)

    Begin block 0x15a0x10b
    prev=[0x1420x10b], succ=[0x16e0x10b, 0x1870x10b]
    =================================
    0x1630x10b: v10b163 = ADD va44d, va454
    0x1650x10b: v10b165(0x1f) = CONST 
    0x1670x10b: v10b167 = AND v10b165(0x1f), va44d
    0x1690x10b: v10b169 = ISZERO v10b167
    0x16a0x10b: v10b16a(0x187) = CONST 
    0x16d0x10b: JUMPI v10b16a(0x187), v10b169

    Begin block 0x16e0x10b
    prev=[0x15a0x10b], succ=[0x1870x10b]
    =================================
    0x1700x10b: v10b170 = SUB v10b163, v10b167
    0x1720x10b: v10b172 = MLOAD v10b170
    0x1730x10b: v10b173(0x1) = CONST 
    0x1760x10b: v10b176(0x20) = CONST 
    0x1780x10b: v10b178 = SUB v10b176(0x20), v10b167
    0x1790x10b: v10b179(0x100) = CONST 
    0x17c0x10b: v10b17c = EXP v10b179(0x100), v10b178
    0x17d0x10b: v10b17d = SUB v10b17c, v10b173(0x1)
    0x17e0x10b: v10b17e = NOT v10b17d
    0x17f0x10b: v10b17f = AND v10b17e, v10b172
    0x1810x10b: MSTORE v10b170, v10b17f
    0x1820x10b: v10b182(0x20) = CONST 
    0x1840x10b: v10b184 = ADD v10b182(0x20), v10b170
    0x1fee0x10b: v10b1fee(0x187) = CONST 
    0x200e0x10b: JUMP v10b1fee(0x187)

    Begin block 0x1870x10b
    prev=[0x15a0x10b, 0x16e0x10b], succ=[]
    =================================
    0x1870x10b_0x1: v18710b_1 = PHI v10b184, v10b163
    0x18d0x10b: v10b18d(0x40) = CONST 
    0x18f0x10b: v10b18f = MLOAD v10b18d(0x40)
    0x1920x10b: v10b192 = SUB v18710b_1, v10b18f
    0x1940x10b: RETURN v10b18f, v10b192

}

function originalToken()() public {
    Begin block 0x195
    prev=[], succ=[0x19d, 0x1a1]
    =================================
    0x196: v196 = CALLVALUE 
    0x198: v198 = ISZERO v196
    0x199: v199(0x1a1) = CONST 
    0x19c: JUMPI v199(0x1a1), v198

    Begin block 0x19d
    prev=[0x195], succ=[]
    =================================
    0x19d: v19d(0x0) = CONST 
    0x1a0: REVERT v19d(0x0), v19d(0x0)

    Begin block 0x1a1
    prev=[0x195], succ=[0x482]
    =================================
    0x1a3: v1a3(0xb94a) = CONST 
    0x1a6: v1a6(0x482) = CONST 
    0x1a9: JUMP v1a6(0x482)

    Begin block 0x482
    prev=[0x1a1], succ=[0xb94a]
    =================================
    0x483: v483(0x8) = CONST 
    0x485: v485 = SLOAD v483(0x8)
    0x486: v486(0x1) = CONST 
    0x488: v488(0xa0) = CONST 
    0x48a: v48a(0x2) = CONST 
    0x48c: v48c(0x10000000000000000000000000000000000000000) = EXP v48a(0x2), v488(0xa0)
    0x48d: v48d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v48c(0x10000000000000000000000000000000000000000), v486(0x1)
    0x48e: v48e = AND v48d(0xffffffffffffffffffffffffffffffffffffffff), v485
    0x490: JUMP v1a3(0xb94a)

    Begin block 0xb94a
    prev=[0x482], succ=[]
    =================================
    0xb94b: vb94b(0x40) = CONST 
    0xb94e: vb94e = MLOAD vb94b(0x40)
    0xb94f: vb94f(0x1) = CONST 
    0xb951: vb951(0xa0) = CONST 
    0xb953: vb953(0x2) = CONST 
    0xb955: vb955(0x10000000000000000000000000000000000000000) = EXP vb953(0x2), vb951(0xa0)
    0xb956: vb956(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb955(0x10000000000000000000000000000000000000000), vb94f(0x1)
    0xb959: vb959 = AND v48e, vb956(0xffffffffffffffffffffffffffffffffffffffff)
    0xb95b: MSTORE vb94e, vb959
    0xb95c: vb95c = MLOAD vb94b(0x40)
    0xb960: vb960 = SUB vb94e, vb95c
    0xb961: vb961(0x20) = CONST 
    0xb963: vb963 = ADD vb961(0x20), vb960
    0xb965: RETURN vb95c, vb963

}

function totalSupply()() public {
    Begin block 0x1c6
    prev=[], succ=[0x1ce, 0x1d2]
    =================================
    0x1c7: v1c7 = CALLVALUE 
    0x1c9: v1c9 = ISZERO v1c7
    0x1ca: v1ca(0x1d2) = CONST 
    0x1cd: JUMPI v1ca(0x1d2), v1c9

    Begin block 0x1ce
    prev=[0x1c6], succ=[]
    =================================
    0x1ce: v1ce(0x0) = CONST 
    0x1d1: REVERT v1ce(0x0), v1ce(0x0)

    Begin block 0x1d2
    prev=[0x1c6], succ=[0x491]
    =================================
    0x1d4: v1d4(0xb985) = CONST 
    0x1d7: v1d7(0x491) = CONST 
    0x1da: JUMP v1d7(0x491)

    Begin block 0x491
    prev=[0x1d2], succ=[0xb985]
    =================================
    0x492: v492(0x1) = CONST 
    0x494: v494 = SLOAD v492(0x1)
    0x496: JUMP v1d4(0xb985)

    Begin block 0xb985
    prev=[0x491], succ=[]
    =================================
    0xb986: vb986(0x40) = CONST 
    0xb989: vb989 = MLOAD vb986(0x40)
    0xb98c: MSTORE vb989, v494
    0xb98d: vb98d = MLOAD vb986(0x40)
    0xb991: vb991 = SUB vb989, vb98d
    0xb992: vb992(0x20) = CONST 
    0xb994: vb994 = ADD vb992(0x20), vb991
    0xb996: RETURN vb98d, vb994

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1ed
    prev=[], succ=[0x1f5, 0x1f9]
    =================================
    0x1ee: v1ee = CALLVALUE 
    0x1f0: v1f0 = ISZERO v1ee
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1ed], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1ed], succ=[0x497]
    =================================
    0x1fb: v1fb(0xb9b6) = CONST 
    0x1fe: v1fe(0x1) = CONST 
    0x200: v200(0xa0) = CONST 
    0x202: v202(0x2) = CONST 
    0x204: v204(0x10000000000000000000000000000000000000000) = EXP v202(0x2), v200(0xa0)
    0x205: v205(0xffffffffffffffffffffffffffffffffffffffff) = SUB v204(0x10000000000000000000000000000000000000000), v1fe(0x1)
    0x206: v206(0x4) = CONST 
    0x208: v208 = CALLDATALOAD v206(0x4)
    0x20a: v20a = AND v205(0xffffffffffffffffffffffffffffffffffffffff), v208
    0x20c: v20c(0x24) = CONST 
    0x20e: v20e = CALLDATALOAD v20c(0x24)
    0x20f: v20f = AND v20e, v205(0xffffffffffffffffffffffffffffffffffffffff)
    0x210: v210(0x44) = CONST 
    0x212: v212 = CALLDATALOAD v210(0x44)
    0x213: v213(0x497) = CONST 
    0x216: JUMP v213(0x497)

    Begin block 0x497
    prev=[0x1f9], succ=[0x4ae, 0x4c0]
    =================================
    0x498: v498(0x2) = CONST 
    0x49a: v49a = SLOAD v498(0x2)
    0x49b: v49b(0x1) = CONST 
    0x49d: v49d(0xa0) = CONST 
    0x49f: v49f(0x2) = CONST 
    0x4a1: v4a1(0x10000000000000000000000000000000000000000) = EXP v49f(0x2), v49d(0xa0)
    0x4a2: v4a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a1(0x10000000000000000000000000000000000000000), v49b(0x1)
    0x4a5: v4a5 = AND v4a2(0xffffffffffffffffffffffffffffffffffffffff), v20f
    0x4a7: v4a7 = AND v49a, v4a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a8: v4a8 = EQ v4a7, v4a5
    0x4aa: v4aa(0x4c0) = CONST 
    0x4ad: JUMPI v4aa(0x4c0), v4a8

    Begin block 0x4ae
    prev=[0x497], succ=[0x4c0]
    =================================
    0x4af: v4af(0x2) = CONST 
    0x4b1: v4b1 = SLOAD v4af(0x2)
    0x4b2: v4b2(0x1) = CONST 
    0x4b4: v4b4(0xa0) = CONST 
    0x4b6: v4b6(0x2) = CONST 
    0x4b8: v4b8(0x10000000000000000000000000000000000000000) = EXP v4b6(0x2), v4b4(0xa0)
    0x4b9: v4b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b8(0x10000000000000000000000000000000000000000), v4b2(0x1)
    0x4bc: v4bc = AND v4b9(0xffffffffffffffffffffffffffffffffffffffff), v20a
    0x4be: v4be = AND v4b1, v4b9(0xffffffffffffffffffffffffffffffffffffffff)
    0x4bf: v4bf = EQ v4be, v4bc
    0x3dee: v3dee(0x4c0) = CONST 
    0x3e0e: JUMP v3dee(0x4c0)

    Begin block 0x4c0
    prev=[0x497, 0x4ae], succ=[0x4c7, 0x4cb]
    =================================
    0x4c0_0x0: v4c0_0 = PHI v4a8, v4bf
    0x4c1: v4c1 = ISZERO v4c0_0
    0x4c2: v4c2 = ISZERO v4c1
    0x4c3: v4c3(0x4cb) = CONST 
    0x4c6: JUMPI v4c3(0x4cb), v4c2

    Begin block 0x4c7
    prev=[0x4c0], succ=[]
    =================================
    0x4c7: v4c7(0x0) = CONST 
    0x4ca: REVERT v4c7(0x0), v4c7(0x0)

    Begin block 0x4cb
    prev=[0x4c0], succ=[0x4e2, 0x4e3]
    =================================
    0x4cc: v4cc(0x3) = CONST 
    0x4ce: v4ce = SLOAD v4cc(0x3)
    0x4cf: v4cf = CALLER 
    0x4d0: v4d0(0x1) = CONST 
    0x4d2: v4d2(0xa0) = CONST 
    0x4d4: v4d4(0x2) = CONST 
    0x4d6: v4d6(0x10000000000000000000000000000000000000000) = EXP v4d4(0x2), v4d2(0xa0)
    0x4d7: v4d7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d6(0x10000000000000000000000000000000000000000), v4d0(0x1)
    0x4da: v4da = AND v4d7(0xffffffffffffffffffffffffffffffffffffffff), v4cf
    0x4dc: v4dc = AND v4ce, v4d7(0xffffffffffffffffffffffffffffffffffffffff)
    0x4dd: v4dd = EQ v4dc, v4da
    0x4de: v4de(0x4e3) = CONST 
    0x4e1: JUMPI v4de(0x4e3), v4dd

    Begin block 0x4e2
    prev=[0x4cb], succ=[]
    =================================
    0x4e2: THROW 

    Begin block 0x4e3
    prev=[0x4cb], succ=[0x50c]
    =================================
    0x4e4: v4e4(0x1) = CONST 
    0x4e6: v4e6(0xa0) = CONST 
    0x4e8: v4e8(0x2) = CONST 
    0x4ea: v4ea(0x10000000000000000000000000000000000000000) = EXP v4e8(0x2), v4e6(0xa0)
    0x4eb: v4eb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ea(0x10000000000000000000000000000000000000000), v4e4(0x1)
    0x4ed: v4ed = AND v20f, v4eb(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ee: v4ee(0x0) = CONST 
    0x4f2: MSTORE v4ee(0x0), v4ed
    0x4f3: v4f3(0xa) = CONST 
    0x4f5: v4f5(0x20) = CONST 
    0x4f7: MSTORE v4f5(0x20), v4f3(0xa)
    0x4f8: v4f8(0x40) = CONST 
    0x4fb: v4fb = SHA3 v4ee(0x0), v4f8(0x40)
    0x4fc: v4fc = SLOAD v4fb
    0x4fd: v4fd(0x50c) = CONST 
    0x502: v502(0xffffffff) = CONST 
    0x507: v507(0xa94) = CONST 
    0x50a: v50a(0xa94) = AND v507(0xa94), v502(0xffffffff)
    0x50b: v50b_0 = CALLPRIVATE v50a(0xa94), v212, v4fc, v4fd(0x50c)

    Begin block 0x50c
    prev=[0x4e3], succ=[0x541]
    =================================
    0x50d: v50d(0x1) = CONST 
    0x50f: v50f(0xa0) = CONST 
    0x511: v511(0x2) = CONST 
    0x513: v513(0x10000000000000000000000000000000000000000) = EXP v511(0x2), v50f(0xa0)
    0x514: v514(0xffffffffffffffffffffffffffffffffffffffff) = SUB v513(0x10000000000000000000000000000000000000000), v50d(0x1)
    0x517: v517 = AND v20f, v514(0xffffffffffffffffffffffffffffffffffffffff)
    0x518: v518(0x0) = CONST 
    0x51c: MSTORE v518(0x0), v517
    0x51d: v51d(0xa) = CONST 
    0x51f: v51f(0x20) = CONST 
    0x521: MSTORE v51f(0x20), v51d(0xa)
    0x522: v522(0x40) = CONST 
    0x526: v526 = SHA3 v518(0x0), v522(0x40)
    0x52a: SSTORE v526, v50b_0
    0x52d: v52d = AND v20a, v514(0xffffffffffffffffffffffffffffffffffffffff)
    0x52f: MSTORE v518(0x0), v52d
    0x530: v530 = SHA3 v518(0x0), v522(0x40)
    0x531: v531 = SLOAD v530
    0x532: v532(0x541) = CONST 
    0x537: v537(0xffffffff) = CONST 
    0x53c: v53c(0xaaa) = CONST 
    0x53f: v53f(0xaaa) = AND v53c(0xaaa), v537(0xffffffff)
    0x540: v540_0 = CALLPRIVATE v53f(0xaaa), v212, v531, v532(0x541)

    Begin block 0x541
    prev=[0x50c], succ=[0xb9b6]
    =================================
    0x542: v542(0x1) = CONST 
    0x544: v544(0xa0) = CONST 
    0x546: v546(0x2) = CONST 
    0x548: v548(0x10000000000000000000000000000000000000000) = EXP v546(0x2), v544(0xa0)
    0x549: v549(0xffffffffffffffffffffffffffffffffffffffff) = SUB v548(0x10000000000000000000000000000000000000000), v542(0x1)
    0x54c: v54c = AND v20a, v549(0xffffffffffffffffffffffffffffffffffffffff)
    0x54d: v54d(0x0) = CONST 
    0x551: MSTORE v54d(0x0), v54c
    0x552: v552(0xa) = CONST 
    0x554: v554(0x20) = CONST 
    0x558: MSTORE v554(0x20), v552(0xa)
    0x559: v559(0x40) = CONST 
    0x55e: v55e = SHA3 v54d(0x0), v559(0x40)
    0x562: SSTORE v55e, v540_0
    0x564: v564 = MLOAD v559(0x40)
    0x567: MSTORE v564, v212
    0x569: v569 = MLOAD v559(0x40)
    0x56c: v56c = AND v20f, v549(0xffffffffffffffffffffffffffffffffffffffff)
    0x570: v570(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x595: v595 = SUB v564, v569
    0x598: v598 = ADD v554(0x20), v595
    0x59a: LOG3 v569, v598, v570(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v54c, v56c
    0x59e: JUMP v1fb(0xb9b6)

    Begin block 0xb9b6
    prev=[0x541], succ=[]
    =================================
    0xb9b7: STOP 

}

function balances(address)() public {
    Begin block 0x219
    prev=[], succ=[0x221, 0x225]
    =================================
    0x21a: v21a = CALLVALUE 
    0x21c: v21c = ISZERO v21a
    0x21d: v21d(0x225) = CONST 
    0x220: JUMPI v21d(0x225), v21c

    Begin block 0x221
    prev=[0x219], succ=[]
    =================================
    0x221: v221(0x0) = CONST 
    0x224: REVERT v221(0x0), v221(0x0)

    Begin block 0x225
    prev=[0x219], succ=[0x59f]
    =================================
    0x227: v227(0xb9d7) = CONST 
    0x22a: v22a(0x1) = CONST 
    0x22c: v22c(0xa0) = CONST 
    0x22e: v22e(0x2) = CONST 
    0x230: v230(0x10000000000000000000000000000000000000000) = EXP v22e(0x2), v22c(0xa0)
    0x231: v231(0xffffffffffffffffffffffffffffffffffffffff) = SUB v230(0x10000000000000000000000000000000000000000), v22a(0x1)
    0x232: v232(0x4) = CONST 
    0x234: v234 = CALLDATALOAD v232(0x4)
    0x235: v235 = AND v234, v231(0xffffffffffffffffffffffffffffffffffffffff)
    0x236: v236(0x59f) = CONST 
    0x239: JUMP v236(0x59f)

    Begin block 0x59f
    prev=[0x225], succ=[0xb9d7]
    =================================
    0x5a0: v5a0(0xa) = CONST 
    0x5a2: v5a2(0x20) = CONST 
    0x5a4: MSTORE v5a2(0x20), v5a0(0xa)
    0x5a5: v5a5(0x0) = CONST 
    0x5a9: MSTORE v5a5(0x0), v235
    0x5aa: v5aa(0x40) = CONST 
    0x5ad: v5ad = SHA3 v5a5(0x0), v5aa(0x40)
    0x5ae: v5ae = SLOAD v5ad
    0x5b0: JUMP v227(0xb9d7)

    Begin block 0xb9d7
    prev=[0x59f], succ=[]
    =================================
    0xb9d8: vb9d8(0x40) = CONST 
    0xb9db: vb9db = MLOAD vb9d8(0x40)
    0xb9de: MSTORE vb9db, v5ae
    0xb9df: vb9df = MLOAD vb9d8(0x40)
    0xb9e3: vb9e3 = SUB vb9db, vb9df
    0xb9e4: vb9e4(0x20) = CONST 
    0xb9e6: vb9e6 = ADD vb9e4(0x20), vb9e3
    0xb9e8: RETURN vb9df, vb9e6

}

function decimals()() public {
    Begin block 0x23a
    prev=[], succ=[0x242, 0x246]
    =================================
    0x23b: v23b = CALLVALUE 
    0x23d: v23d = ISZERO v23b
    0x23e: v23e(0x246) = CONST 
    0x241: JUMPI v23e(0x246), v23d

    Begin block 0x242
    prev=[0x23a], succ=[]
    =================================
    0x242: v242(0x0) = CONST 
    0x245: REVERT v242(0x0), v242(0x0)

    Begin block 0x246
    prev=[0x23a], succ=[0x5b1]
    =================================
    0x248: v248(0xba08) = CONST 
    0x24b: v24b(0x5b1) = CONST 
    0x24e: JUMP v24b(0x5b1)

    Begin block 0x5b1
    prev=[0x246], succ=[0xba08]
    =================================
    0x5b2: v5b2(0x7) = CONST 
    0x5b4: v5b4 = SLOAD v5b2(0x7)
    0x5b6: JUMP v248(0xba08)

    Begin block 0xba08
    prev=[0x5b1], succ=[]
    =================================
    0xba09: vba09(0x40) = CONST 
    0xba0c: vba0c = MLOAD vba09(0x40)
    0xba0f: MSTORE vba0c, v5b4
    0xba10: vba10 = MLOAD vba09(0x40)
    0xba14: vba14 = SUB vba0c, vba10
    0xba15: vba15(0x20) = CONST 
    0xba17: vba17 = ADD vba15(0x20), vba14
    0xba19: RETURN vba10, vba17

}

function balanceOf(address)() public {
    Begin block 0x24f
    prev=[], succ=[0x257, 0x25b]
    =================================
    0x250: v250 = CALLVALUE 
    0x252: v252 = ISZERO v250
    0x253: v253(0x25b) = CONST 
    0x256: JUMPI v253(0x25b), v252

    Begin block 0x257
    prev=[0x24f], succ=[]
    =================================
    0x257: v257(0x0) = CONST 
    0x25a: REVERT v257(0x0), v257(0x0)

    Begin block 0x25b
    prev=[0x24f], succ=[0xba39]
    =================================
    0x25d: v25d(0xba39) = CONST 
    0x260: v260(0x1) = CONST 
    0x262: v262(0xa0) = CONST 
    0x264: v264(0x2) = CONST 
    0x266: v266(0x10000000000000000000000000000000000000000) = EXP v264(0x2), v262(0xa0)
    0x267: v267(0xffffffffffffffffffffffffffffffffffffffff) = SUB v266(0x10000000000000000000000000000000000000000), v260(0x1)
    0x268: v268(0x4) = CONST 
    0x26a: v26a = CALLDATALOAD v268(0x4)
    0x26b: v26b = AND v26a, v267(0xffffffffffffffffffffffffffffffffffffffff)
    0x26c: v26c(0x5b7) = CONST 
    0x26f: v26f_0 = CALLPRIVATE v26c(0x5b7), v26b, v25d(0xba39)

    Begin block 0xba39
    prev=[0x25b], succ=[]
    =================================
    0xba3a: vba3a(0x40) = CONST 
    0xba3d: vba3d = MLOAD vba3a(0x40)
    0xba40: MSTORE vba3d, v26f_0
    0xba41: vba41 = MLOAD vba3a(0x40)
    0xba45: vba45 = SUB vba3d, vba41
    0xba46: vba46(0x20) = CONST 
    0xba48: vba48 = ADD vba46(0x20), vba45
    0xba4a: RETURN vba41, vba48

}

function keccak(address,address,uint256)() public {
    Begin block 0x270
    prev=[], succ=[0x278, 0x27c]
    =================================
    0x271: v271 = CALLVALUE 
    0x273: v273 = ISZERO v271
    0x274: v274(0x27c) = CONST 
    0x277: JUMPI v274(0x27c), v273

    Begin block 0x278
    prev=[0x270], succ=[]
    =================================
    0x278: v278(0x0) = CONST 
    0x27b: REVERT v278(0x0), v278(0x0)

    Begin block 0x27c
    prev=[0x270], succ=[0x5d2]
    =================================
    0x27e: v27e(0xba6a) = CONST 
    0x281: v281(0x1) = CONST 
    0x283: v283(0xa0) = CONST 
    0x285: v285(0x2) = CONST 
    0x287: v287(0x10000000000000000000000000000000000000000) = EXP v285(0x2), v283(0xa0)
    0x288: v288(0xffffffffffffffffffffffffffffffffffffffff) = SUB v287(0x10000000000000000000000000000000000000000), v281(0x1)
    0x289: v289(0x4) = CONST 
    0x28b: v28b = CALLDATALOAD v289(0x4)
    0x28d: v28d = AND v288(0xffffffffffffffffffffffffffffffffffffffff), v28b
    0x28f: v28f(0x24) = CONST 
    0x291: v291 = CALLDATALOAD v28f(0x24)
    0x292: v292 = AND v291, v288(0xffffffffffffffffffffffffffffffffffffffff)
    0x293: v293(0x44) = CONST 
    0x295: v295 = CALLDATALOAD v293(0x44)
    0x296: v296(0x5d2) = CONST 
    0x299: JUMP v296(0x5d2)

    Begin block 0x5d2
    prev=[0x27c], succ=[0xba6a]
    =================================
    0x5d3: v5d3(0x40) = CONST 
    0x5d6: v5d6 = MLOAD v5d3(0x40)
    0x5d7: v5d7(0x1000000000000000000000000) = CONST 
    0x5e5: v5e5(0x1) = CONST 
    0x5e7: v5e7(0xa0) = CONST 
    0x5e9: v5e9(0x2) = CONST 
    0x5eb: v5eb(0x10000000000000000000000000000000000000000) = EXP v5e9(0x2), v5e7(0xa0)
    0x5ec: v5ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5eb(0x10000000000000000000000000000000000000000), v5e5(0x1)
    0x5ef: v5ef = AND v28d, v5ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f1: v5f1 = MUL v5d7(0x1000000000000000000000000), v5ef
    0x5f3: MSTORE v5d6, v5f1
    0x5f5: v5f5 = AND v292, v5ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f6: v5f6 = MUL v5f5, v5d7(0x1000000000000000000000000)
    0x5f7: v5f7(0x14) = CONST 
    0x5fa: v5fa = ADD v5d6, v5f7(0x14)
    0x5fb: MSTORE v5fa, v5f6
    0x5fc: v5fc(0x28) = CONST 
    0x5ff: v5ff = ADD v5d6, v5fc(0x28)
    0x602: MSTORE v5ff, v295
    0x604: v604 = MLOAD v5d3(0x40)
    0x608: v608 = SUB v5d6, v604
    0x609: v609(0x48) = CONST 
    0x60b: v60b = ADD v609(0x48), v608
    0x60d: v60d = SHA3 v604, v60b
    0x613: JUMP v27e(0xba6a)

    Begin block 0xba6a
    prev=[0x5d2], succ=[]
    =================================
    0xba6b: vba6b(0x40) = CONST 
    0xba6e: vba6e = MLOAD vba6b(0x40)
    0xba71: MSTORE vba6e, v60d
    0xba72: vba72 = MLOAD vba6b(0x40)
    0xba76: vba76 = SUB vba6e, vba72
    0xba77: vba77(0x20) = CONST 
    0xba79: vba79 = ADD vba77(0x20), vba76
    0xba7b: RETURN vba72, vba79

}

function isValidSignature(bytes32,uint8,bytes32,bytes32)() public {
    Begin block 0x29a
    prev=[], succ=[0x2a2, 0x2a6]
    =================================
    0x29b: v29b = CALLVALUE 
    0x29d: v29d = ISZERO v29b
    0x29e: v29e(0x2a6) = CONST 
    0x2a1: JUMPI v29e(0x2a6), v29d

    Begin block 0x2a2
    prev=[0x29a], succ=[]
    =================================
    0x2a2: v2a2(0x0) = CONST 
    0x2a5: REVERT v2a2(0x0), v2a2(0x0)

    Begin block 0x2a6
    prev=[0x29a], succ=[0xba9b]
    =================================
    0x2a8: v2a8(0xba9b) = CONST 
    0x2ab: v2ab(0x4) = CONST 
    0x2ad: v2ad = CALLDATALOAD v2ab(0x4)
    0x2ae: v2ae(0xff) = CONST 
    0x2b0: v2b0(0x24) = CONST 
    0x2b2: v2b2 = CALLDATALOAD v2b0(0x24)
    0x2b3: v2b3 = AND v2b2, v2ae(0xff)
    0x2b4: v2b4(0x44) = CONST 
    0x2b6: v2b6 = CALLDATALOAD v2b4(0x44)
    0x2b7: v2b7(0x64) = CONST 
    0x2b9: v2b9 = CALLDATALOAD v2b7(0x64)
    0x2ba: v2ba(0x614) = CONST 
    0x2bd: v2bd_0 = CALLPRIVATE v2ba(0x614), v2b9, v2b6, v2b3, v2ad, v2a8(0xba9b)

    Begin block 0xba9b
    prev=[0x2a6], succ=[]
    =================================
    0xba9c: vba9c(0x40) = CONST 
    0xba9f: vba9f = MLOAD vba9c(0x40)
    0xbaa1: vbaa1 = ISZERO v2bd_0
    0xbaa2: vbaa2 = ISZERO vbaa1
    0xbaa4: MSTORE vba9f, vbaa2
    0xbaa5: vbaa5 = MLOAD vba9c(0x40)
    0xbaa9: vbaa9 = SUB vba9f, vbaa5
    0xbaaa: vbaaa(0x20) = CONST 
    0xbaac: vbaac = ADD vbaaa(0x20), vbaa9
    0xbaae: RETURN vbaa5, vbaac

}

function owner()() public {
    Begin block 0x2d2
    prev=[], succ=[0x2da, 0x2de]
    =================================
    0x2d3: v2d3 = CALLVALUE 
    0x2d5: v2d5 = ISZERO v2d3
    0x2d6: v2d6(0x2de) = CONST 
    0x2d9: JUMPI v2d6(0x2de), v2d5

    Begin block 0x2da
    prev=[0x2d2], succ=[]
    =================================
    0x2da: v2da(0x0) = CONST 
    0x2dd: REVERT v2da(0x0), v2da(0x0)

    Begin block 0x2de
    prev=[0x2d2], succ=[0x6d7]
    =================================
    0x2e0: v2e0(0xbace) = CONST 
    0x2e3: v2e3(0x6d7) = CONST 
    0x2e6: JUMP v2e3(0x6d7)

    Begin block 0x6d7
    prev=[0x2de], succ=[0xbace]
    =================================
    0x6d8: v6d8(0x2) = CONST 
    0x6da: v6da = SLOAD v6d8(0x2)
    0x6db: v6db(0x1) = CONST 
    0x6dd: v6dd(0xa0) = CONST 
    0x6df: v6df(0x2) = CONST 
    0x6e1: v6e1(0x10000000000000000000000000000000000000000) = EXP v6df(0x2), v6dd(0xa0)
    0x6e2: v6e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6e1(0x10000000000000000000000000000000000000000), v6db(0x1)
    0x6e3: v6e3 = AND v6e2(0xffffffffffffffffffffffffffffffffffffffff), v6da
    0x6e5: JUMP v2e0(0xbace)

    Begin block 0xbace
    prev=[0x6d7], succ=[]
    =================================
    0xbacf: vbacf(0x40) = CONST 
    0xbad2: vbad2 = MLOAD vbacf(0x40)
    0xbad3: vbad3(0x1) = CONST 
    0xbad5: vbad5(0xa0) = CONST 
    0xbad7: vbad7(0x2) = CONST 
    0xbad9: vbad9(0x10000000000000000000000000000000000000000) = EXP vbad7(0x2), vbad5(0xa0)
    0xbada: vbada(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbad9(0x10000000000000000000000000000000000000000), vbad3(0x1)
    0xbadd: vbadd = AND v6e3, vbada(0xffffffffffffffffffffffffffffffffffffffff)
    0xbadf: MSTORE vbad2, vbadd
    0xbae0: vbae0 = MLOAD vbacf(0x40)
    0xbae4: vbae4 = SUB vbad2, vbae0
    0xbae5: vbae5(0x20) = CONST 
    0xbae7: vbae7 = ADD vbae5(0x20), vbae4
    0xbae9: RETURN vbae0, vbae7

}

function symbol()() public {
    Begin block 0x2e7
    prev=[], succ=[0x2ef, 0x2f3]
    =================================
    0x2e8: v2e8 = CALLVALUE 
    0x2ea: v2ea = ISZERO v2e8
    0x2eb: v2eb(0x2f3) = CONST 
    0x2ee: JUMPI v2eb(0x2f3), v2ea

    Begin block 0x2ef
    prev=[0x2e7], succ=[]
    =================================
    0x2ef: v2ef(0x0) = CONST 
    0x2f2: REVERT v2ef(0x0), v2ef(0x0)

    Begin block 0x2f3
    prev=[0x2e7], succ=[0xbb09]
    =================================
    0x2f5: v2f5(0xbb09) = CONST 
    0x2f8: v2f8(0x6e6) = CONST 
    0x2fb: v2fb_0, v2fb_1 = CALLPRIVATE v2f8(0x6e6), v2f5(0xbb09)

    Begin block 0xbb09
    prev=[0x2f3], succ=[0x1420x2e7]
    =================================
    0xbb0a: vbb0a(0x40) = CONST 
    0xbb0d: vbb0d = MLOAD vbb0a(0x40)
    0xbb0e: vbb0e(0x20) = CONST 
    0xbb12: MSTORE vbb0d, vbb0e(0x20)
    0xbb14: vbb14 = MLOAD v2fb_0
    0xbb17: vbb17 = ADD vbb0d, vbb0e(0x20)
    0xbb18: MSTORE vbb17, vbb14
    0xbb1a: vbb1a = MLOAD v2fb_0
    0xbb21: vbb21 = ADD vbb0d, vbb0a(0x40)
    0xbb24: vbb24 = ADD v2fb_0, vbb0e(0x20)
    0xbb29: vbb29(0x0) = CONST 
    0xcfd7: vcfd7(0x142) = CONST 
    0xcff7: JUMP vcfd7(0x142)

    Begin block 0x1420x2e7
    prev=[0xbb09, 0x14b0x2e7], succ=[0x14b0x2e7, 0x15a0x2e7]
    =================================
    0x1420x2e7_0x0: v1422e7_0 = PHI vbb29(0x0), v2e7155
    0x1450x2e7: v2e7145 = LT v1422e7_0, vbb1a
    0x1460x2e7: v2e7146 = ISZERO v2e7145
    0x1470x2e7: v2e7147(0x15a) = CONST 
    0x14a0x2e7: JUMPI v2e7147(0x15a), v2e7146

    Begin block 0x14b0x2e7
    prev=[0x1420x2e7], succ=[0x1420x2e7]
    =================================
    0x14b0x2e7_0x0: v14b2e7_0 = PHI vbb29(0x0), v2e7155
    0x14d0x2e7: v2e714d = ADD v14b2e7_0, vbb24
    0x14e0x2e7: v2e714e = MLOAD v2e714d
    0x1510x2e7: v2e7151 = ADD v14b2e7_0, vbb21
    0x1520x2e7: MSTORE v2e7151, v2e714e
    0x1530x2e7: v2e7153(0x20) = CONST 
    0x1550x2e7: v2e7155 = ADD v2e7153(0x20), v14b2e7_0
    0x1560x2e7: v2e7156(0x142) = CONST 
    0x1590x2e7: JUMP v2e7156(0x142)

    Begin block 0x15a0x2e7
    prev=[0x1420x2e7], succ=[0x16e0x2e7, 0x1870x2e7]
    =================================
    0x1630x2e7: v2e7163 = ADD vbb1a, vbb21
    0x1650x2e7: v2e7165(0x1f) = CONST 
    0x1670x2e7: v2e7167 = AND v2e7165(0x1f), vbb1a
    0x1690x2e7: v2e7169 = ISZERO v2e7167
    0x16a0x2e7: v2e716a(0x187) = CONST 
    0x16d0x2e7: JUMPI v2e716a(0x187), v2e7169

    Begin block 0x16e0x2e7
    prev=[0x15a0x2e7], succ=[0x1870x2e7]
    =================================
    0x1700x2e7: v2e7170 = SUB v2e7163, v2e7167
    0x1720x2e7: v2e7172 = MLOAD v2e7170
    0x1730x2e7: v2e7173(0x1) = CONST 
    0x1760x2e7: v2e7176(0x20) = CONST 
    0x1780x2e7: v2e7178 = SUB v2e7176(0x20), v2e7167
    0x1790x2e7: v2e7179(0x100) = CONST 
    0x17c0x2e7: v2e717c = EXP v2e7179(0x100), v2e7178
    0x17d0x2e7: v2e717d = SUB v2e717c, v2e7173(0x1)
    0x17e0x2e7: v2e717e = NOT v2e717d
    0x17f0x2e7: v2e717f = AND v2e717e, v2e7172
    0x1810x2e7: MSTORE v2e7170, v2e717f
    0x1820x2e7: v2e7182(0x20) = CONST 
    0x1840x2e7: v2e7184 = ADD v2e7182(0x20), v2e7170
    0x1fee0x2e7: v2e71fee(0x187) = CONST 
    0x200e0x2e7: JUMP v2e71fee(0x187)

    Begin block 0x1870x2e7
    prev=[0x15a0x2e7, 0x16e0x2e7], succ=[]
    =================================
    0x1870x2e7_0x1: v1872e7_1 = PHI v2e7184, v2e7163
    0x18d0x2e7: v2e718d(0x40) = CONST 
    0x18f0x2e7: v2e718f = MLOAD v2e718d(0x40)
    0x1920x2e7: v2e7192 = SUB v1872e7_1, v2e718f
    0x1940x2e7: RETURN v2e718f, v2e7192

}

function TRANSFER_PROXY()() public {
    Begin block 0x2fc
    prev=[], succ=[0x304, 0x308]
    =================================
    0x2fd: v2fd = CALLVALUE 
    0x2ff: v2ff = ISZERO v2fd
    0x300: v300(0x308) = CONST 
    0x303: JUMPI v300(0x308), v2ff

    Begin block 0x304
    prev=[0x2fc], succ=[]
    =================================
    0x304: v304(0x0) = CONST 
    0x307: REVERT v304(0x0), v304(0x0)

    Begin block 0x308
    prev=[0x2fc], succ=[0x741]
    =================================
    0x30a: v30a(0xd017) = CONST 
    0x30d: v30d(0x741) = CONST 
    0x310: JUMP v30d(0x741)

    Begin block 0x741
    prev=[0x308], succ=[0xd017]
    =================================
    0x742: v742(0x3) = CONST 
    0x744: v744 = SLOAD v742(0x3)
    0x745: v745(0x1) = CONST 
    0x747: v747(0xa0) = CONST 
    0x749: v749(0x2) = CONST 
    0x74b: v74b(0x10000000000000000000000000000000000000000) = EXP v749(0x2), v747(0xa0)
    0x74c: v74c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v74b(0x10000000000000000000000000000000000000000), v745(0x1)
    0x74d: v74d = AND v74c(0xffffffffffffffffffffffffffffffffffffffff), v744
    0x74f: JUMP v30a(0xd017)

    Begin block 0xd017
    prev=[0x741], succ=[]
    =================================
    0xd018: vd018(0x40) = CONST 
    0xd01b: vd01b = MLOAD vd018(0x40)
    0xd01c: vd01c(0x1) = CONST 
    0xd01e: vd01e(0xa0) = CONST 
    0xd020: vd020(0x2) = CONST 
    0xd022: vd022(0x10000000000000000000000000000000000000000) = EXP vd020(0x2), vd01e(0xa0)
    0xd023: vd023(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd022(0x10000000000000000000000000000000000000000), vd01c(0x1)
    0xd026: vd026 = AND v74d, vd023(0xffffffffffffffffffffffffffffffffffffffff)
    0xd028: MSTORE vd01b, vd026
    0xd029: vd029 = MLOAD vd018(0x40)
    0xd02d: vd02d = SUB vd01b, vd029
    0xd02e: vd02e(0x20) = CONST 
    0xd030: vd030 = ADD vd02e(0x20), vd02d
    0xd032: RETURN vd029, vd030

}

function withdraw(uint8,bytes32,bytes32,uint256,uint256)() public {
    Begin block 0x311
    prev=[], succ=[0x319, 0x31d]
    =================================
    0x312: v312 = CALLVALUE 
    0x314: v314 = ISZERO v312
    0x315: v315(0x31d) = CONST 
    0x318: JUMPI v315(0x31d), v314

    Begin block 0x319
    prev=[0x311], succ=[]
    =================================
    0x319: v319(0x0) = CONST 
    0x31c: REVERT v319(0x0), v319(0x0)

    Begin block 0x31d
    prev=[0x311], succ=[0x750]
    =================================
    0x31f: v31f(0xd052) = CONST 
    0x322: v322(0xff) = CONST 
    0x324: v324(0x4) = CONST 
    0x326: v326 = CALLDATALOAD v324(0x4)
    0x327: v327 = AND v326, v322(0xff)
    0x328: v328(0x24) = CONST 
    0x32a: v32a = CALLDATALOAD v328(0x24)
    0x32b: v32b(0x44) = CONST 
    0x32d: v32d = CALLDATALOAD v32b(0x44)
    0x32e: v32e(0x64) = CONST 
    0x330: v330 = CALLDATALOAD v32e(0x64)
    0x331: v331(0x84) = CONST 
    0x333: v333 = CALLDATALOAD v331(0x84)
    0x334: v334(0x750) = CONST 
    0x337: JUMP v334(0x750)

    Begin block 0x750
    prev=[0x31d], succ=[0x75c]
    =================================
    0x751: v751(0x0) = CONST 
    0x754: v754(0x75c) = CONST 
    0x757: v757 = CALLER 
    0x758: v758(0x5b7) = CONST 
    0x75b: v75b_0 = CALLPRIVATE v758(0x5b7), v757, v754(0x75c)

    Begin block 0x75c
    prev=[0x750], succ=[0x763, 0x767]
    =================================
    0x75d: v75d = LT v75b_0, v330
    0x75e: v75e = ISZERO v75d
    0x75f: v75f(0x767) = CONST 
    0x762: JUMPI v75f(0x767), v75e

    Begin block 0x763
    prev=[0x75c], succ=[]
    =================================
    0x763: v763(0x0) = CONST 
    0x766: REVERT v763(0x0), v763(0x0)

    Begin block 0x767
    prev=[0x75c], succ=[0x788, 0x7fd]
    =================================
    0x768: v768(0x1) = CONST 
    0x76a: v76a(0xa0) = CONST 
    0x76c: v76c(0x2) = CONST 
    0x76e: v76e(0x10000000000000000000000000000000000000000) = EXP v76c(0x2), v76a(0xa0)
    0x76f: v76f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v76e(0x10000000000000000000000000000000000000000), v768(0x1)
    0x770: v770 = CALLER 
    0x771: v771 = AND v770, v76f(0xffffffffffffffffffffffffffffffffffffffff)
    0x772: v772(0x0) = CONST 
    0x776: MSTORE v772(0x0), v771
    0x777: v777(0x9) = CONST 
    0x779: v779(0x20) = CONST 
    0x77b: MSTORE v779(0x20), v777(0x9)
    0x77c: v77c(0x40) = CONST 
    0x77f: v77f = SHA3 v772(0x0), v77c(0x40)
    0x780: v780 = SLOAD v77f
    0x781: v781 = TIMESTAMP 
    0x782: v782 = GT v781, v780
    0x783: v783 = ISZERO v782
    0x784: v784(0x7fd) = CONST 
    0x787: JUMPI v784(0x7fd), v783

    Begin block 0x788
    prev=[0x767], succ=[0x7b0]
    =================================
    0x788: v788(0x1) = CONST 
    0x78a: v78a(0xa0) = CONST 
    0x78c: v78c(0x2) = CONST 
    0x78e: v78e(0x10000000000000000000000000000000000000000) = EXP v78c(0x2), v78a(0xa0)
    0x78f: v78f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78e(0x10000000000000000000000000000000000000000), v788(0x1)
    0x790: v790 = CALLER 
    0x791: v791 = AND v790, v78f(0xffffffffffffffffffffffffffffffffffffffff)
    0x792: v792(0x0) = CONST 
    0x796: MSTORE v792(0x0), v791
    0x797: v797(0xa) = CONST 
    0x799: v799(0x20) = CONST 
    0x79b: MSTORE v799(0x20), v797(0xa)
    0x79c: v79c(0x40) = CONST 
    0x79f: v79f = SHA3 v792(0x0), v79c(0x40)
    0x7a0: v7a0 = SLOAD v79f
    0x7a1: v7a1(0x7b0) = CONST 
    0x7a6: v7a6(0xffffffff) = CONST 
    0x7ab: v7ab(0xaaa) = CONST 
    0x7ae: v7ae(0xaaa) = AND v7ab(0xaaa), v7a6(0xffffffff)
    0x7af: v7af_0 = CALLPRIVATE v7ae(0xaaa), v330, v7a0, v7a1(0x7b0)

    Begin block 0x7b0
    prev=[0x788], succ=[0x7ee, 0x7f7]
    =================================
    0x7b1: v7b1(0x1) = CONST 
    0x7b3: v7b3(0xa0) = CONST 
    0x7b5: v7b5(0x2) = CONST 
    0x7b7: v7b7(0x10000000000000000000000000000000000000000) = EXP v7b5(0x2), v7b3(0xa0)
    0x7b8: v7b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b7(0x10000000000000000000000000000000000000000), v7b1(0x1)
    0x7b9: v7b9 = CALLER 
    0x7ba: v7ba = AND v7b9, v7b8(0xffffffffffffffffffffffffffffffffffffffff)
    0x7bb: v7bb(0x0) = CONST 
    0x7bf: MSTORE v7bb(0x0), v7ba
    0x7c0: v7c0(0xa) = CONST 
    0x7c2: v7c2(0x20) = CONST 
    0x7c4: MSTORE v7c2(0x20), v7c0(0xa)
    0x7c5: v7c5(0x40) = CONST 
    0x7c9: v7c9 = SHA3 v7bb(0x0), v7c5(0x40)
    0x7cd: SSTORE v7c9, v7af_0
    0x7cf: v7cf = MLOAD v7c5(0x40)
    0x7d3: v7d3 = ISZERO v330
    0x7d4: v7d4(0x8fc) = CONST 
    0x7d7: v7d7 = MUL v7d4(0x8fc), v7d3
    0x7e1: v7e1 = CALL v7d7, v7ba, v330, v7cf, v7bb(0x0), v7cf, v7bb(0x0)
    0x7e7: v7e7 = ISZERO v7e1
    0x7e9: v7e9 = ISZERO v7e7
    0x7ea: v7ea(0x7f7) = CONST 
    0x7ed: JUMPI v7ea(0x7f7), v7e9

    Begin block 0x7ee
    prev=[0x7b0], succ=[]
    =================================
    0x7ee: v7ee = RETURNDATASIZE 
    0x7ef: v7ef(0x0) = CONST 
    0x7f2: RETURNDATACOPY v7ef(0x0), v7ef(0x0), v7ee
    0x7f3: v7f3 = RETURNDATASIZE 
    0x7f4: v7f4(0x0) = CONST 
    0x7f6: REVERT v7f4(0x0), v7f3

    Begin block 0x7f7
    prev=[0x7b0], succ=[0x8cd]
    =================================
    0x7f9: v7f9(0x8cd) = CONST 
    0x7fc: JUMP v7f9(0x8cd)

    Begin block 0x8cd
    prev=[0x7f7, 0x8cb], succ=[0xd052]
    =================================
    0x8cf: v8cf(0x1) = CONST 
    0x8d8: JUMP v31f(0xd052)

    Begin block 0xd052
    prev=[0x8cd], succ=[]
    =================================
    0xd053: vd053(0x40) = CONST 
    0xd056: vd056 = MLOAD vd053(0x40)
    0xd058: vd058 = ISZERO v8cf(0x1)
    0xd059: vd059 = ISZERO vd058
    0xd05b: MSTORE vd056, vd059
    0xd05c: vd05c = MLOAD vd053(0x40)
    0xd060: vd060 = SUB vd056, vd05c
    0xd061: vd061(0x20) = CONST 
    0xd063: vd063 = ADD vd061(0x20), vd060
    0xd065: RETURN vd05c, vd063

    Begin block 0x7fd
    prev=[0x767], succ=[0x805, 0x809]
    =================================
    0x7fe: v7fe = NUMBER 
    0x800: v800 = GT v333, v7fe
    0x801: v801(0x809) = CONST 
    0x804: JUMPI v801(0x809), v800

    Begin block 0x805
    prev=[0x7fd], succ=[]
    =================================
    0x805: v805(0x0) = CONST 
    0x808: REVERT v805(0x0), v805(0x0)

    Begin block 0x809
    prev=[0x7fd], succ=[0x850]
    =================================
    0x80a: v80a(0x40) = CONST 
    0x80d: v80d = MLOAD v80a(0x40)
    0x80e: v80e(0x1000000000000000000000000) = CONST 
    0x81c: v81c(0x1) = CONST 
    0x81e: v81e(0xa0) = CONST 
    0x820: v820(0x2) = CONST 
    0x822: v822(0x10000000000000000000000000000000000000000) = EXP v820(0x2), v81e(0xa0)
    0x823: v823(0xffffffffffffffffffffffffffffffffffffffff) = SUB v822(0x10000000000000000000000000000000000000000), v81c(0x1)
    0x824: v824 = CALLER 
    0x826: v826 = AND v823(0xffffffffffffffffffffffffffffffffffffffff), v824
    0x828: v828 = MUL v80e(0x1000000000000000000000000), v826
    0x82a: MSTORE v80d, v828
    0x82b: v82b = ADDRESS 
    0x82c: v82c = AND v82b, v823(0xffffffffffffffffffffffffffffffffffffffff)
    0x82d: v82d = MUL v82c, v80e(0x1000000000000000000000000)
    0x82e: v82e(0x14) = CONST 
    0x831: v831 = ADD v80d, v82e(0x14)
    0x832: MSTORE v831, v82d
    0x833: v833(0x28) = CONST 
    0x836: v836 = ADD v80d, v833(0x28)
    0x839: MSTORE v836, v333
    0x83b: v83b = MLOAD v80a(0x40)
    0x83f: v83f = SUB v80d, v83b
    0x840: v840(0x48) = CONST 
    0x842: v842 = ADD v840(0x48), v83f
    0x844: v844 = SHA3 v83b, v842
    0x845: v845(0x850) = CONST 
    0x84c: v84c(0x614) = CONST 
    0x84f: v84f_0 = CALLPRIVATE v84c(0x614), v32d, v32a, v327, v844, v845(0x850)

    Begin block 0x850
    prev=[0x809], succ=[0x857, 0x85b]
    =================================
    0x851: v851 = ISZERO v84f_0
    0x852: v852 = ISZERO v851
    0x853: v853(0x85b) = CONST 
    0x856: JUMPI v853(0x85b), v852

    Begin block 0x857
    prev=[0x850], succ=[]
    =================================
    0x857: v857(0x0) = CONST 
    0x85a: REVERT v857(0x0), v857(0x0)

    Begin block 0x85b
    prev=[0x850], succ=[0x884]
    =================================
    0x85c: v85c(0x1) = CONST 
    0x85e: v85e(0xa0) = CONST 
    0x860: v860(0x2) = CONST 
    0x862: v862(0x10000000000000000000000000000000000000000) = EXP v860(0x2), v85e(0xa0)
    0x863: v863(0xffffffffffffffffffffffffffffffffffffffff) = SUB v862(0x10000000000000000000000000000000000000000), v85c(0x1)
    0x864: v864 = CALLER 
    0x865: v865 = AND v864, v863(0xffffffffffffffffffffffffffffffffffffffff)
    0x866: v866(0x0) = CONST 
    0x86a: MSTORE v866(0x0), v865
    0x86b: v86b(0xa) = CONST 
    0x86d: v86d(0x20) = CONST 
    0x86f: MSTORE v86d(0x20), v86b(0xa)
    0x870: v870(0x40) = CONST 
    0x873: v873 = SHA3 v866(0x0), v870(0x40)
    0x874: v874 = SLOAD v873
    0x875: v875(0x884) = CONST 
    0x87a: v87a(0xffffffff) = CONST 
    0x87f: v87f(0xaaa) = CONST 
    0x882: v882(0xaaa) = AND v87f(0xaaa), v87a(0xffffffff)
    0x883: v883_0 = CALLPRIVATE v882(0xaaa), v330, v874, v875(0x884)

    Begin block 0x884
    prev=[0x85b], succ=[0x8c2, 0x8cb]
    =================================
    0x885: v885(0x1) = CONST 
    0x887: v887(0xa0) = CONST 
    0x889: v889(0x2) = CONST 
    0x88b: v88b(0x10000000000000000000000000000000000000000) = EXP v889(0x2), v887(0xa0)
    0x88c: v88c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v88b(0x10000000000000000000000000000000000000000), v885(0x1)
    0x88d: v88d = CALLER 
    0x88e: v88e = AND v88d, v88c(0xffffffffffffffffffffffffffffffffffffffff)
    0x88f: v88f(0x0) = CONST 
    0x893: MSTORE v88f(0x0), v88e
    0x894: v894(0xa) = CONST 
    0x896: v896(0x20) = CONST 
    0x898: MSTORE v896(0x20), v894(0xa)
    0x899: v899(0x40) = CONST 
    0x89d: v89d = SHA3 v88f(0x0), v899(0x40)
    0x8a1: SSTORE v89d, v883_0
    0x8a3: v8a3 = MLOAD v899(0x40)
    0x8a7: v8a7 = ISZERO v330
    0x8a8: v8a8(0x8fc) = CONST 
    0x8ab: v8ab = MUL v8a8(0x8fc), v8a7
    0x8b5: v8b5 = CALL v8ab, v88e, v330, v8a3, v88f(0x0), v8a3, v88f(0x0)
    0x8bb: v8bb = ISZERO v8b5
    0x8bd: v8bd = ISZERO v8bb
    0x8be: v8be(0x8cb) = CONST 
    0x8c1: JUMPI v8be(0x8cb), v8bd

    Begin block 0x8c2
    prev=[0x884], succ=[]
    =================================
    0x8c2: v8c2 = RETURNDATASIZE 
    0x8c3: v8c3(0x0) = CONST 
    0x8c6: RETURNDATACOPY v8c3(0x0), v8c3(0x0), v8c2
    0x8c7: v8c7 = RETURNDATASIZE 
    0x8c8: v8c8(0x0) = CONST 
    0x8ca: REVERT v8c8(0x0), v8c7

    Begin block 0x8cb
    prev=[0x884], succ=[0x8cd]
    =================================
    0x47ee: v47ee(0x8cd) = CONST 
    0x480e: JUMP v47ee(0x8cd)

}

function transfer(address,uint256)() public {
    Begin block 0x338
    prev=[], succ=[0x340, 0x344]
    =================================
    0x339: v339 = CALLVALUE 
    0x33b: v33b = ISZERO v339
    0x33c: v33c(0x344) = CONST 
    0x33f: JUMPI v33c(0x344), v33b

    Begin block 0x340
    prev=[0x338], succ=[]
    =================================
    0x340: v340(0x0) = CONST 
    0x343: REVERT v340(0x0), v340(0x0)

    Begin block 0x344
    prev=[0x338], succ=[0xd085]
    =================================
    0x346: v346(0xd085) = CONST 
    0x349: v349(0x1) = CONST 
    0x34b: v34b(0xa0) = CONST 
    0x34d: v34d(0x2) = CONST 
    0x34f: v34f(0x10000000000000000000000000000000000000000) = EXP v34d(0x2), v34b(0xa0)
    0x350: v350(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34f(0x10000000000000000000000000000000000000000), v349(0x1)
    0x351: v351(0x4) = CONST 
    0x353: v353 = CALLDATALOAD v351(0x4)
    0x354: v354 = AND v353, v350(0xffffffffffffffffffffffffffffffffffffffff)
    0x355: v355(0x24) = CONST 
    0x357: v357 = CALLDATALOAD v355(0x24)
    0x358: v358(0x8d9) = CONST 
    0x35b: v35b_0 = CALLPRIVATE v358(0x8d9), v357, v354, v346(0xd085)

    Begin block 0xd085
    prev=[0x344], succ=[]
    =================================
    0xd086: vd086(0x40) = CONST 
    0xd089: vd089 = MLOAD vd086(0x40)
    0xd08b: vd08b = ISZERO v35b_0
    0xd08c: vd08c = ISZERO vd08b
    0xd08e: MSTORE vd089, vd08c
    0xd08f: vd08f = MLOAD vd086(0x40)
    0xd093: vd093 = SUB vd089, vd08f
    0xd094: vd094(0x20) = CONST 
    0xd096: vd096 = ADD vd094(0x20), vd093
    0xd098: RETURN vd08f, vd096

}

function depositLock(address)() public {
    Begin block 0x35c
    prev=[], succ=[0x364, 0x368]
    =================================
    0x35d: v35d = CALLVALUE 
    0x35f: v35f = ISZERO v35d
    0x360: v360(0x368) = CONST 
    0x363: JUMPI v360(0x368), v35f

    Begin block 0x364
    prev=[0x35c], succ=[]
    =================================
    0x364: v364(0x0) = CONST 
    0x367: REVERT v364(0x0), v364(0x0)

    Begin block 0x368
    prev=[0x35c], succ=[0x8e2]
    =================================
    0x36a: v36a(0xd0b8) = CONST 
    0x36d: v36d(0x1) = CONST 
    0x36f: v36f(0xa0) = CONST 
    0x371: v371(0x2) = CONST 
    0x373: v373(0x10000000000000000000000000000000000000000) = EXP v371(0x2), v36f(0xa0)
    0x374: v374(0xffffffffffffffffffffffffffffffffffffffff) = SUB v373(0x10000000000000000000000000000000000000000), v36d(0x1)
    0x375: v375(0x4) = CONST 
    0x377: v377 = CALLDATALOAD v375(0x4)
    0x378: v378 = AND v377, v374(0xffffffffffffffffffffffffffffffffffffffff)
    0x379: v379(0x8e2) = CONST 
    0x37c: JUMP v379(0x8e2)

    Begin block 0x8e2
    prev=[0x368], succ=[0xd0b8]
    =================================
    0x8e3: v8e3(0x9) = CONST 
    0x8e5: v8e5(0x20) = CONST 
    0x8e7: MSTORE v8e5(0x20), v8e3(0x9)
    0x8e8: v8e8(0x0) = CONST 
    0x8ec: MSTORE v8e8(0x0), v378
    0x8ed: v8ed(0x40) = CONST 
    0x8f0: v8f0 = SHA3 v8e8(0x0), v8ed(0x40)
    0x8f1: v8f1 = SLOAD v8f0
    0x8f3: JUMP v36a(0xd0b8)

    Begin block 0xd0b8
    prev=[0x8e2], succ=[]
    =================================
    0xd0b9: vd0b9(0x40) = CONST 
    0xd0bc: vd0bc = MLOAD vd0b9(0x40)
    0xd0bf: MSTORE vd0bc, v8f1
    0xd0c0: vd0c0 = MLOAD vd0b9(0x40)
    0xd0c4: vd0c4 = SUB vd0bc, vd0c0
    0xd0c5: vd0c5(0x20) = CONST 
    0xd0c7: vd0c7 = ADD vd0c5(0x20), vd0c4
    0xd0c9: RETURN vd0c0, vd0c7

}

function allowance(address,address)() public {
    Begin block 0x37d
    prev=[], succ=[0x385, 0x389]
    =================================
    0x37e: v37e = CALLVALUE 
    0x380: v380 = ISZERO v37e
    0x381: v381(0x389) = CONST 
    0x384: JUMPI v381(0x389), v380

    Begin block 0x385
    prev=[0x37d], succ=[]
    =================================
    0x385: v385(0x0) = CONST 
    0x388: REVERT v385(0x0), v385(0x0)

    Begin block 0x389
    prev=[0x37d], succ=[0xd0e9]
    =================================
    0x38b: v38b(0xd0e9) = CONST 
    0x38e: v38e(0x1) = CONST 
    0x390: v390(0xa0) = CONST 
    0x392: v392(0x2) = CONST 
    0x394: v394(0x10000000000000000000000000000000000000000) = EXP v392(0x2), v390(0xa0)
    0x395: v395(0xffffffffffffffffffffffffffffffffffffffff) = SUB v394(0x10000000000000000000000000000000000000000), v38e(0x1)
    0x396: v396(0x4) = CONST 
    0x398: v398 = CALLDATALOAD v396(0x4)
    0x39a: v39a = AND v395(0xffffffffffffffffffffffffffffffffffffffff), v398
    0x39c: v39c(0x24) = CONST 
    0x39e: v39e = CALLDATALOAD v39c(0x24)
    0x39f: v39f = AND v39e, v395(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a0: v3a0(0x8f4) = CONST 
    0x3a3: v3a3_0 = CALLPRIVATE v3a0(0x8f4), v39f, v39a, v38b(0xd0e9)

    Begin block 0xd0e9
    prev=[0x389], succ=[]
    =================================
    0xd0ea: vd0ea(0x40) = CONST 
    0xd0ed: vd0ed = MLOAD vd0ea(0x40)
    0xd0f0: MSTORE vd0ed, v3a3_0
    0xd0f1: vd0f1 = MLOAD vd0ea(0x40)
    0xd0f5: vd0f5 = SUB vd0ed, vd0f1
    0xd0f6: vd0f6(0x20) = CONST 
    0xd0f8: vd0f8 = ADD vd0f6(0x20), vd0f5
    0xd0fa: RETURN vd0f1, vd0f8

}

function deposit(uint256,uint256)() public {
    Begin block 0x3a4
    prev=[], succ=[0x916]
    =================================
    0x3a5: v3a5(0xd11a) = CONST 
    0x3a8: v3a8(0x4) = CONST 
    0x3aa: v3aa = CALLDATALOAD v3a8(0x4)
    0x3ab: v3ab(0x24) = CONST 
    0x3ad: v3ad = CALLDATALOAD v3ab(0x24)
    0x3ae: v3ae(0x916) = CONST 
    0x3b1: JUMP v3ae(0x916)

    Begin block 0x916
    prev=[0x3a4], succ=[0x922, 0x926]
    =================================
    0x917: v917(0x0) = CONST 
    0x919: v919(0x1) = CONST 
    0x91c: v91c = LT v3ad, v919(0x1)
    0x91d: v91d = ISZERO v91c
    0x91e: v91e(0x926) = CONST 
    0x921: JUMPI v91e(0x926), v91d

    Begin block 0x922
    prev=[0x916], succ=[]
    =================================
    0x922: v922(0x0) = CONST 
    0x925: REVERT v922(0x0), v922(0x0)

    Begin block 0x926
    prev=[0x916], succ=[0x94d, 0x951]
    =================================
    0x927: v927(0x1) = CONST 
    0x929: v929(0xa0) = CONST 
    0x92b: v92b(0x2) = CONST 
    0x92d: v92d(0x10000000000000000000000000000000000000000) = EXP v92b(0x2), v929(0xa0)
    0x92e: v92e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v92d(0x10000000000000000000000000000000000000000), v927(0x1)
    0x92f: v92f = CALLER 
    0x930: v930 = AND v92f, v92e(0xffffffffffffffffffffffffffffffffffffffff)
    0x931: v931(0x0) = CONST 
    0x935: MSTORE v931(0x0), v930
    0x936: v936(0x9) = CONST 
    0x938: v938(0x20) = CONST 
    0x93a: MSTORE v938(0x20), v936(0x9)
    0x93b: v93b(0x40) = CONST 
    0x93e: v93e = SHA3 v931(0x0), v93b(0x40)
    0x93f: v93f = SLOAD v93e
    0x940: v940 = TIMESTAMP 
    0x941: v941(0xe10) = CONST 
    0x945: v945 = MUL v3ad, v941(0xe10)
    0x946: v946 = ADD v945, v940
    0x947: v947 = LT v946, v93f
    0x948: v948 = ISZERO v947
    0x949: v949(0x951) = CONST 
    0x94c: JUMPI v949(0x951), v948

    Begin block 0x94d
    prev=[0x926], succ=[]
    =================================
    0x94d: v94d(0x0) = CONST 
    0x950: REVERT v94d(0x0), v94d(0x0)

    Begin block 0x951
    prev=[0x926], succ=[0x97a]
    =================================
    0x952: v952(0x1) = CONST 
    0x954: v954(0xa0) = CONST 
    0x956: v956(0x2) = CONST 
    0x958: v958(0x10000000000000000000000000000000000000000) = EXP v956(0x2), v954(0xa0)
    0x959: v959(0xffffffffffffffffffffffffffffffffffffffff) = SUB v958(0x10000000000000000000000000000000000000000), v952(0x1)
    0x95a: v95a = CALLER 
    0x95b: v95b = AND v95a, v959(0xffffffffffffffffffffffffffffffffffffffff)
    0x95c: v95c(0x0) = CONST 
    0x960: MSTORE v95c(0x0), v95b
    0x961: v961(0xa) = CONST 
    0x963: v963(0x20) = CONST 
    0x965: MSTORE v963(0x20), v961(0xa)
    0x966: v966(0x40) = CONST 
    0x969: v969 = SHA3 v95c(0x0), v966(0x40)
    0x96a: v96a = SLOAD v969
    0x96b: v96b(0x97a) = CONST 
    0x96f: v96f = CALLVALUE 
    0x970: v970(0xffffffff) = CONST 
    0x975: v975(0xa94) = CONST 
    0x978: v978(0xa94) = AND v975(0xa94), v970(0xffffffff)
    0x979: v979_0 = CALLPRIVATE v978(0xa94), v96f, v96a, v96b(0x97a)

    Begin block 0x97a
    prev=[0x951], succ=[0xd11a]
    =================================
    0x97b: v97b(0x1) = CONST 
    0x97d: v97d(0xa0) = CONST 
    0x97f: v97f(0x2) = CONST 
    0x981: v981(0x10000000000000000000000000000000000000000) = EXP v97f(0x2), v97d(0xa0)
    0x982: v982(0xffffffffffffffffffffffffffffffffffffffff) = SUB v981(0x10000000000000000000000000000000000000000), v97b(0x1)
    0x983: v983 = CALLER 
    0x984: v984 = AND v983, v982(0xffffffffffffffffffffffffffffffffffffffff)
    0x985: v985(0x0) = CONST 
    0x989: MSTORE v985(0x0), v984
    0x98a: v98a(0xa) = CONST 
    0x98c: v98c(0x20) = CONST 
    0x990: MSTORE v98c(0x20), v98a(0xa)
    0x991: v991(0x40) = CONST 
    0x995: v995 = SHA3 v985(0x0), v991(0x40)
    0x999: SSTORE v995, v979_0
    0x99a: v99a(0x9) = CONST 
    0x99d: MSTORE v98c(0x20), v99a(0x9)
    0x99e: v99e = SHA3 v985(0x0), v991(0x40)
    0x99f: v99f = TIMESTAMP 
    0x9a0: v9a0(0xe10) = CONST 
    0x9a4: v9a4 = MUL v3ad, v9a0(0xe10)
    0x9a5: v9a5 = ADD v9a4, v99f
    0x9a7: SSTORE v99e, v9a5
    0x9a9: v9a9(0x1) = CONST 
    0x9af: JUMP v3a5(0xd11a)

    Begin block 0xd11a
    prev=[0x97a], succ=[]
    =================================
    0xd11b: vd11b(0x40) = CONST 
    0xd11e: vd11e = MLOAD vd11b(0x40)
    0xd120: vd120 = ISZERO v9a9(0x1)
    0xd121: vd121 = ISZERO vd120
    0xd123: MSTORE vd11e, vd121
    0xd124: vd124 = MLOAD vd11b(0x40)
    0xd128: vd128 = SUB vd11e, vd124
    0xd129: vd129(0x20) = CONST 
    0xd12b: vd12b = ADD vd129(0x20), vd128
    0xd12d: RETURN vd124, vd12b

}

function addSigner(address)() public {
    Begin block 0x3b2
    prev=[], succ=[0x3ba, 0x3be]
    =================================
    0x3b3: v3b3 = CALLVALUE 
    0x3b5: v3b5 = ISZERO v3b3
    0x3b6: v3b6(0x3be) = CONST 
    0x3b9: JUMPI v3b6(0x3be), v3b5

    Begin block 0x3ba
    prev=[0x3b2], succ=[]
    =================================
    0x3ba: v3ba(0x0) = CONST 
    0x3bd: REVERT v3ba(0x0), v3ba(0x0)

    Begin block 0x3be
    prev=[0x3b2], succ=[0x9b0]
    =================================
    0x3c0: v3c0(0xd14d) = CONST 
    0x3c3: v3c3(0x1) = CONST 
    0x3c5: v3c5(0xa0) = CONST 
    0x3c7: v3c7(0x2) = CONST 
    0x3c9: v3c9(0x10000000000000000000000000000000000000000) = EXP v3c7(0x2), v3c5(0xa0)
    0x3ca: v3ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c9(0x10000000000000000000000000000000000000000), v3c3(0x1)
    0x3cb: v3cb(0x4) = CONST 
    0x3cd: v3cd = CALLDATALOAD v3cb(0x4)
    0x3ce: v3ce = AND v3cd, v3ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x3cf: v3cf(0x9b0) = CONST 
    0x3d2: JUMP v3cf(0x9b0)

    Begin block 0x9b0
    prev=[0x3be], succ=[0x9d3, 0x9d7]
    =================================
    0x9b1: v9b1(0x1) = CONST 
    0x9b3: v9b3(0xa0) = CONST 
    0x9b5: v9b5(0x2) = CONST 
    0x9b7: v9b7(0x10000000000000000000000000000000000000000) = EXP v9b5(0x2), v9b3(0xa0)
    0x9b8: v9b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b7(0x10000000000000000000000000000000000000000), v9b1(0x1)
    0x9b9: v9b9 = CALLER 
    0x9ba: v9ba = AND v9b9, v9b8(0xffffffffffffffffffffffffffffffffffffffff)
    0x9bb: v9bb(0x0) = CONST 
    0x9bf: MSTORE v9bb(0x0), v9ba
    0x9c0: v9c0(0x4) = CONST 
    0x9c2: v9c2(0x20) = CONST 
    0x9c4: MSTORE v9c2(0x20), v9c0(0x4)
    0x9c5: v9c5(0x40) = CONST 
    0x9c8: v9c8 = SHA3 v9bb(0x0), v9c5(0x40)
    0x9c9: v9c9 = SLOAD v9c8
    0x9ca: v9ca(0xff) = CONST 
    0x9cc: v9cc = AND v9ca(0xff), v9c9
    0x9cd: v9cd = ISZERO v9cc
    0x9ce: v9ce = ISZERO v9cd
    0x9cf: v9cf(0x9d7) = CONST 
    0x9d2: JUMPI v9cf(0x9d7), v9ce

    Begin block 0x9d3
    prev=[0x9b0], succ=[]
    =================================
    0x9d3: v9d3(0x0) = CONST 
    0x9d6: REVERT v9d3(0x0), v9d3(0x0)

    Begin block 0x9d7
    prev=[0x9b0], succ=[0xd14d]
    =================================
    0x9d8: v9d8(0x1) = CONST 
    0x9da: v9da(0xa0) = CONST 
    0x9dc: v9dc(0x2) = CONST 
    0x9de: v9de(0x10000000000000000000000000000000000000000) = EXP v9dc(0x2), v9da(0xa0)
    0x9df: v9df(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9de(0x10000000000000000000000000000000000000000), v9d8(0x1)
    0x9e0: v9e0 = AND v9df(0xffffffffffffffffffffffffffffffffffffffff), v3ce
    0x9e1: v9e1(0x0) = CONST 
    0x9e5: MSTORE v9e1(0x0), v9e0
    0x9e6: v9e6(0x4) = CONST 
    0x9e8: v9e8(0x20) = CONST 
    0x9ea: MSTORE v9e8(0x20), v9e6(0x4)
    0x9eb: v9eb(0x40) = CONST 
    0x9ee: v9ee = SHA3 v9e1(0x0), v9eb(0x40)
    0x9f0: v9f0 = SLOAD v9ee
    0x9f1: v9f1(0xff) = CONST 
    0x9f3: v9f3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v9f1(0xff)
    0x9f4: v9f4 = AND v9f3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v9f0
    0x9f5: v9f5(0x1) = CONST 
    0x9f7: v9f7 = OR v9f5(0x1), v9f4
    0x9f9: SSTORE v9ee, v9f7
    0x9fa: JUMP v3c0(0xd14d)

    Begin block 0xd14d
    prev=[0x9d7], succ=[]
    =================================
    0xd14e: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x3d3
    prev=[], succ=[0x3db, 0x3df]
    =================================
    0x3d4: v3d4 = CALLVALUE 
    0x3d6: v3d6 = ISZERO v3d4
    0x3d7: v3d7(0x3df) = CONST 
    0x3da: JUMPI v3d7(0x3df), v3d6

    Begin block 0x3db
    prev=[0x3d3], succ=[]
    =================================
    0x3db: v3db(0x0) = CONST 
    0x3de: REVERT v3db(0x0), v3db(0x0)

    Begin block 0x3df
    prev=[0x3d3], succ=[0x9fb]
    =================================
    0x3e1: v3e1(0xd16e) = CONST 
    0x3e4: v3e4(0x1) = CONST 
    0x3e6: v3e6(0xa0) = CONST 
    0x3e8: v3e8(0x2) = CONST 
    0x3ea: v3ea(0x10000000000000000000000000000000000000000) = EXP v3e8(0x2), v3e6(0xa0)
    0x3eb: v3eb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ea(0x10000000000000000000000000000000000000000), v3e4(0x1)
    0x3ec: v3ec(0x4) = CONST 
    0x3ee: v3ee = CALLDATALOAD v3ec(0x4)
    0x3ef: v3ef = AND v3ee, v3eb(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f0: v3f0(0x9fb) = CONST 
    0x3f3: JUMP v3f0(0x9fb)

    Begin block 0x9fb
    prev=[0x3df], succ=[0xa12, 0xa16]
    =================================
    0x9fc: v9fc(0x2) = CONST 
    0x9fe: v9fe = SLOAD v9fc(0x2)
    0x9ff: v9ff = CALLER 
    0xa00: va00(0x1) = CONST 
    0xa02: va02(0xa0) = CONST 
    0xa04: va04(0x2) = CONST 
    0xa06: va06(0x10000000000000000000000000000000000000000) = EXP va04(0x2), va02(0xa0)
    0xa07: va07(0xffffffffffffffffffffffffffffffffffffffff) = SUB va06(0x10000000000000000000000000000000000000000), va00(0x1)
    0xa0a: va0a = AND va07(0xffffffffffffffffffffffffffffffffffffffff), v9ff
    0xa0c: va0c = AND v9fe, va07(0xffffffffffffffffffffffffffffffffffffffff)
    0xa0d: va0d = EQ va0c, va0a
    0xa0e: va0e(0xa16) = CONST 
    0xa11: JUMPI va0e(0xa16), va0d

    Begin block 0xa12
    prev=[0x9fb], succ=[]
    =================================
    0xa12: va12(0x0) = CONST 
    0xa15: REVERT va12(0x0), va12(0x0)

    Begin block 0xa16
    prev=[0x9fb], succ=[0xa27, 0xa2b]
    =================================
    0xa17: va17(0x1) = CONST 
    0xa19: va19(0xa0) = CONST 
    0xa1b: va1b(0x2) = CONST 
    0xa1d: va1d(0x10000000000000000000000000000000000000000) = EXP va1b(0x2), va19(0xa0)
    0xa1e: va1e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va1d(0x10000000000000000000000000000000000000000), va17(0x1)
    0xa20: va20 = AND v3ef, va1e(0xffffffffffffffffffffffffffffffffffffffff)
    0xa21: va21 = ISZERO va20
    0xa22: va22 = ISZERO va21
    0xa23: va23(0xa2b) = CONST 
    0xa26: JUMPI va23(0xa2b), va22

    Begin block 0xa27
    prev=[0xa16], succ=[]
    =================================
    0xa27: va27(0x0) = CONST 
    0xa2a: REVERT va27(0x0), va27(0x0)

    Begin block 0xa2b
    prev=[0xa16], succ=[0xd16e]
    =================================
    0xa2c: va2c(0x2) = CONST 
    0xa2e: va2e = SLOAD va2c(0x2)
    0xa2f: va2f(0x40) = CONST 
    0xa31: va31 = MLOAD va2f(0x40)
    0xa32: va32(0x1) = CONST 
    0xa34: va34(0xa0) = CONST 
    0xa36: va36(0x2) = CONST 
    0xa38: va38(0x10000000000000000000000000000000000000000) = EXP va36(0x2), va34(0xa0)
    0xa39: va39(0xffffffffffffffffffffffffffffffffffffffff) = SUB va38(0x10000000000000000000000000000000000000000), va32(0x1)
    0xa3c: va3c = AND v3ef, va39(0xffffffffffffffffffffffffffffffffffffffff)
    0xa3e: va3e = AND va2e, va39(0xffffffffffffffffffffffffffffffffffffffff)
    0xa40: va40(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xa62: va62(0x0) = CONST 
    0xa65: LOG3 va31, va62(0x0), va40(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), va3e, va3c
    0xa66: va66(0x2) = CONST 
    0xa69: va69 = SLOAD va66(0x2)
    0xa6a: va6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7f: va7f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va6a(0xffffffffffffffffffffffffffffffffffffffff)
    0xa80: va80 = AND va7f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va69
    0xa81: va81(0x1) = CONST 
    0xa83: va83(0xa0) = CONST 
    0xa85: va85(0x2) = CONST 
    0xa87: va87(0x10000000000000000000000000000000000000000) = EXP va85(0x2), va83(0xa0)
    0xa88: va88(0xffffffffffffffffffffffffffffffffffffffff) = SUB va87(0x10000000000000000000000000000000000000000), va81(0x1)
    0xa8c: va8c = AND va88(0xffffffffffffffffffffffffffffffffffffffff), v3ef
    0xa90: va90 = OR va8c, va80
    0xa92: SSTORE va66(0x2), va90
    0xa93: JUMP v3e1(0xd16e)

    Begin block 0xd16e
    prev=[0xa2b], succ=[]
    =================================
    0xd16f: STOP 

}

function 0x3f4(v3f4arg0) private {
    Begin block 0x3f4
    prev=[], succ=[0x434, 0xd18f]
    =================================
    0x3f5: v3f5(0x5) = CONST 
    0x3f8: v3f8 = SLOAD v3f5(0x5)
    0x3f9: v3f9(0x40) = CONST 
    0x3fc: v3fc = MLOAD v3f9(0x40)
    0x3fd: v3fd(0x20) = CONST 
    0x3ff: v3ff(0x2) = CONST 
    0x401: v401(0x1) = CONST 
    0x404: v404 = AND v3f8, v401(0x1)
    0x405: v405 = ISZERO v404
    0x406: v406(0x100) = CONST 
    0x409: v409 = MUL v406(0x100), v405
    0x40a: v40a(0x0) = CONST 
    0x40c: v40c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v40a(0x0)
    0x40d: v40d = ADD v40c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v409
    0x410: v410 = AND v3f8, v40d
    0x414: v414 = DIV v410, v3ff(0x2)
    0x415: v415(0x1f) = CONST 
    0x418: v418 = ADD v414, v415(0x1f)
    0x41b: v41b = DIV v418, v3fd(0x20)
    0x41d: v41d = MUL v3fd(0x20), v41b
    0x41f: v41f = ADD v3fc, v41d
    0x421: v421 = ADD v3fd(0x20), v41f
    0x424: MSTORE v3f9(0x40), v421
    0x427: MSTORE v3fc, v414
    0x42b: v42b = ADD v3fc, v3fd(0x20)
    0x42f: v42f = ISZERO v414
    0x430: v430(0xd18f) = CONST 
    0x433: JUMPI v430(0xd18f), v42f

    Begin block 0x434
    prev=[0x3f4], succ=[0x43c, 0x44f0x3f4]
    =================================
    0x435: v435(0x1f) = CONST 
    0x437: v437 = LT v435(0x1f), v414
    0x438: v438(0x44f) = CONST 
    0x43b: JUMPI v438(0x44f), v437

    Begin block 0x43c
    prev=[0x434], succ=[0xd1b6]
    =================================
    0x43c: v43c(0x100) = CONST 
    0x441: v441 = SLOAD v3f5(0x5)
    0x442: v442 = DIV v441, v43c(0x100)
    0x443: v443 = MUL v442, v43c(0x100)
    0x445: MSTORE v42b, v443
    0x447: v447(0x20) = CONST 
    0x449: v449 = ADD v447(0x20), v42b
    0x44b: v44b(0xd1b6) = CONST 
    0x44e: JUMP v44b(0xd1b6)

    Begin block 0xd1b6
    prev=[0x43c], succ=[]
    =================================
    0xd1bd: RETURNPRIVATE v3f4arg0, v3fc, v3f4arg0

    Begin block 0x44f0x3f4
    prev=[0x434], succ=[0x45d0x3f4]
    =================================
    0x4510x3f4: v3f4451 = ADD v42b, v414
    0x4540x3f4: v3f4454(0x0) = CONST 
    0x4560x3f4: MSTORE v3f4454(0x0), v3f5(0x5)
    0x4570x3f4: v3f4457(0x20) = CONST 
    0x4590x3f4: v3f4459(0x0) = CONST 
    0x45b0x3f4: v3f445b = SHA3 v3f4459(0x0), v3f4457(0x20)
    0x29ee0x3f4: v3f429ee(0x45d) = CONST 
    0x2a0e0x3f4: JUMP v3f429ee(0x45d)

    Begin block 0x45d0x3f4
    prev=[0x45d0x3f4, 0x44f0x3f4], succ=[0x45d0x3f4, 0x4710x3f4]
    =================================
    0x45d0x3f4_0x0: v45d3f4_0 = PHI v42b, v3f4469
    0x45d0x3f4_0x1: v45d3f4_1 = PHI v3f445b, v3f4465
    0x45f0x3f4: v3f445f = SLOAD v45d3f4_1
    0x4610x3f4: MSTORE v45d3f4_0, v3f445f
    0x4630x3f4: v3f4463(0x1) = CONST 
    0x4650x3f4: v3f4465 = ADD v3f4463(0x1), v45d3f4_1
    0x4670x3f4: v3f4467(0x20) = CONST 
    0x4690x3f4: v3f4469 = ADD v3f4467(0x20), v45d3f4_0
    0x46c0x3f4: v3f446c = GT v3f4451, v3f4469
    0x46d0x3f4: v3f446d(0x45d) = CONST 
    0x4700x3f4: JUMPI v3f446d(0x45d), v3f446c

    Begin block 0x4710x3f4
    prev=[0x45d0x3f4], succ=[0xd2750x3f4]
    =================================
    0x4730x3f4: v3f4473 = SUB v3f4469, v3f4451
    0x4740x3f4: v3f4474(0x1f) = CONST 
    0x4760x3f4: v3f4476 = AND v3f4474(0x1f), v3f4473
    0x4780x3f4: v3f4478 = ADD v3f4451, v3f4476
    0x33ee0x3f4: v3f433ee(0xd275) = CONST 
    0x340e0x3f4: JUMP v3f433ee(0xd275)

    Begin block 0xd2750x3f4
    prev=[0x4710x3f4], succ=[]
    =================================
    0xd27c0x3f4: RETURNPRIVATE v3f4arg0, v3fc, v3f4arg0

    Begin block 0xd18f
    prev=[0x3f4], succ=[]
    =================================
    0xd196: RETURNPRIVATE v3f4arg0, v3fc, v3f4arg0

}

function 0x5b7(v5b7arg0, v5b7arg1) private {
    Begin block 0x5b7
    prev=[], succ=[]
    =================================
    0x5b8: v5b8(0x1) = CONST 
    0x5ba: v5ba(0xa0) = CONST 
    0x5bc: v5bc(0x2) = CONST 
    0x5be: v5be(0x10000000000000000000000000000000000000000) = EXP v5bc(0x2), v5ba(0xa0)
    0x5bf: v5bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5be(0x10000000000000000000000000000000000000000), v5b8(0x1)
    0x5c0: v5c0 = AND v5bf(0xffffffffffffffffffffffffffffffffffffffff), v5b7arg0
    0x5c1: v5c1(0x0) = CONST 
    0x5c5: MSTORE v5c1(0x0), v5c0
    0x5c6: v5c6(0xa) = CONST 
    0x5c8: v5c8(0x20) = CONST 
    0x5ca: MSTORE v5c8(0x20), v5c6(0xa)
    0x5cb: v5cb(0x40) = CONST 
    0x5ce: v5ce = SHA3 v5c1(0x0), v5cb(0x40)
    0x5cf: v5cf = SLOAD v5ce
    0x5d1: RETURNPRIVATE v5b7arg1, v5cf

}

function 0x614(v614arg0, v614arg1, v614arg2, v614arg3, v614arg4) private {
    Begin block 0x614
    prev=[], succ=[0x69e, 0x6a7]
    =================================
    0x615: v615(0x40) = CONST 
    0x618: v618 = MLOAD v615(0x40)
    0x619: v619(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000) = CONST 
    0x63b: MSTORE v618, v619(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000)
    0x63c: v63c(0x1c) = CONST 
    0x63f: v63f = ADD v618, v63c(0x1c)
    0x642: MSTORE v63f, v614arg3
    0x644: v644 = MLOAD v615(0x40)
    0x648: v648 = SUB v618, v644
    0x649: v649(0x3c) = CONST 
    0x64b: v64b = ADD v649(0x3c), v648
    0x64d: v64d = SHA3 v644, v64b
    0x64e: v64e(0x0) = CONST 
    0x652: MSTORE v644, v64e(0x0)
    0x653: v653(0x20) = CONST 
    0x657: v657 = ADD v653(0x20), v644
    0x65a: MSTORE v615(0x40), v657
    0x65e: MSTORE v657, v64d
    0x65f: v65f(0xff) = CONST 
    0x662: v662 = AND v614arg2, v65f(0xff)
    0x665: v665 = ADD v615(0x40), v644
    0x666: MSTORE v665, v662
    0x667: v667(0x60) = CONST 
    0x66a: v66a = ADD v644, v667(0x60)
    0x66d: MSTORE v66a, v614arg1
    0x66e: v66e(0x80) = CONST 
    0x671: v671 = ADD v644, v66e(0x80)
    0x674: MSTORE v671, v614arg0
    0x676: v676 = MLOAD v615(0x40)
    0x677: v677(0x4) = CONST 
    0x67c: v67c(0x1) = CONST 
    0x67f: v67f(0xa0) = CONST 
    0x683: v683 = ADD v644, v67f(0xa0)
    0x685: v685(0x1f) = CONST 
    0x687: v687(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v685(0x1f)
    0x689: v689 = ADD v676, v687(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x68e: v68e = SUB v644, v676
    0x691: v691 = ADD v67f(0xa0), v68e
    0x695: v695 = GAS 
    0x696: v696 = CALL v695, v67c(0x1), v64e(0x0), v676, v691, v689, v653(0x20)
    0x697: v697 = ISZERO v696
    0x699: v699 = ISZERO v697
    0x69a: v69a(0x6a7) = CONST 
    0x69d: JUMPI v69a(0x6a7), v699

    Begin block 0x69e
    prev=[0x614], succ=[]
    =================================
    0x69e: v69e = RETURNDATASIZE 
    0x69f: v69f(0x0) = CONST 
    0x6a2: RETURNDATACOPY v69f(0x0), v69f(0x0), v69e
    0x6a3: v6a3 = RETURNDATASIZE 
    0x6a4: v6a4(0x0) = CONST 
    0x6a6: REVERT v6a4(0x0), v6a3

    Begin block 0x6a7
    prev=[0x614], succ=[]
    =================================
    0x6aa: v6aa(0x40) = CONST 
    0x6ad: v6ad = MLOAD v6aa(0x40)
    0x6ae: v6ae(0x1f) = CONST 
    0x6b0: v6b0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v6ae(0x1f)
    0x6b1: v6b1 = ADD v6b0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), v6ad
    0x6b2: v6b2 = MLOAD v6b1
    0x6b3: v6b3(0x1) = CONST 
    0x6b5: v6b5(0xa0) = CONST 
    0x6b7: v6b7(0x2) = CONST 
    0x6b9: v6b9(0x10000000000000000000000000000000000000000) = EXP v6b7(0x2), v6b5(0xa0)
    0x6ba: v6ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b9(0x10000000000000000000000000000000000000000), v6b3(0x1)
    0x6bb: v6bb = AND v6ba(0xffffffffffffffffffffffffffffffffffffffff), v6b2
    0x6bd: MSTORE v64e(0x0), v6bb
    0x6be: v6be(0x20) = CONST 
    0x6c1: v6c1 = ADD v64e(0x0), v6be(0x20)
    0x6c5: MSTORE v6c1, v677(0x4)
    0x6c7: v6c7 = ADD v64e(0x0), v6aa(0x40)
    0x6c8: v6c8(0x0) = CONST 
    0x6ca: v6ca = SHA3 v6c8(0x0), v6c7
    0x6cb: v6cb = SLOAD v6ca
    0x6cc: v6cc(0xff) = CONST 
    0x6ce: v6ce = AND v6cc(0xff), v6cb
    0x6d6: RETURNPRIVATE v614arg4, v6ce

}

function 0x6e6(v6e6arg0) private {
    Begin block 0x6e6
    prev=[], succ=[0x726, 0xd1dd]
    =================================
    0x6e7: v6e7(0x6) = CONST 
    0x6ea: v6ea = SLOAD v6e7(0x6)
    0x6eb: v6eb(0x40) = CONST 
    0x6ee: v6ee = MLOAD v6eb(0x40)
    0x6ef: v6ef(0x20) = CONST 
    0x6f1: v6f1(0x2) = CONST 
    0x6f3: v6f3(0x1) = CONST 
    0x6f6: v6f6 = AND v6ea, v6f3(0x1)
    0x6f7: v6f7 = ISZERO v6f6
    0x6f8: v6f8(0x100) = CONST 
    0x6fb: v6fb = MUL v6f8(0x100), v6f7
    0x6fc: v6fc(0x0) = CONST 
    0x6fe: v6fe(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v6fc(0x0)
    0x6ff: v6ff = ADD v6fe(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v6fb
    0x702: v702 = AND v6ea, v6ff
    0x706: v706 = DIV v702, v6f1(0x2)
    0x707: v707(0x1f) = CONST 
    0x70a: v70a = ADD v706, v707(0x1f)
    0x70d: v70d = DIV v70a, v6ef(0x20)
    0x70f: v70f = MUL v6ef(0x20), v70d
    0x711: v711 = ADD v6ee, v70f
    0x713: v713 = ADD v6ef(0x20), v711
    0x716: MSTORE v6eb(0x40), v713
    0x719: MSTORE v6ee, v706
    0x71d: v71d = ADD v6ee, v6ef(0x20)
    0x721: v721 = ISZERO v706
    0x722: v722(0xd1dd) = CONST 
    0x725: JUMPI v722(0xd1dd), v721

    Begin block 0x726
    prev=[0x6e6], succ=[0x72e, 0x44f0x6e6]
    =================================
    0x727: v727(0x1f) = CONST 
    0x729: v729 = LT v727(0x1f), v706
    0x72a: v72a(0x44f) = CONST 
    0x72d: JUMPI v72a(0x44f), v729

    Begin block 0x72e
    prev=[0x726], succ=[0xd204]
    =================================
    0x72e: v72e(0x100) = CONST 
    0x733: v733 = SLOAD v6e7(0x6)
    0x734: v734 = DIV v733, v72e(0x100)
    0x735: v735 = MUL v734, v72e(0x100)
    0x737: MSTORE v71d, v735
    0x739: v739(0x20) = CONST 
    0x73b: v73b = ADD v739(0x20), v71d
    0x73d: v73d(0xd204) = CONST 
    0x740: JUMP v73d(0xd204)

    Begin block 0xd204
    prev=[0x72e], succ=[]
    =================================
    0xd20b: RETURNPRIVATE v6e6arg0, v6ee, v6e6arg0

    Begin block 0x44f0x6e6
    prev=[0x726], succ=[0x45d0x6e6]
    =================================
    0x4510x6e6: v6e6451 = ADD v71d, v706
    0x4540x6e6: v6e6454(0x0) = CONST 
    0x4560x6e6: MSTORE v6e6454(0x0), v6e7(0x6)
    0x4570x6e6: v6e6457(0x20) = CONST 
    0x4590x6e6: v6e6459(0x0) = CONST 
    0x45b0x6e6: v6e645b = SHA3 v6e6459(0x0), v6e6457(0x20)
    0x29ee0x6e6: v6e629ee(0x45d) = CONST 
    0x2a0e0x6e6: JUMP v6e629ee(0x45d)

    Begin block 0x45d0x6e6
    prev=[0x45d0x6e6, 0x44f0x6e6], succ=[0x45d0x6e6, 0x4710x6e6]
    =================================
    0x45d0x6e6_0x0: v45d6e6_0 = PHI v71d, v6e6469
    0x45d0x6e6_0x1: v45d6e6_1 = PHI v6e645b, v6e6465
    0x45f0x6e6: v6e645f = SLOAD v45d6e6_1
    0x4610x6e6: MSTORE v45d6e6_0, v6e645f
    0x4630x6e6: v6e6463(0x1) = CONST 
    0x4650x6e6: v6e6465 = ADD v6e6463(0x1), v45d6e6_1
    0x4670x6e6: v6e6467(0x20) = CONST 
    0x4690x6e6: v6e6469 = ADD v6e6467(0x20), v45d6e6_0
    0x46c0x6e6: v6e646c = GT v6e6451, v6e6469
    0x46d0x6e6: v6e646d(0x45d) = CONST 
    0x4700x6e6: JUMPI v6e646d(0x45d), v6e646c

    Begin block 0x4710x6e6
    prev=[0x45d0x6e6], succ=[0xd2750x6e6]
    =================================
    0x4730x6e6: v6e6473 = SUB v6e6469, v6e6451
    0x4740x6e6: v6e6474(0x1f) = CONST 
    0x4760x6e6: v6e6476 = AND v6e6474(0x1f), v6e6473
    0x4780x6e6: v6e6478 = ADD v6e6451, v6e6476
    0x33ee0x6e6: v6e633ee(0xd275) = CONST 
    0x340e0x6e6: JUMP v6e633ee(0xd275)

    Begin block 0xd2750x6e6
    prev=[0x4710x6e6], succ=[]
    =================================
    0xd27c0x6e6: RETURNPRIVATE v6e6arg0, v6ee, v6e6arg0

    Begin block 0xd1dd
    prev=[0x6e6], succ=[]
    =================================
    0xd1e4: RETURNPRIVATE v6e6arg0, v6ee, v6e6arg0

}

function 0x8d9(v8d9arg0, v8d9arg1, v8d9arg2) private {
    Begin block 0x8d9
    prev=[], succ=[0xd29c]
    =================================
    0x8da: v8da(0x0) = CONST 
    0x51ee: v51ee(0xd29c) = CONST 
    0x520e: JUMP v51ee(0xd29c)

    Begin block 0xd29c
    prev=[0x8d9], succ=[]
    =================================
    0xd2a1: RETURNPRIVATE v8d9arg2, v8da(0x0)

}

function 0x8f4(v8f4arg0, v8f4arg1, v8f4arg2) private {
    Begin block 0x8f4
    prev=[], succ=[0x90e, 0xd22b]
    =================================
    0x8f5: v8f5(0x3) = CONST 
    0x8f7: v8f7 = SLOAD v8f5(0x3)
    0x8f8: v8f8(0x0) = CONST 
    0x8fb: v8fb(0x1) = CONST 
    0x8fd: v8fd(0xa0) = CONST 
    0x8ff: v8ff(0x2) = CONST 
    0x901: v901(0x10000000000000000000000000000000000000000) = EXP v8ff(0x2), v8fd(0xa0)
    0x902: v902(0xffffffffffffffffffffffffffffffffffffffff) = SUB v901(0x10000000000000000000000000000000000000000), v8fb(0x1)
    0x905: v905 = AND v902(0xffffffffffffffffffffffffffffffffffffffff), v8f4arg0
    0x907: v907 = AND v8f7, v902(0xffffffffffffffffffffffffffffffffffffffff)
    0x908: v908 = EQ v907, v905
    0x909: v909 = ISZERO v908
    0x90a: v90a(0xd22b) = CONST 
    0x90d: JUMPI v90a(0xd22b), v909

    Begin block 0x90e
    prev=[0x8f4], succ=[0xd250]
    =================================
    0x90f: v90f(0x0) = CONST 
    0x911: v911(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v90f(0x0)
    0x912: v912(0xd250) = CONST 
    0x915: JUMP v912(0xd250)

    Begin block 0xd250
    prev=[0x90e], succ=[]
    =================================
    0xd255: RETURNPRIVATE v8f4arg2, v911(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)

    Begin block 0xd22b
    prev=[0x8f4], succ=[]
    =================================
    0xd230: RETURNPRIVATE v8f4arg2, v8f8(0x0)

}

function 0xa94(va94arg0, va94arg1, va94arg2) private {
    Begin block 0xa94
    prev=[], succ=[0xaa2, 0xaa3]
    =================================
    0xa95: va95(0x0) = CONST 
    0xa99: va99 = ADD va94arg0, va94arg1
    0xa9c: va9c = LT va99, va94arg1
    0xa9d: va9d = ISZERO va9c
    0xa9e: va9e(0xaa3) = CONST 
    0xaa1: JUMPI va9e(0xaa3), va9d

    Begin block 0xaa2
    prev=[0xa94], succ=[]
    =================================
    0xaa2: THROW 

    Begin block 0xaa3
    prev=[0xa94], succ=[]
    =================================
    0xaa9: RETURNPRIVATE va94arg2, va99

}

function 0xaaa(vaaaarg0, vaaaarg1, vaaaarg2) private {
    Begin block 0xaaa
    prev=[], succ=[0xab5, 0xab6]
    =================================
    0xaab: vaab(0x0) = CONST 
    0xaaf: vaaf = GT vaaaarg0, vaaaarg1
    0xab0: vab0 = ISZERO vaaf
    0xab1: vab1(0xab6) = CONST 
    0xab4: JUMPI vab1(0xab6), vab0

    Begin block 0xab5
    prev=[0xaaa], succ=[]
    =================================
    0xab5: THROW 

    Begin block 0xab6
    prev=[0xaaa], succ=[]
    =================================
    0xab9: vab9 = SUB vaaaarg1, vaaaarg0
    0xabb: RETURNPRIVATE vaaaarg2, vab9

}

