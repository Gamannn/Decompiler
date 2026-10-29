// ---- Gigahorse recovered facts ----
// Contract: b05_contract_167
// Public functions (27):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   buyPrice()  [0x8620410b]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   fallback()  [0xa6f2ae3a]
//   freezeAccount(address,bool)  [0xe724529c]
//   frozenAccount(address)  [0xb414d4b6]
//   mintToken(address,uint256)  [0x79c65068]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   sell(uint256)  [0xe4849b32]
//   sellPrice()  [0x4b750334]
//   sendEtherToOwner()  [0xe3ffc9a3]
//   setMinBalance(uint256)  [0xc91d956c]
//   setPrices(uint256,uint256)  [0x5fefda7]
//   setcommissionPer(uint256)  [0x5eb38bef]
//   symbol()  [0x95d89b41]
//   terminate()  [0xc08bf88]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (12 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (9):
//   burn(uint256) guarded by 0x5
//   burnFrom(address,uint256) guarded by 0x6
//   freezeAccount(address,bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   mintToken(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setMinBalance(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setPrices(uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setcommissionPer(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   terminate() guarded by stor0x0_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x6
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2f63e]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1e83e: v1e83e(0x2f63e) = CONST 
    0x1e85e: JUMPI v1e83e(0x2f63e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x3003e]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x5fefda7) = CONST 
    0x3b: v3b = EQ v34, v35(0x5fefda7)
    0x1f23e: v1f23e(0x3003e) = CONST 
    0x1f25e: JUMPI v1f23e(0x3003e), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x30a3e]
    =================================
    0x41: v41(0x6fdde03) = CONST 
    0x46: v46 = EQ v41(0x6fdde03), v34
    0x1fc3e: v1fc3e(0x30a3e) = CONST 
    0x1fc5e: JUMPI v1fc3e(0x30a3e), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x3143e]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x2063e: v2063e(0x3143e) = CONST 
    0x2065e: JUMPI v2063e(0x3143e), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x31e3e]
    =================================
    0x57: v57(0xc08bf88) = CONST 
    0x5c: v5c = EQ v57(0xc08bf88), v34
    0x2103e: v2103e(0x31e3e) = CONST 
    0x2105e: JUMPI v2103e(0x31e3e), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x3283e]
    =================================
    0x62: v62(0x18160ddd) = CONST 
    0x67: v67 = EQ v62(0x18160ddd), v34
    0x21a3e: v21a3e(0x3283e) = CONST 
    0x21a5e: JUMPI v21a3e(0x3283e), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x3323e]
    =================================
    0x6d: v6d(0x23b872dd) = CONST 
    0x72: v72 = EQ v6d(0x23b872dd), v34
    0x2243e: v2243e(0x3323e) = CONST 
    0x2245e: JUMPI v2243e(0x3323e), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x33c3e]
    =================================
    0x78: v78(0x313ce567) = CONST 
    0x7d: v7d = EQ v78(0x313ce567), v34
    0x22e3e: v22e3e(0x33c3e) = CONST 
    0x22e5e: JUMPI v22e3e(0x33c3e), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x3463e]
    =================================
    0x83: v83(0x42966c68) = CONST 
    0x88: v88 = EQ v83(0x42966c68), v34
    0x2383e: v2383e(0x3463e) = CONST 
    0x2385e: JUMPI v2383e(0x3463e), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x3503e]
    =================================
    0x8e: v8e(0x4b750334) = CONST 
    0x93: v93 = EQ v8e(0x4b750334), v34
    0x2423e: v2423e(0x3503e) = CONST 
    0x2425e: JUMPI v2423e(0x3503e), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x35a3e]
    =================================
    0x99: v99(0x5eb38bef) = CONST 
    0x9e: v9e = EQ v99(0x5eb38bef), v34
    0x24c3e: v24c3e(0x35a3e) = CONST 
    0x24c5e: JUMPI v24c3e(0x35a3e), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x3643e]
    =================================
    0xa4: va4(0x70a08231) = CONST 
    0xa9: va9 = EQ va4(0x70a08231), v34
    0x2563e: v2563e(0x3643e) = CONST 
    0x2565e: JUMPI v2563e(0x3643e), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x36e3e]
    =================================
    0xaf: vaf(0x79c65068) = CONST 
    0xb4: vb4 = EQ vaf(0x79c65068), v34
    0x2603e: v2603e(0x36e3e) = CONST 
    0x2605e: JUMPI v2603e(0x36e3e), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x3783e]
    =================================
    0xba: vba(0x79cc6790) = CONST 
    0xbf: vbf = EQ vba(0x79cc6790), v34
    0x26a3e: v26a3e(0x3783e) = CONST 
    0x26a5e: JUMPI v26a3e(0x3783e), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x3823e]
    =================================
    0xc5: vc5(0x8620410b) = CONST 
    0xca: vca = EQ vc5(0x8620410b), v34
    0x2743e: v2743e(0x3823e) = CONST 
    0x2745e: JUMPI v2743e(0x3823e), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x38c3e]
    =================================
    0xd0: vd0(0x8da5cb5b) = CONST 
    0xd5: vd5 = EQ vd0(0x8da5cb5b), v34
    0x27e3e: v27e3e(0x38c3e) = CONST 
    0x27e5e: JUMPI v27e3e(0x38c3e), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x3963e]
    =================================
    0xdb: vdb(0x95d89b41) = CONST 
    0xe0: ve0 = EQ vdb(0x95d89b41), v34
    0x2883e: v2883e(0x3963e) = CONST 
    0x2885e: JUMPI v2883e(0x3963e), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2f63e]
    =================================
    0xe6: ve6(0xa6f2ae3a) = CONST 
    0xeb: veb = EQ ve6(0xa6f2ae3a), v34
    0x2923e: v2923e(0x2f63e) = CONST 
    0x2925e: JUMPI v2923e(0x2f63e), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x3a03e]
    =================================
    0xf1: vf1(0xa9059cbb) = CONST 
    0xf6: vf6 = EQ vf1(0xa9059cbb), v34
    0x29c3e: v29c3e(0x3a03e) = CONST 
    0x29c5e: JUMPI v29c3e(0x3a03e), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x3aa3e]
    =================================
    0xfc: vfc(0xb414d4b6) = CONST 
    0x101: v101 = EQ vfc(0xb414d4b6), v34
    0x2a63e: v2a63e(0x3aa3e) = CONST 
    0x2a65e: JUMPI v2a63e(0x3aa3e), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x3b43e]
    =================================
    0x107: v107(0xc91d956c) = CONST 
    0x10c: v10c = EQ v107(0xc91d956c), v34
    0x2b03e: v2b03e(0x3b43e) = CONST 
    0x2b05e: JUMPI v2b03e(0x3b43e), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x3be3e]
    =================================
    0x112: v112(0xcae9ca51) = CONST 
    0x117: v117 = EQ v112(0xcae9ca51), v34
    0x2ba3e: v2ba3e(0x3be3e) = CONST 
    0x2ba5e: JUMPI v2ba3e(0x3be3e), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x3c83e]
    =================================
    0x11d: v11d(0xdd62ed3e) = CONST 
    0x122: v122 = EQ v11d(0xdd62ed3e), v34
    0x2c43e: v2c43e(0x3c83e) = CONST 
    0x2c45e: JUMPI v2c43e(0x3c83e), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x3d23e]
    =================================
    0x128: v128(0xe3ffc9a3) = CONST 
    0x12d: v12d = EQ v128(0xe3ffc9a3), v34
    0x2ce3e: v2ce3e(0x3d23e) = CONST 
    0x2ce5e: JUMPI v2ce3e(0x3d23e), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x3dc3e]
    =================================
    0x133: v133(0xe4849b32) = CONST 
    0x138: v138 = EQ v133(0xe4849b32), v34
    0x2d83e: v2d83e(0x3dc3e) = CONST 
    0x2d85e: JUMPI v2d83e(0x3dc3e), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x3e63e]
    =================================
    0x13e: v13e(0xe724529c) = CONST 
    0x143: v143 = EQ v13e(0xe724529c), v34
    0x2e23e: v2e23e(0x3e63e) = CONST 
    0x2e25e: JUMPI v2e23e(0x3e63e), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x2f63e, 0x3f03e]
    =================================
    0x149: v149(0xf2fde38b) = CONST 
    0x14e: v14e = EQ v149(0xf2fde38b), v34
    0x2ec3e: v2ec3e(0x3f03e) = CONST 
    0x2ec5e: JUMPI v2ec3e(0x3f03e), v14e

    Begin block 0x2f63e
    prev=[0x0, 0xe5, 0x148], succ=[]
    =================================
    0x2f65e: v2f65e(0x153) = CONST 
    0x2f67e: CALLPRIVATE v2f65e(0x153)

    Begin block 0x3f03e
    prev=[0x148], succ=[]
    =================================
    0x3f05e: v3f05e(0x4e4) = CONST 
    0x3f07e: CALLPRIVATE v3f05e(0x4e4)

    Begin block 0x3e63e
    prev=[0x13d], succ=[]
    =================================
    0x3e65e: v3e65e(0x4c0) = CONST 
    0x3e67e: CALLPRIVATE v3e65e(0x4c0)

    Begin block 0x3dc3e
    prev=[0x132], succ=[]
    =================================
    0x3dc5e: v3dc5e(0x4aa) = CONST 
    0x3dc7e: CALLPRIVATE v3dc5e(0x4aa)

    Begin block 0x3d23e
    prev=[0x127], succ=[]
    =================================
    0x3d25e: v3d25e(0x497) = CONST 
    0x3d27e: CALLPRIVATE v3d25e(0x497)

    Begin block 0x3c83e
    prev=[0x11c], succ=[]
    =================================
    0x3c85e: v3c85e(0x472) = CONST 
    0x3c87e: CALLPRIVATE v3c85e(0x472)

    Begin block 0x3be3e
    prev=[0x111], succ=[]
    =================================
    0x3be5e: v3be5e(0x40d) = CONST 
    0x3be7e: CALLPRIVATE v3be5e(0x40d)

    Begin block 0x3b43e
    prev=[0x106], succ=[]
    =================================
    0x3b45e: v3b45e(0x3f7) = CONST 
    0x3b47e: CALLPRIVATE v3b45e(0x3f7)

    Begin block 0x3aa3e
    prev=[0xfb], succ=[]
    =================================
    0x3aa5e: v3aa5e(0x3d8) = CONST 
    0x3aa7e: CALLPRIVATE v3aa5e(0x3d8)

    Begin block 0x3a03e
    prev=[0xf0], succ=[]
    =================================
    0x3a05e: v3a05e(0x3b6) = CONST 
    0x3a07e: CALLPRIVATE v3a05e(0x3b6)

    Begin block 0x3963e
    prev=[0xda], succ=[]
    =================================
    0x3965e: v3965e(0x3a3) = CONST 
    0x3967e: CALLPRIVATE v3965e(0x3a3)

    Begin block 0x38c3e
    prev=[0xcf], succ=[]
    =================================
    0x38c5e: v38c5e(0x374) = CONST 
    0x38c7e: CALLPRIVATE v38c5e(0x374)

    Begin block 0x3823e
    prev=[0xc4], succ=[]
    =================================
    0x3825e: v3825e(0x361) = CONST 
    0x3827e: CALLPRIVATE v3825e(0x361)

    Begin block 0x3783e
    prev=[0xb9], succ=[]
    =================================
    0x3785e: v3785e(0x33f) = CONST 
    0x3787e: CALLPRIVATE v3785e(0x33f)

    Begin block 0x36e3e
    prev=[0xae], succ=[]
    =================================
    0x36e5e: v36e5e(0x31d) = CONST 
    0x36e7e: CALLPRIVATE v36e5e(0x31d)

    Begin block 0x3643e
    prev=[0xa3], succ=[]
    =================================
    0x3645e: v3645e(0x2fe) = CONST 
    0x3647e: CALLPRIVATE v3645e(0x2fe)

    Begin block 0x35a3e
    prev=[0x98], succ=[]
    =================================
    0x35a5e: v35a5e(0x2e8) = CONST 
    0x35a7e: CALLPRIVATE v35a5e(0x2e8)

    Begin block 0x3503e
    prev=[0x8d], succ=[]
    =================================
    0x3505e: v3505e(0x2d5) = CONST 
    0x3507e: CALLPRIVATE v3505e(0x2d5)

    Begin block 0x3463e
    prev=[0x82], succ=[]
    =================================
    0x3465e: v3465e(0x2bf) = CONST 
    0x3467e: CALLPRIVATE v3465e(0x2bf)

    Begin block 0x33c3e
    prev=[0x77], succ=[]
    =================================
    0x33c5e: v33c5e(0x296) = CONST 
    0x33c7e: CALLPRIVATE v33c5e(0x296)

    Begin block 0x3323e
    prev=[0x6c], succ=[]
    =================================
    0x3325e: v3325e(0x26e) = CONST 
    0x3327e: CALLPRIVATE v3325e(0x26e)

    Begin block 0x3283e
    prev=[0x61], succ=[]
    =================================
    0x3285e: v3285e(0x249) = CONST 
    0x3287e: CALLPRIVATE v3285e(0x249)

    Begin block 0x31e3e
    prev=[0x56], succ=[]
    =================================
    0x31e5e: v31e5e(0x236) = CONST 
    0x31e7e: CALLPRIVATE v31e5e(0x236)

    Begin block 0x3143e
    prev=[0x4b], succ=[]
    =================================
    0x3145e: v3145e(0x200) = CONST 
    0x3147e: CALLPRIVATE v3145e(0x200)

    Begin block 0x30a3e
    prev=[0x40], succ=[]
    =================================
    0x30a5e: v30a5e(0x176) = CONST 
    0x30a7e: CALLPRIVATE v30a5e(0x176)

    Begin block 0x3003e
    prev=[0xd], succ=[]
    =================================
    0x3005e: v3005e(0x15d) = CONST 
    0x3007e: CALLPRIVATE v3005e(0x15d)

}

function buy()() public {
    Begin block 0x153
    prev=[], succ=[0xb50c]
    =================================
    0x154: v154(0xb50c) = CONST 
    0x157: v157(0x503) = CONST 
    0x15a: CALLPRIVATE v157(0x503), v154(0xb50c)

    Begin block 0xb50c
    prev=[0x153], succ=[]
    =================================
    0xb50d: STOP 

}

function setPrices(uint256,uint256)() public {
    Begin block 0x15d
    prev=[], succ=[0x164, 0x168]
    =================================
    0x15e: v15e = CALLVALUE 
    0x15f: v15f = ISZERO v15e
    0x160: v160(0x168) = CONST 
    0x163: JUMPI v160(0x168), v15f

    Begin block 0x164
    prev=[0x15d], succ=[]
    =================================
    0x164: v164(0x0) = CONST 
    0x167: REVERT v164(0x0), v164(0x0)

    Begin block 0x168
    prev=[0x15d], succ=[0x525]
    =================================
    0x169: v169(0xb52d) = CONST 
    0x16c: v16c(0x4) = CONST 
    0x16e: v16e = CALLDATALOAD v16c(0x4)
    0x16f: v16f(0x24) = CONST 
    0x171: v171 = CALLDATALOAD v16f(0x24)
    0x172: v172(0x525) = CONST 
    0x175: JUMP v172(0x525)

    Begin block 0x525
    prev=[0x168], succ=[0x53c, 0x540]
    =================================
    0x526: v526(0x0) = CONST 
    0x528: v528 = SLOAD v526(0x0)
    0x529: v529 = CALLER 
    0x52a: v52a(0x1) = CONST 
    0x52c: v52c(0xa0) = CONST 
    0x52e: v52e(0x2) = CONST 
    0x530: v530(0x10000000000000000000000000000000000000000) = EXP v52e(0x2), v52c(0xa0)
    0x531: v531(0xffffffffffffffffffffffffffffffffffffffff) = SUB v530(0x10000000000000000000000000000000000000000), v52a(0x1)
    0x534: v534 = AND v531(0xffffffffffffffffffffffffffffffffffffffff), v529
    0x536: v536 = AND v528, v531(0xffffffffffffffffffffffffffffffffffffffff)
    0x537: v537 = EQ v536, v534
    0x538: v538(0x540) = CONST 
    0x53b: JUMPI v538(0x540), v537

    Begin block 0x53c
    prev=[0x525], succ=[]
    =================================
    0x53c: v53c(0x0) = CONST 
    0x53f: REVERT v53c(0x0), v53c(0x0)

    Begin block 0x540
    prev=[0x525], succ=[0xb52d]
    =================================
    0x541: v541(0x9) = CONST 
    0x546: SSTORE v541(0x9), v16e
    0x547: v547(0xa) = CONST 
    0x549: SSTORE v547(0xa), v171
    0x54a: JUMP v169(0xb52d)

    Begin block 0xb52d
    prev=[0x540], succ=[]
    =================================
    0xb52e: STOP 

}

function name()() public {
    Begin block 0x176
    prev=[], succ=[0x17d, 0x181]
    =================================
    0x177: v177 = CALLVALUE 
    0x178: v178 = ISZERO v177
    0x179: v179(0x181) = CONST 
    0x17c: JUMPI v179(0x181), v178

    Begin block 0x17d
    prev=[0x176], succ=[]
    =================================
    0x17d: v17d(0x0) = CONST 
    0x180: REVERT v17d(0x0), v17d(0x0)

    Begin block 0x181
    prev=[0x176], succ=[0xb54e]
    =================================
    0x182: v182(0xb54e) = CONST 
    0x185: v185(0x54b) = CONST 
    0x188: v188_0, v188_1 = CALLPRIVATE v185(0x54b), v182(0xb54e)

    Begin block 0xb54e
    prev=[0x181], succ=[0x1ad0x176]
    =================================
    0xb54f: vb54f(0x40) = CONST 
    0xb551: vb551 = MLOAD vb54f(0x40)
    0xb552: vb552(0x20) = CONST 
    0xb556: MSTORE vb551, vb552(0x20)
    0xb55a: vb55a = ADD vb551, vb552(0x20)
    0xb55e: vb55e = MLOAD v188_0
    0xb560: MSTORE vb55a, vb55e
    0xb561: vb561(0x20) = CONST 
    0xb563: vb563 = ADD vb561(0x20), vb55a
    0xb567: vb567 = MLOAD v188_0
    0xb569: vb569(0x20) = CONST 
    0xb56b: vb56b = ADD vb569(0x20), v188_0
    0xb570: vb570(0x0) = CONST 
    0xd21b: vd21b(0x1ad) = CONST 
    0xd23b: JUMP vd21b(0x1ad)

    Begin block 0x1ad0x176
    prev=[0xb54e, 0x1b60x176], succ=[0x1b60x176, 0x1c50x176]
    =================================
    0x1ad0x176_0x0: v1ad176_0 = PHI vb570(0x0), v1761c0
    0x1b00x176: v1761b0 = LT v1ad176_0, vb567
    0x1b10x176: v1761b1 = ISZERO v1761b0
    0x1b20x176: v1761b2(0x1c5) = CONST 
    0x1b50x176: JUMPI v1761b2(0x1c5), v1761b1

    Begin block 0x1b60x176
    prev=[0x1ad0x176], succ=[0x1ad0x176]
    =================================
    0x1b60x176_0x0: v1b6176_0 = PHI vb570(0x0), v1761c0
    0x1b80x176: v1761b8 = ADD vb56b, v1b6176_0
    0x1b90x176: v1761b9 = MLOAD v1761b8
    0x1bc0x176: v1761bc = ADD v1b6176_0, vb563
    0x1bd0x176: MSTORE v1761bc, v1761b9
    0x1be0x176: v1761be(0x20) = CONST 
    0x1c00x176: v1761c0 = ADD v1761be(0x20), v1b6176_0
    0x1c10x176: v1761c1(0x1ad) = CONST 
    0x1c40x176: JUMP v1761c1(0x1ad)

    Begin block 0x1c50x176
    prev=[0x1ad0x176], succ=[0x1f20x176, 0x1d90x176]
    =================================
    0x1ce0x176: v1761ce = ADD vb567, vb563
    0x1d00x176: v1761d0(0x1f) = CONST 
    0x1d20x176: v1761d2 = AND v1761d0(0x1f), vb567
    0x1d40x176: v1761d4 = ISZERO v1761d2
    0x1d50x176: v1761d5(0x1f2) = CONST 
    0x1d80x176: JUMPI v1761d5(0x1f2), v1761d4

    Begin block 0x1f20x176
    prev=[0x1c50x176, 0x1d90x176], succ=[]
    =================================
    0x1f20x176_0x1: v1f2176_1 = PHI v1761ef, v1761ce
    0x1f80x176: v1761f8(0x40) = CONST 
    0x1fa0x176: v1761fa = MLOAD v1761f8(0x40)
    0x1fd0x176: v1761fd = SUB v1f2176_1, v1761fa
    0x1ff0x176: RETURN v1761fa, v1761fd

    Begin block 0x1d90x176
    prev=[0x1c50x176], succ=[0x1f20x176]
    =================================
    0x1db0x176: v1761db = SUB v1761ce, v1761d2
    0x1dd0x176: v1761dd = MLOAD v1761db
    0x1de0x176: v1761de(0x1) = CONST 
    0x1e10x176: v1761e1(0x20) = CONST 
    0x1e30x176: v1761e3 = SUB v1761e1(0x20), v1761d2
    0x1e40x176: v1761e4(0x100) = CONST 
    0x1e70x176: v1761e7 = EXP v1761e4(0x100), v1761e3
    0x1e80x176: v1761e8 = SUB v1761e7, v1761de(0x1)
    0x1e90x176: v1761e9 = NOT v1761e8
    0x1ea0x176: v1761ea = AND v1761e9, v1761dd
    0x1ec0x176: MSTORE v1761db, v1761ea
    0x1ed0x176: v1761ed(0x20) = CONST 
    0x1ef0x176: v1761ef = ADD v1761ed(0x20), v1761db
    0x28560x176: v1762856(0x1f2) = CONST 
    0x28760x176: JUMP v1762856(0x1f2)

}

function approve(address,uint256)() public {
    Begin block 0x200
    prev=[], succ=[0x207, 0x20b]
    =================================
    0x201: v201 = CALLVALUE 
    0x202: v202 = ISZERO v201
    0x203: v203(0x20b) = CONST 
    0x206: JUMPI v203(0x20b), v202

    Begin block 0x207
    prev=[0x200], succ=[]
    =================================
    0x207: v207(0x0) = CONST 
    0x20a: REVERT v207(0x0), v207(0x0)

    Begin block 0x20b
    prev=[0x200], succ=[0xd25b]
    =================================
    0x20c: v20c(0xd25b) = CONST 
    0x20f: v20f(0x1) = CONST 
    0x211: v211(0xa0) = CONST 
    0x213: v213(0x2) = CONST 
    0x215: v215(0x10000000000000000000000000000000000000000) = EXP v213(0x2), v211(0xa0)
    0x216: v216(0xffffffffffffffffffffffffffffffffffffffff) = SUB v215(0x10000000000000000000000000000000000000000), v20f(0x1)
    0x217: v217(0x4) = CONST 
    0x219: v219 = CALLDATALOAD v217(0x4)
    0x21a: v21a = AND v219, v216(0xffffffffffffffffffffffffffffffffffffffff)
    0x21b: v21b(0x24) = CONST 
    0x21d: v21d = CALLDATALOAD v21b(0x24)
    0x21e: v21e(0x5e9) = CONST 
    0x221: v221_0 = CALLPRIVATE v21e(0x5e9), v21d, v21a, v20c(0xd25b)

    Begin block 0xd25b
    prev=[0x20b], succ=[]
    =================================
    0xd25c: vd25c(0x40) = CONST 
    0xd25e: vd25e = MLOAD vd25c(0x40)
    0xd260: vd260 = ISZERO v221_0
    0xd261: vd261 = ISZERO vd260
    0xd263: MSTORE vd25e, vd261
    0xd264: vd264(0x20) = CONST 
    0xd266: vd266 = ADD vd264(0x20), vd25e
    0xd267: vd267(0x40) = CONST 
    0xd269: vd269 = MLOAD vd267(0x40)
    0xd26c: vd26c = SUB vd266, vd269
    0xd26e: RETURN vd269, vd26c

}

function terminate()() public {
    Begin block 0x236
    prev=[], succ=[0x23d, 0x241]
    =================================
    0x237: v237 = CALLVALUE 
    0x238: v238 = ISZERO v237
    0x239: v239(0x241) = CONST 
    0x23c: JUMPI v239(0x241), v238

    Begin block 0x23d
    prev=[0x236], succ=[]
    =================================
    0x23d: v23d(0x0) = CONST 
    0x240: REVERT v23d(0x0), v23d(0x0)

    Begin block 0x241
    prev=[0x236], succ=[0x619]
    =================================
    0x242: v242(0xd28e) = CONST 
    0x245: v245(0x619) = CONST 
    0x248: JUMP v245(0x619)

    Begin block 0x619
    prev=[0x241], succ=[0x630, 0x634]
    =================================
    0x61a: v61a(0x0) = CONST 
    0x61c: v61c = SLOAD v61a(0x0)
    0x61d: v61d = CALLER 
    0x61e: v61e(0x1) = CONST 
    0x620: v620(0xa0) = CONST 
    0x622: v622(0x2) = CONST 
    0x624: v624(0x10000000000000000000000000000000000000000) = EXP v622(0x2), v620(0xa0)
    0x625: v625(0xffffffffffffffffffffffffffffffffffffffff) = SUB v624(0x10000000000000000000000000000000000000000), v61e(0x1)
    0x628: v628 = AND v625(0xffffffffffffffffffffffffffffffffffffffff), v61d
    0x62a: v62a = AND v61c, v625(0xffffffffffffffffffffffffffffffffffffffff)
    0x62b: v62b = EQ v62a, v628
    0x62c: v62c(0x634) = CONST 
    0x62f: JUMPI v62c(0x634), v62b

    Begin block 0x630
    prev=[0x619], succ=[]
    =================================
    0x630: v630(0x0) = CONST 
    0x633: REVERT v630(0x0), v630(0x0)

    Begin block 0x634
    prev=[0x619], succ=[]
    =================================
    0x635: v635(0x0) = CONST 
    0x637: v637 = SLOAD v635(0x0)
    0x638: v638(0x1) = CONST 
    0x63a: v63a(0xa0) = CONST 
    0x63c: v63c(0x2) = CONST 
    0x63e: v63e(0x10000000000000000000000000000000000000000) = EXP v63c(0x2), v63a(0xa0)
    0x63f: v63f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63e(0x10000000000000000000000000000000000000000), v638(0x1)
    0x640: v640 = AND v63f(0xffffffffffffffffffffffffffffffffffffffff), v637
    0x641: SELFDESTRUCT v640

}

function totalSupply()() public {
    Begin block 0x249
    prev=[], succ=[0x250, 0x254]
    =================================
    0x24a: v24a = CALLVALUE 
    0x24b: v24b = ISZERO v24a
    0x24c: v24c(0x254) = CONST 
    0x24f: JUMPI v24c(0x254), v24b

    Begin block 0x250
    prev=[0x249], succ=[]
    =================================
    0x250: v250(0x0) = CONST 
    0x253: REVERT v250(0x0), v250(0x0)

    Begin block 0x254
    prev=[0x249], succ=[0x642]
    =================================
    0x255: v255(0xd2af) = CONST 
    0x258: v258(0x642) = CONST 
    0x25b: JUMP v258(0x642)

    Begin block 0x642
    prev=[0x254], succ=[0xd2af]
    =================================
    0x643: v643(0x4) = CONST 
    0x645: v645 = SLOAD v643(0x4)
    0x647: JUMP v255(0xd2af)

    Begin block 0xd2af
    prev=[0x642], succ=[]
    =================================
    0xd2b0: vd2b0(0x40) = CONST 
    0xd2b2: vd2b2 = MLOAD vd2b0(0x40)
    0xd2b5: MSTORE vd2b2, v645
    0xd2b6: vd2b6(0x20) = CONST 
    0xd2b8: vd2b8 = ADD vd2b6(0x20), vd2b2
    0xd2b9: vd2b9(0x40) = CONST 
    0xd2bb: vd2bb = MLOAD vd2b9(0x40)
    0xd2be: vd2be = SUB vd2b8, vd2bb
    0xd2c0: RETURN vd2bb, vd2be

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x26e
    prev=[], succ=[0x275, 0x279]
    =================================
    0x26f: v26f = CALLVALUE 
    0x270: v270 = ISZERO v26f
    0x271: v271(0x279) = CONST 
    0x274: JUMPI v271(0x279), v270

    Begin block 0x275
    prev=[0x26e], succ=[]
    =================================
    0x275: v275(0x0) = CONST 
    0x278: REVERT v275(0x0), v275(0x0)

    Begin block 0x279
    prev=[0x26e], succ=[0x648]
    =================================
    0x27a: v27a(0xd2e0) = CONST 
    0x27d: v27d(0x1) = CONST 
    0x27f: v27f(0xa0) = CONST 
    0x281: v281(0x2) = CONST 
    0x283: v283(0x10000000000000000000000000000000000000000) = EXP v281(0x2), v27f(0xa0)
    0x284: v284(0xffffffffffffffffffffffffffffffffffffffff) = SUB v283(0x10000000000000000000000000000000000000000), v27d(0x1)
    0x285: v285(0x4) = CONST 
    0x287: v287 = CALLDATALOAD v285(0x4)
    0x289: v289 = AND v284(0xffffffffffffffffffffffffffffffffffffffff), v287
    0x28b: v28b(0x24) = CONST 
    0x28d: v28d = CALLDATALOAD v28b(0x24)
    0x28e: v28e = AND v28d, v284(0xffffffffffffffffffffffffffffffffffffffff)
    0x28f: v28f(0x44) = CONST 
    0x291: v291 = CALLDATALOAD v28f(0x44)
    0x292: v292(0x648) = CONST 
    0x295: JUMP v292(0x648)

    Begin block 0x648
    prev=[0x279], succ=[0x679, 0x67d]
    =================================
    0x649: v649(0x1) = CONST 
    0x64b: v64b(0xa0) = CONST 
    0x64d: v64d(0x2) = CONST 
    0x64f: v64f(0x10000000000000000000000000000000000000000) = EXP v64d(0x2), v64b(0xa0)
    0x650: v650(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64f(0x10000000000000000000000000000000000000000), v649(0x1)
    0x653: v653 = AND v289, v650(0xffffffffffffffffffffffffffffffffffffffff)
    0x654: v654(0x0) = CONST 
    0x658: MSTORE v654(0x0), v653
    0x659: v659(0x6) = CONST 
    0x65b: v65b(0x20) = CONST 
    0x65f: MSTORE v65b(0x20), v659(0x6)
    0x660: v660(0x40) = CONST 
    0x664: v664 = SHA3 v654(0x0), v660(0x40)
    0x665: v665 = CALLER 
    0x668: v668 = AND v650(0xffffffffffffffffffffffffffffffffffffffff), v665
    0x66a: MSTORE v654(0x0), v668
    0x66d: MSTORE v65b(0x20), v664
    0x670: v670 = SHA3 v654(0x0), v660(0x40)
    0x671: v671 = SLOAD v670
    0x673: v673 = GT v291, v671
    0x674: v674 = ISZERO v673
    0x675: v675(0x67d) = CONST 
    0x678: JUMPI v675(0x67d), v674

    Begin block 0x679
    prev=[0x648], succ=[]
    =================================
    0x679: v679(0x0) = CONST 
    0x67c: REVERT v679(0x0), v679(0x0)

    Begin block 0x67d
    prev=[0x648], succ=[0x6b5]
    =================================
    0x67e: v67e(0x1) = CONST 
    0x680: v680(0xa0) = CONST 
    0x682: v682(0x2) = CONST 
    0x684: v684(0x10000000000000000000000000000000000000000) = EXP v682(0x2), v680(0xa0)
    0x685: v685(0xffffffffffffffffffffffffffffffffffffffff) = SUB v684(0x10000000000000000000000000000000000000000), v67e(0x1)
    0x688: v688 = AND v289, v685(0xffffffffffffffffffffffffffffffffffffffff)
    0x689: v689(0x0) = CONST 
    0x68d: MSTORE v689(0x0), v688
    0x68e: v68e(0x6) = CONST 
    0x690: v690(0x20) = CONST 
    0x694: MSTORE v690(0x20), v68e(0x6)
    0x695: v695(0x40) = CONST 
    0x699: v699 = SHA3 v689(0x0), v695(0x40)
    0x69a: v69a = CALLER 
    0x69d: v69d = AND v685(0xffffffffffffffffffffffffffffffffffffffff), v69a
    0x69f: MSTORE v689(0x0), v69d
    0x6a2: MSTORE v690(0x20), v699
    0x6a3: v6a3 = SHA3 v689(0x0), v695(0x40)
    0x6a5: v6a5 = SLOAD v6a3
    0x6a8: v6a8 = SUB v6a5, v291
    0x6aa: SSTORE v6a3, v6a8
    0x6ab: v6ab(0x6b5) = CONST 
    0x6b1: v6b1(0xcda) = CONST 
    0x6b4: CALLPRIVATE v6b1(0xcda), v291, v28e, v289, v6ab(0x6b5)

    Begin block 0x6b5
    prev=[0x67d], succ=[0xd2e0]
    =================================
    0x6b7: v6b7(0x1) = CONST 
    0x6be: JUMP v27a(0xd2e0)

    Begin block 0xd2e0
    prev=[0x6b5], succ=[]
    =================================
    0xd2e1: vd2e1(0x40) = CONST 
    0xd2e3: vd2e3 = MLOAD vd2e1(0x40)
    0xd2e5: vd2e5 = ISZERO v6b7(0x1)
    0xd2e6: vd2e6 = ISZERO vd2e5
    0xd2e8: MSTORE vd2e3, vd2e6
    0xd2e9: vd2e9(0x20) = CONST 
    0xd2eb: vd2eb = ADD vd2e9(0x20), vd2e3
    0xd2ec: vd2ec(0x40) = CONST 
    0xd2ee: vd2ee = MLOAD vd2ec(0x40)
    0xd2f1: vd2f1 = SUB vd2eb, vd2ee
    0xd2f3: RETURN vd2ee, vd2f1

}

function decimals()() public {
    Begin block 0x296
    prev=[], succ=[0x29d, 0x2a1]
    =================================
    0x297: v297 = CALLVALUE 
    0x298: v298 = ISZERO v297
    0x299: v299(0x2a1) = CONST 
    0x29c: JUMPI v299(0x2a1), v298

    Begin block 0x29d
    prev=[0x296], succ=[]
    =================================
    0x29d: v29d(0x0) = CONST 
    0x2a0: REVERT v29d(0x0), v29d(0x0)

    Begin block 0x2a1
    prev=[0x296], succ=[0x6bf]
    =================================
    0x2a2: v2a2(0x2a9) = CONST 
    0x2a5: v2a5(0x6bf) = CONST 
    0x2a8: JUMP v2a5(0x6bf)

    Begin block 0x6bf
    prev=[0x2a1], succ=[0x2a9]
    =================================
    0x6c0: v6c0(0x3) = CONST 
    0x6c2: v6c2 = SLOAD v6c0(0x3)
    0x6c3: v6c3(0xff) = CONST 
    0x6c5: v6c5 = AND v6c3(0xff), v6c2
    0x6c7: JUMP v2a2(0x2a9)

    Begin block 0x2a9
    prev=[0x6bf], succ=[]
    =================================
    0x2aa: v2aa(0x40) = CONST 
    0x2ac: v2ac = MLOAD v2aa(0x40)
    0x2ad: v2ad(0xff) = CONST 
    0x2b1: v2b1 = AND v6c5, v2ad(0xff)
    0x2b3: MSTORE v2ac, v2b1
    0x2b4: v2b4(0x20) = CONST 
    0x2b6: v2b6 = ADD v2b4(0x20), v2ac
    0x2b7: v2b7(0x40) = CONST 
    0x2b9: v2b9 = MLOAD v2b7(0x40)
    0x2bc: v2bc = SUB v2b6, v2b9
    0x2be: RETURN v2b9, v2bc

}

function burn(uint256)() public {
    Begin block 0x2bf
    prev=[], succ=[0x2c6, 0x2ca]
    =================================
    0x2c0: v2c0 = CALLVALUE 
    0x2c1: v2c1 = ISZERO v2c0
    0x2c2: v2c2(0x2ca) = CONST 
    0x2c5: JUMPI v2c2(0x2ca), v2c1

    Begin block 0x2c6
    prev=[0x2bf], succ=[]
    =================================
    0x2c6: v2c6(0x0) = CONST 
    0x2c9: REVERT v2c6(0x0), v2c6(0x0)

    Begin block 0x2ca
    prev=[0x2bf], succ=[0x6c8]
    =================================
    0x2cb: v2cb(0xd313) = CONST 
    0x2ce: v2ce(0x4) = CONST 
    0x2d0: v2d0 = CALLDATALOAD v2ce(0x4)
    0x2d1: v2d1(0x6c8) = CONST 
    0x2d4: JUMP v2d1(0x6c8)

    Begin block 0x6c8
    prev=[0x2ca], succ=[0x6ea, 0x6ee]
    =================================
    0x6c9: v6c9(0x1) = CONST 
    0x6cb: v6cb(0xa0) = CONST 
    0x6cd: v6cd(0x2) = CONST 
    0x6cf: v6cf(0x10000000000000000000000000000000000000000) = EXP v6cd(0x2), v6cb(0xa0)
    0x6d0: v6d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6cf(0x10000000000000000000000000000000000000000), v6c9(0x1)
    0x6d1: v6d1 = CALLER 
    0x6d2: v6d2 = AND v6d1, v6d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x6d3: v6d3(0x0) = CONST 
    0x6d7: MSTORE v6d3(0x0), v6d2
    0x6d8: v6d8(0x5) = CONST 
    0x6da: v6da(0x20) = CONST 
    0x6dc: MSTORE v6da(0x20), v6d8(0x5)
    0x6dd: v6dd(0x40) = CONST 
    0x6e0: v6e0 = SHA3 v6d3(0x0), v6dd(0x40)
    0x6e1: v6e1 = SLOAD v6e0
    0x6e4: v6e4 = LT v6e1, v2d0
    0x6e5: v6e5 = ISZERO v6e4
    0x6e6: v6e6(0x6ee) = CONST 
    0x6e9: JUMPI v6e6(0x6ee), v6e5

    Begin block 0x6ea
    prev=[0x6c8], succ=[]
    =================================
    0x6ea: v6ea(0x0) = CONST 
    0x6ed: REVERT v6ea(0x0), v6ea(0x0)

    Begin block 0x6ee
    prev=[0x6c8], succ=[0xd313]
    =================================
    0x6ef: v6ef(0x1) = CONST 
    0x6f1: v6f1(0xa0) = CONST 
    0x6f3: v6f3(0x2) = CONST 
    0x6f5: v6f5(0x10000000000000000000000000000000000000000) = EXP v6f3(0x2), v6f1(0xa0)
    0x6f6: v6f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6f5(0x10000000000000000000000000000000000000000), v6ef(0x1)
    0x6f7: v6f7 = CALLER 
    0x6f8: v6f8 = AND v6f7, v6f6(0xffffffffffffffffffffffffffffffffffffffff)
    0x6f9: v6f9(0x0) = CONST 
    0x6fd: MSTORE v6f9(0x0), v6f8
    0x6fe: v6fe(0x5) = CONST 
    0x700: v700(0x20) = CONST 
    0x702: MSTORE v700(0x20), v6fe(0x5)
    0x703: v703(0x40) = CONST 
    0x708: v708 = SHA3 v6f9(0x0), v703(0x40)
    0x70a: v70a = SLOAD v708
    0x70d: v70d = SUB v70a, v2d0
    0x70f: SSTORE v708, v70d
    0x710: v710(0x4) = CONST 
    0x713: v713 = SLOAD v710(0x4)
    0x716: v716 = SUB v713, v2d0
    0x718: SSTORE v710(0x4), v716
    0x719: v719(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x73d: v73d = MLOAD v703(0x40)
    0x740: MSTORE v73d, v2d0
    0x741: v741(0x20) = CONST 
    0x743: v743 = ADD v741(0x20), v73d
    0x744: v744(0x40) = CONST 
    0x746: v746 = MLOAD v744(0x40)
    0x749: v749 = SUB v743, v746
    0x74b: LOG2 v746, v749, v719(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v6f8
    0x74d: v74d(0x1) = CONST 
    0x752: JUMP v2cb(0xd313)

    Begin block 0xd313
    prev=[0x6ee], succ=[]
    =================================
    0xd314: vd314(0x40) = CONST 
    0xd316: vd316 = MLOAD vd314(0x40)
    0xd318: vd318 = ISZERO v74d(0x1)
    0xd319: vd319 = ISZERO vd318
    0xd31b: MSTORE vd316, vd319
    0xd31c: vd31c(0x20) = CONST 
    0xd31e: vd31e = ADD vd31c(0x20), vd316
    0xd31f: vd31f(0x40) = CONST 
    0xd321: vd321 = MLOAD vd31f(0x40)
    0xd324: vd324 = SUB vd31e, vd321
    0xd326: RETURN vd321, vd324

}

function sellPrice()() public {
    Begin block 0x2d5
    prev=[], succ=[0x2dc, 0x2e0]
    =================================
    0x2d6: v2d6 = CALLVALUE 
    0x2d7: v2d7 = ISZERO v2d6
    0x2d8: v2d8(0x2e0) = CONST 
    0x2db: JUMPI v2d8(0x2e0), v2d7

    Begin block 0x2dc
    prev=[0x2d5], succ=[]
    =================================
    0x2dc: v2dc(0x0) = CONST 
    0x2df: REVERT v2dc(0x0), v2dc(0x0)

    Begin block 0x2e0
    prev=[0x2d5], succ=[0x753]
    =================================
    0x2e1: v2e1(0xd346) = CONST 
    0x2e4: v2e4(0x753) = CONST 
    0x2e7: JUMP v2e4(0x753)

    Begin block 0x753
    prev=[0x2e0], succ=[0xd346]
    =================================
    0x754: v754(0x9) = CONST 
    0x756: v756 = SLOAD v754(0x9)
    0x758: JUMP v2e1(0xd346)

    Begin block 0xd346
    prev=[0x753], succ=[]
    =================================
    0xd347: vd347(0x40) = CONST 
    0xd349: vd349 = MLOAD vd347(0x40)
    0xd34c: MSTORE vd349, v756
    0xd34d: vd34d(0x20) = CONST 
    0xd34f: vd34f = ADD vd34d(0x20), vd349
    0xd350: vd350(0x40) = CONST 
    0xd352: vd352 = MLOAD vd350(0x40)
    0xd355: vd355 = SUB vd34f, vd352
    0xd357: RETURN vd352, vd355

}

function setcommissionPer(uint256)() public {
    Begin block 0x2e8
    prev=[], succ=[0x2ef, 0x2f3]
    =================================
    0x2e9: v2e9 = CALLVALUE 
    0x2ea: v2ea = ISZERO v2e9
    0x2eb: v2eb(0x2f3) = CONST 
    0x2ee: JUMPI v2eb(0x2f3), v2ea

    Begin block 0x2ef
    prev=[0x2e8], succ=[]
    =================================
    0x2ef: v2ef(0x0) = CONST 
    0x2f2: REVERT v2ef(0x0), v2ef(0x0)

    Begin block 0x2f3
    prev=[0x2e8], succ=[0x759]
    =================================
    0x2f4: v2f4(0xd377) = CONST 
    0x2f7: v2f7(0x4) = CONST 
    0x2f9: v2f9 = CALLDATALOAD v2f7(0x4)
    0x2fa: v2fa(0x759) = CONST 
    0x2fd: JUMP v2fa(0x759)

    Begin block 0x759
    prev=[0x2f3], succ=[0x770, 0x774]
    =================================
    0x75a: v75a(0x0) = CONST 
    0x75c: v75c = SLOAD v75a(0x0)
    0x75d: v75d = CALLER 
    0x75e: v75e(0x1) = CONST 
    0x760: v760(0xa0) = CONST 
    0x762: v762(0x2) = CONST 
    0x764: v764(0x10000000000000000000000000000000000000000) = EXP v762(0x2), v760(0xa0)
    0x765: v765(0xffffffffffffffffffffffffffffffffffffffff) = SUB v764(0x10000000000000000000000000000000000000000), v75e(0x1)
    0x768: v768 = AND v765(0xffffffffffffffffffffffffffffffffffffffff), v75d
    0x76a: v76a = AND v75c, v765(0xffffffffffffffffffffffffffffffffffffffff)
    0x76b: v76b = EQ v76a, v768
    0x76c: v76c(0x774) = CONST 
    0x76f: JUMPI v76c(0x774), v76b

    Begin block 0x770
    prev=[0x759], succ=[]
    =================================
    0x770: v770(0x0) = CONST 
    0x773: REVERT v770(0x0), v770(0x0)

    Begin block 0x774
    prev=[0x759], succ=[0xd377]
    =================================
    0x775: v775(0x8) = CONST 
    0x777: SSTORE v775(0x8), v2f9
    0x778: JUMP v2f4(0xd377)

    Begin block 0xd377
    prev=[0x774], succ=[]
    =================================
    0xd378: STOP 

}

function balanceOf(address)() public {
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
    prev=[0x2fe], succ=[0x779]
    =================================
    0x30a: v30a(0xd398) = CONST 
    0x30d: v30d(0x1) = CONST 
    0x30f: v30f(0xa0) = CONST 
    0x311: v311(0x2) = CONST 
    0x313: v313(0x10000000000000000000000000000000000000000) = EXP v311(0x2), v30f(0xa0)
    0x314: v314(0xffffffffffffffffffffffffffffffffffffffff) = SUB v313(0x10000000000000000000000000000000000000000), v30d(0x1)
    0x315: v315(0x4) = CONST 
    0x317: v317 = CALLDATALOAD v315(0x4)
    0x318: v318 = AND v317, v314(0xffffffffffffffffffffffffffffffffffffffff)
    0x319: v319(0x779) = CONST 
    0x31c: JUMP v319(0x779)

    Begin block 0x779
    prev=[0x309], succ=[0xd398]
    =================================
    0x77a: v77a(0x5) = CONST 
    0x77c: v77c(0x20) = CONST 
    0x77e: MSTORE v77c(0x20), v77a(0x5)
    0x77f: v77f(0x0) = CONST 
    0x783: MSTORE v77f(0x0), v318
    0x784: v784(0x40) = CONST 
    0x787: v787 = SHA3 v77f(0x0), v784(0x40)
    0x788: v788 = SLOAD v787
    0x78a: JUMP v30a(0xd398)

    Begin block 0xd398
    prev=[0x779], succ=[]
    =================================
    0xd399: vd399(0x40) = CONST 
    0xd39b: vd39b = MLOAD vd399(0x40)
    0xd39e: MSTORE vd39b, v788
    0xd39f: vd39f(0x20) = CONST 
    0xd3a1: vd3a1 = ADD vd39f(0x20), vd39b
    0xd3a2: vd3a2(0x40) = CONST 
    0xd3a4: vd3a4 = MLOAD vd3a2(0x40)
    0xd3a7: vd3a7 = SUB vd3a1, vd3a4
    0xd3a9: RETURN vd3a4, vd3a7

}

function mintToken(address,uint256)() public {
    Begin block 0x31d
    prev=[], succ=[0x324, 0x328]
    =================================
    0x31e: v31e = CALLVALUE 
    0x31f: v31f = ISZERO v31e
    0x320: v320(0x328) = CONST 
    0x323: JUMPI v320(0x328), v31f

    Begin block 0x324
    prev=[0x31d], succ=[]
    =================================
    0x324: v324(0x0) = CONST 
    0x327: REVERT v324(0x0), v324(0x0)

    Begin block 0x328
    prev=[0x31d], succ=[0x78b]
    =================================
    0x329: v329(0xd3c9) = CONST 
    0x32c: v32c(0x1) = CONST 
    0x32e: v32e(0xa0) = CONST 
    0x330: v330(0x2) = CONST 
    0x332: v332(0x10000000000000000000000000000000000000000) = EXP v330(0x2), v32e(0xa0)
    0x333: v333(0xffffffffffffffffffffffffffffffffffffffff) = SUB v332(0x10000000000000000000000000000000000000000), v32c(0x1)
    0x334: v334(0x4) = CONST 
    0x336: v336 = CALLDATALOAD v334(0x4)
    0x337: v337 = AND v336, v333(0xffffffffffffffffffffffffffffffffffffffff)
    0x338: v338(0x24) = CONST 
    0x33a: v33a = CALLDATALOAD v338(0x24)
    0x33b: v33b(0x78b) = CONST 
    0x33e: JUMP v33b(0x78b)

    Begin block 0x78b
    prev=[0x328], succ=[0x7a2, 0x7a6]
    =================================
    0x78c: v78c(0x0) = CONST 
    0x78e: v78e = SLOAD v78c(0x0)
    0x78f: v78f = CALLER 
    0x790: v790(0x1) = CONST 
    0x792: v792(0xa0) = CONST 
    0x794: v794(0x2) = CONST 
    0x796: v796(0x10000000000000000000000000000000000000000) = EXP v794(0x2), v792(0xa0)
    0x797: v797(0xffffffffffffffffffffffffffffffffffffffff) = SUB v796(0x10000000000000000000000000000000000000000), v790(0x1)
    0x79a: v79a = AND v797(0xffffffffffffffffffffffffffffffffffffffff), v78f
    0x79c: v79c = AND v78e, v797(0xffffffffffffffffffffffffffffffffffffffff)
    0x79d: v79d = EQ v79c, v79a
    0x79e: v79e(0x7a6) = CONST 
    0x7a1: JUMPI v79e(0x7a6), v79d

    Begin block 0x7a2
    prev=[0x78b], succ=[]
    =================================
    0x7a2: v7a2(0x0) = CONST 
    0x7a5: REVERT v7a2(0x0), v7a2(0x0)

    Begin block 0x7a6
    prev=[0x78b], succ=[0xd3c9]
    =================================
    0x7a7: v7a7(0x1) = CONST 
    0x7a9: v7a9(0xa0) = CONST 
    0x7ab: v7ab(0x2) = CONST 
    0x7ad: v7ad(0x10000000000000000000000000000000000000000) = EXP v7ab(0x2), v7a9(0xa0)
    0x7ae: v7ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ad(0x10000000000000000000000000000000000000000), v7a7(0x1)
    0x7b1: v7b1 = AND v337, v7ae(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b2: v7b2(0x0) = CONST 
    0x7b6: MSTORE v7b2(0x0), v7b1
    0x7b7: v7b7(0x5) = CONST 
    0x7b9: v7b9(0x20) = CONST 
    0x7bb: MSTORE v7b9(0x20), v7b7(0x5)
    0x7bc: v7bc(0x40) = CONST 
    0x7c0: v7c0 = SHA3 v7b2(0x0), v7bc(0x40)
    0x7c2: v7c2 = SLOAD v7c0
    0x7c4: v7c4 = ADD v33a, v7c2
    0x7c6: SSTORE v7c0, v7c4
    0x7c7: v7c7(0x4) = CONST 
    0x7ca: v7ca = SLOAD v7c7(0x4)
    0x7cc: v7cc = ADD v33a, v7ca
    0x7ce: SSTORE v7c7(0x4), v7cc
    0x7cf: v7cf = ADDRESS 
    0x7d2: v7d2 = AND v7ae(0xffffffffffffffffffffffffffffffffffffffff), v7cf
    0x7d4: v7d4(0x0) = CONST 
    0x7d7: v7d7 = MLOAD v7d4(0x0)
    0x7d8: v7d8(0x20) = CONST 
    0x7da: v7da(0xedf) = CONST 
    0x7e2: MSTORE v7d4(0x0), v7d7
    0x7e6: v7e6 = MLOAD v7bc(0x40)
    0x7e9: MSTORE v7e6, v33a
    0x7ea: v7ea(0x20) = CONST 
    0x7ec: v7ec = ADD v7ea(0x20), v7e6
    0x7ed: v7ed(0x40) = CONST 
    0x7ef: v7ef = MLOAD v7ed(0x40)
    0x7f2: v7f2 = SUB v7ec, v7ef
    0x7f4: LOG3 v7ef, v7f2, v4045e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v7b2(0x0), v7d2
    0x7f6: v7f6(0x1) = CONST 
    0x7f8: v7f8(0xa0) = CONST 
    0x7fa: v7fa(0x2) = CONST 
    0x7fc: v7fc(0x10000000000000000000000000000000000000000) = EXP v7fa(0x2), v7f8(0xa0)
    0x7fd: v7fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7fc(0x10000000000000000000000000000000000000000), v7f6(0x1)
    0x7fe: v7fe = AND v7fd(0xffffffffffffffffffffffffffffffffffffffff), v337
    0x7ff: v7ff = ADDRESS 
    0x800: v800(0x1) = CONST 
    0x802: v802(0xa0) = CONST 
    0x804: v804(0x2) = CONST 
    0x806: v806(0x10000000000000000000000000000000000000000) = EXP v804(0x2), v802(0xa0)
    0x807: v807(0xffffffffffffffffffffffffffffffffffffffff) = SUB v806(0x10000000000000000000000000000000000000000), v800(0x1)
    0x808: v808 = AND v807(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x809: v809(0x0) = CONST 
    0x80c: v80c = MLOAD v809(0x0)
    0x80d: v80d(0x20) = CONST 
    0x80f: v80f(0xedf) = CONST 
    0x817: MSTORE v809(0x0), v80c
    0x819: v819(0x40) = CONST 
    0x81b: v81b = MLOAD v819(0x40)
    0x81e: MSTORE v81b, v33a
    0x81f: v81f(0x20) = CONST 
    0x821: v821 = ADD v81f(0x20), v81b
    0x822: v822(0x40) = CONST 
    0x824: v824 = MLOAD v822(0x40)
    0x827: v827 = SUB v821, v824
    0x829: LOG3 v824, v827, v4185e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v808, v7fe
    0x82c: JUMP v329(0xd3c9)
    0x4045e: v4045e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x4185e: v4185e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xd3c9
    prev=[0x7a6], succ=[]
    =================================
    0xd3ca: STOP 

}

function burnFrom(address,uint256)() public {
    Begin block 0x33f
    prev=[], succ=[0x346, 0x34a]
    =================================
    0x340: v340 = CALLVALUE 
    0x341: v341 = ISZERO v340
    0x342: v342(0x34a) = CONST 
    0x345: JUMPI v342(0x34a), v341

    Begin block 0x346
    prev=[0x33f], succ=[]
    =================================
    0x346: v346(0x0) = CONST 
    0x349: REVERT v346(0x0), v346(0x0)

    Begin block 0x34a
    prev=[0x33f], succ=[0x82d]
    =================================
    0x34b: v34b(0xd3ea) = CONST 
    0x34e: v34e(0x1) = CONST 
    0x350: v350(0xa0) = CONST 
    0x352: v352(0x2) = CONST 
    0x354: v354(0x10000000000000000000000000000000000000000) = EXP v352(0x2), v350(0xa0)
    0x355: v355(0xffffffffffffffffffffffffffffffffffffffff) = SUB v354(0x10000000000000000000000000000000000000000), v34e(0x1)
    0x356: v356(0x4) = CONST 
    0x358: v358 = CALLDATALOAD v356(0x4)
    0x359: v359 = AND v358, v355(0xffffffffffffffffffffffffffffffffffffffff)
    0x35a: v35a(0x24) = CONST 
    0x35c: v35c = CALLDATALOAD v35a(0x24)
    0x35d: v35d(0x82d) = CONST 
    0x360: JUMP v35d(0x82d)

    Begin block 0x82d
    prev=[0x34a], succ=[0x84f, 0x853]
    =================================
    0x82e: v82e(0x1) = CONST 
    0x830: v830(0xa0) = CONST 
    0x832: v832(0x2) = CONST 
    0x834: v834(0x10000000000000000000000000000000000000000) = EXP v832(0x2), v830(0xa0)
    0x835: v835(0xffffffffffffffffffffffffffffffffffffffff) = SUB v834(0x10000000000000000000000000000000000000000), v82e(0x1)
    0x837: v837 = AND v359, v835(0xffffffffffffffffffffffffffffffffffffffff)
    0x838: v838(0x0) = CONST 
    0x83c: MSTORE v838(0x0), v837
    0x83d: v83d(0x5) = CONST 
    0x83f: v83f(0x20) = CONST 
    0x841: MSTORE v83f(0x20), v83d(0x5)
    0x842: v842(0x40) = CONST 
    0x845: v845 = SHA3 v838(0x0), v842(0x40)
    0x846: v846 = SLOAD v845
    0x849: v849 = LT v846, v35c
    0x84a: v84a = ISZERO v849
    0x84b: v84b(0x853) = CONST 
    0x84e: JUMPI v84b(0x853), v84a

    Begin block 0x84f
    prev=[0x82d], succ=[]
    =================================
    0x84f: v84f(0x0) = CONST 
    0x852: REVERT v84f(0x0), v84f(0x0)

    Begin block 0x853
    prev=[0x82d], succ=[0x882, 0x886]
    =================================
    0x854: v854(0x1) = CONST 
    0x856: v856(0xa0) = CONST 
    0x858: v858(0x2) = CONST 
    0x85a: v85a(0x10000000000000000000000000000000000000000) = EXP v858(0x2), v856(0xa0)
    0x85b: v85b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v85a(0x10000000000000000000000000000000000000000), v854(0x1)
    0x85e: v85e = AND v359, v85b(0xffffffffffffffffffffffffffffffffffffffff)
    0x85f: v85f(0x0) = CONST 
    0x863: MSTORE v85f(0x0), v85e
    0x864: v864(0x6) = CONST 
    0x866: v866(0x20) = CONST 
    0x86a: MSTORE v866(0x20), v864(0x6)
    0x86b: v86b(0x40) = CONST 
    0x86f: v86f = SHA3 v85f(0x0), v86b(0x40)
    0x870: v870 = CALLER 
    0x873: v873 = AND v85b(0xffffffffffffffffffffffffffffffffffffffff), v870
    0x875: MSTORE v85f(0x0), v873
    0x878: MSTORE v866(0x20), v86f
    0x879: v879 = SHA3 v85f(0x0), v86b(0x40)
    0x87a: v87a = SLOAD v879
    0x87c: v87c = GT v35c, v87a
    0x87d: v87d = ISZERO v87c
    0x87e: v87e(0x886) = CONST 
    0x881: JUMPI v87e(0x886), v87d

    Begin block 0x882
    prev=[0x853], succ=[]
    =================================
    0x882: v882(0x0) = CONST 
    0x885: REVERT v882(0x0), v882(0x0)

    Begin block 0x886
    prev=[0x853], succ=[0xd3ea]
    =================================
    0x887: v887(0x1) = CONST 
    0x889: v889(0xa0) = CONST 
    0x88b: v88b(0x2) = CONST 
    0x88d: v88d(0x10000000000000000000000000000000000000000) = EXP v88b(0x2), v889(0xa0)
    0x88e: v88e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v88d(0x10000000000000000000000000000000000000000), v887(0x1)
    0x891: v891 = AND v359, v88e(0xffffffffffffffffffffffffffffffffffffffff)
    0x892: v892(0x0) = CONST 
    0x896: MSTORE v892(0x0), v891
    0x897: v897(0x5) = CONST 
    0x899: v899(0x20) = CONST 
    0x89d: MSTORE v899(0x20), v897(0x5)
    0x89e: v89e(0x40) = CONST 
    0x8a2: v8a2 = SHA3 v892(0x0), v89e(0x40)
    0x8a4: v8a4 = SLOAD v8a2
    0x8a7: v8a7 = SUB v8a4, v35c
    0x8a9: SSTORE v8a2, v8a7
    0x8aa: v8aa(0x6) = CONST 
    0x8ad: MSTORE v899(0x20), v8aa(0x6)
    0x8b0: v8b0 = SHA3 v892(0x0), v89e(0x40)
    0x8b1: v8b1 = CALLER 
    0x8b4: v8b4 = AND v88e(0xffffffffffffffffffffffffffffffffffffffff), v8b1
    0x8b6: MSTORE v892(0x0), v8b4
    0x8b9: MSTORE v899(0x20), v8b0
    0x8bc: v8bc = SHA3 v892(0x0), v89e(0x40)
    0x8be: v8be = SLOAD v8bc
    0x8c1: v8c1 = SUB v8be, v35c
    0x8c3: SSTORE v8bc, v8c1
    0x8c4: v8c4(0x4) = CONST 
    0x8c7: v8c7 = SLOAD v8c4(0x4)
    0x8ca: v8ca = SUB v8c7, v35c
    0x8cc: SSTORE v8c4(0x4), v8ca
    0x8ce: v8ce(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x8f2: v8f2 = MLOAD v89e(0x40)
    0x8f5: MSTORE v8f2, v35c
    0x8f6: v8f6(0x20) = CONST 
    0x8f8: v8f8 = ADD v8f6(0x20), v8f2
    0x8f9: v8f9(0x40) = CONST 
    0x8fb: v8fb = MLOAD v8f9(0x40)
    0x8fe: v8fe = SUB v8f8, v8fb
    0x900: LOG2 v8fb, v8fe, v8ce(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v891
    0x902: v902(0x1) = CONST 
    0x908: JUMP v34b(0xd3ea)

    Begin block 0xd3ea
    prev=[0x886], succ=[]
    =================================
    0xd3eb: vd3eb(0x40) = CONST 
    0xd3ed: vd3ed = MLOAD vd3eb(0x40)
    0xd3ef: vd3ef = ISZERO v902(0x1)
    0xd3f0: vd3f0 = ISZERO vd3ef
    0xd3f2: MSTORE vd3ed, vd3f0
    0xd3f3: vd3f3(0x20) = CONST 
    0xd3f5: vd3f5 = ADD vd3f3(0x20), vd3ed
    0xd3f6: vd3f6(0x40) = CONST 
    0xd3f8: vd3f8 = MLOAD vd3f6(0x40)
    0xd3fb: vd3fb = SUB vd3f5, vd3f8
    0xd3fd: RETURN vd3f8, vd3fb

}

function buyPrice()() public {
    Begin block 0x361
    prev=[], succ=[0x368, 0x36c]
    =================================
    0x362: v362 = CALLVALUE 
    0x363: v363 = ISZERO v362
    0x364: v364(0x36c) = CONST 
    0x367: JUMPI v364(0x36c), v363

    Begin block 0x368
    prev=[0x361], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: REVERT v368(0x0), v368(0x0)

    Begin block 0x36c
    prev=[0x361], succ=[0x909]
    =================================
    0x36d: v36d(0xd41d) = CONST 
    0x370: v370(0x909) = CONST 
    0x373: JUMP v370(0x909)

    Begin block 0x909
    prev=[0x36c], succ=[0xd41d]
    =================================
    0x90a: v90a(0xa) = CONST 
    0x90c: v90c = SLOAD v90a(0xa)
    0x90e: JUMP v36d(0xd41d)

    Begin block 0xd41d
    prev=[0x909], succ=[]
    =================================
    0xd41e: vd41e(0x40) = CONST 
    0xd420: vd420 = MLOAD vd41e(0x40)
    0xd423: MSTORE vd420, v90c
    0xd424: vd424(0x20) = CONST 
    0xd426: vd426 = ADD vd424(0x20), vd420
    0xd427: vd427(0x40) = CONST 
    0xd429: vd429 = MLOAD vd427(0x40)
    0xd42c: vd42c = SUB vd426, vd429
    0xd42e: RETURN vd429, vd42c

}

function owner()() public {
    Begin block 0x374
    prev=[], succ=[0x37b, 0x37f]
    =================================
    0x375: v375 = CALLVALUE 
    0x376: v376 = ISZERO v375
    0x377: v377(0x37f) = CONST 
    0x37a: JUMPI v377(0x37f), v376

    Begin block 0x37b
    prev=[0x374], succ=[]
    =================================
    0x37b: v37b(0x0) = CONST 
    0x37e: REVERT v37b(0x0), v37b(0x0)

    Begin block 0x37f
    prev=[0x374], succ=[0x90f]
    =================================
    0x380: v380(0x387) = CONST 
    0x383: v383(0x90f) = CONST 
    0x386: JUMP v383(0x90f)

    Begin block 0x90f
    prev=[0x37f], succ=[0x387]
    =================================
    0x910: v910(0x0) = CONST 
    0x912: v912 = SLOAD v910(0x0)
    0x913: v913(0x1) = CONST 
    0x915: v915(0xa0) = CONST 
    0x917: v917(0x2) = CONST 
    0x919: v919(0x10000000000000000000000000000000000000000) = EXP v917(0x2), v915(0xa0)
    0x91a: v91a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v919(0x10000000000000000000000000000000000000000), v913(0x1)
    0x91b: v91b = AND v91a(0xffffffffffffffffffffffffffffffffffffffff), v912
    0x91d: JUMP v380(0x387)

    Begin block 0x387
    prev=[0x90f], succ=[]
    =================================
    0x388: v388(0x40) = CONST 
    0x38a: v38a = MLOAD v388(0x40)
    0x38b: v38b(0x1) = CONST 
    0x38d: v38d(0xa0) = CONST 
    0x38f: v38f(0x2) = CONST 
    0x391: v391(0x10000000000000000000000000000000000000000) = EXP v38f(0x2), v38d(0xa0)
    0x392: v392(0xffffffffffffffffffffffffffffffffffffffff) = SUB v391(0x10000000000000000000000000000000000000000), v38b(0x1)
    0x395: v395 = AND v91b, v392(0xffffffffffffffffffffffffffffffffffffffff)
    0x397: MSTORE v38a, v395
    0x398: v398(0x20) = CONST 
    0x39a: v39a = ADD v398(0x20), v38a
    0x39b: v39b(0x40) = CONST 
    0x39d: v39d = MLOAD v39b(0x40)
    0x3a0: v3a0 = SUB v39a, v39d
    0x3a2: RETURN v39d, v3a0

}

function symbol()() public {
    Begin block 0x3a3
    prev=[], succ=[0x3aa, 0x3ae]
    =================================
    0x3a4: v3a4 = CALLVALUE 
    0x3a5: v3a5 = ISZERO v3a4
    0x3a6: v3a6(0x3ae) = CONST 
    0x3a9: JUMPI v3a6(0x3ae), v3a5

    Begin block 0x3aa
    prev=[0x3a3], succ=[]
    =================================
    0x3aa: v3aa(0x0) = CONST 
    0x3ad: REVERT v3aa(0x0), v3aa(0x0)

    Begin block 0x3ae
    prev=[0x3a3], succ=[0xd44e]
    =================================
    0x3af: v3af(0xd44e) = CONST 
    0x3b2: v3b2(0x91e) = CONST 
    0x3b5: v3b5_0, v3b5_1 = CALLPRIVATE v3b2(0x91e), v3af(0xd44e)

    Begin block 0xd44e
    prev=[0x3ae], succ=[0x1ad0x3a3]
    =================================
    0xd44f: vd44f(0x40) = CONST 
    0xd451: vd451 = MLOAD vd44f(0x40)
    0xd452: vd452(0x20) = CONST 
    0xd456: MSTORE vd451, vd452(0x20)
    0xd45a: vd45a = ADD vd451, vd452(0x20)
    0xd45e: vd45e = MLOAD v3b5_0
    0xd460: MSTORE vd45a, vd45e
    0xd461: vd461(0x20) = CONST 
    0xd463: vd463 = ADD vd461(0x20), vd45a
    0xd467: vd467 = MLOAD v3b5_0
    0xd469: vd469(0x20) = CONST 
    0xd46b: vd46b = ADD vd469(0x20), v3b5_0
    0xd470: vd470(0x0) = CONST 
    0xf11b: vf11b(0x1ad) = CONST 
    0xf13b: JUMP vf11b(0x1ad)

    Begin block 0x1ad0x3a3
    prev=[0xd44e, 0x1b60x3a3], succ=[0x1c50x3a3, 0x1b60x3a3]
    =================================
    0x1ad0x3a3_0x0: v1ad3a3_0 = PHI vd470(0x0), v3a31c0
    0x1b00x3a3: v3a31b0 = LT v1ad3a3_0, vd467
    0x1b10x3a3: v3a31b1 = ISZERO v3a31b0
    0x1b20x3a3: v3a31b2(0x1c5) = CONST 
    0x1b50x3a3: JUMPI v3a31b2(0x1c5), v3a31b1

    Begin block 0x1c50x3a3
    prev=[0x1ad0x3a3], succ=[0x1d90x3a3, 0x1f20x3a3]
    =================================
    0x1ce0x3a3: v3a31ce = ADD vd467, vd463
    0x1d00x3a3: v3a31d0(0x1f) = CONST 
    0x1d20x3a3: v3a31d2 = AND v3a31d0(0x1f), vd467
    0x1d40x3a3: v3a31d4 = ISZERO v3a31d2
    0x1d50x3a3: v3a31d5(0x1f2) = CONST 
    0x1d80x3a3: JUMPI v3a31d5(0x1f2), v3a31d4

    Begin block 0x1d90x3a3
    prev=[0x1c50x3a3], succ=[0x1f20x3a3]
    =================================
    0x1db0x3a3: v3a31db = SUB v3a31ce, v3a31d2
    0x1dd0x3a3: v3a31dd = MLOAD v3a31db
    0x1de0x3a3: v3a31de(0x1) = CONST 
    0x1e10x3a3: v3a31e1(0x20) = CONST 
    0x1e30x3a3: v3a31e3 = SUB v3a31e1(0x20), v3a31d2
    0x1e40x3a3: v3a31e4(0x100) = CONST 
    0x1e70x3a3: v3a31e7 = EXP v3a31e4(0x100), v3a31e3
    0x1e80x3a3: v3a31e8 = SUB v3a31e7, v3a31de(0x1)
    0x1e90x3a3: v3a31e9 = NOT v3a31e8
    0x1ea0x3a3: v3a31ea = AND v3a31e9, v3a31dd
    0x1ec0x3a3: MSTORE v3a31db, v3a31ea
    0x1ed0x3a3: v3a31ed(0x20) = CONST 
    0x1ef0x3a3: v3a31ef = ADD v3a31ed(0x20), v3a31db
    0x28560x3a3: v3a32856(0x1f2) = CONST 
    0x28760x3a3: JUMP v3a32856(0x1f2)

    Begin block 0x1f20x3a3
    prev=[0x1c50x3a3, 0x1d90x3a3], succ=[]
    =================================
    0x1f20x3a3_0x1: v1f23a3_1 = PHI v3a31ef, v3a31ce
    0x1f80x3a3: v3a31f8(0x40) = CONST 
    0x1fa0x3a3: v3a31fa = MLOAD v3a31f8(0x40)
    0x1fd0x3a3: v3a31fd = SUB v1f23a3_1, v3a31fa
    0x1ff0x3a3: RETURN v3a31fa, v3a31fd

    Begin block 0x1b60x3a3
    prev=[0x1ad0x3a3], succ=[0x1ad0x3a3]
    =================================
    0x1b60x3a3_0x0: v1b63a3_0 = PHI vd470(0x0), v3a31c0
    0x1b80x3a3: v3a31b8 = ADD vd46b, v1b63a3_0
    0x1b90x3a3: v3a31b9 = MLOAD v3a31b8
    0x1bc0x3a3: v3a31bc = ADD v1b63a3_0, vd463
    0x1bd0x3a3: MSTORE v3a31bc, v3a31b9
    0x1be0x3a3: v3a31be(0x20) = CONST 
    0x1c00x3a3: v3a31c0 = ADD v3a31be(0x20), v1b63a3_0
    0x1c10x3a3: v3a31c1(0x1ad) = CONST 
    0x1c40x3a3: JUMP v3a31c1(0x1ad)

}

function transfer(address,uint256)() public {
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
    prev=[0x3b6], succ=[0xf15b]
    =================================
    0x3c2: v3c2(0xf15b) = CONST 
    0x3c5: v3c5(0x1) = CONST 
    0x3c7: v3c7(0xa0) = CONST 
    0x3c9: v3c9(0x2) = CONST 
    0x3cb: v3cb(0x10000000000000000000000000000000000000000) = EXP v3c9(0x2), v3c7(0xa0)
    0x3cc: v3cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cb(0x10000000000000000000000000000000000000000), v3c5(0x1)
    0x3cd: v3cd(0x4) = CONST 
    0x3cf: v3cf = CALLDATALOAD v3cd(0x4)
    0x3d0: v3d0 = AND v3cf, v3cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d1: v3d1(0x24) = CONST 
    0x3d3: v3d3 = CALLDATALOAD v3d1(0x24)
    0x3d4: v3d4(0x989) = CONST 
    0x3d7: CALLPRIVATE v3d4(0x989), v3d3, v3d0, v3c2(0xf15b)

    Begin block 0xf15b
    prev=[0x3c1], succ=[]
    =================================
    0xf15c: STOP 

}

function frozenAccount(address)() public {
    Begin block 0x3d8
    prev=[], succ=[0x3df, 0x3e3]
    =================================
    0x3d9: v3d9 = CALLVALUE 
    0x3da: v3da = ISZERO v3d9
    0x3db: v3db(0x3e3) = CONST 
    0x3de: JUMPI v3db(0x3e3), v3da

    Begin block 0x3df
    prev=[0x3d8], succ=[]
    =================================
    0x3df: v3df(0x0) = CONST 
    0x3e2: REVERT v3df(0x0), v3df(0x0)

    Begin block 0x3e3
    prev=[0x3d8], succ=[0x998]
    =================================
    0x3e4: v3e4(0xf17c) = CONST 
    0x3e7: v3e7(0x1) = CONST 
    0x3e9: v3e9(0xa0) = CONST 
    0x3eb: v3eb(0x2) = CONST 
    0x3ed: v3ed(0x10000000000000000000000000000000000000000) = EXP v3eb(0x2), v3e9(0xa0)
    0x3ee: v3ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ed(0x10000000000000000000000000000000000000000), v3e7(0x1)
    0x3ef: v3ef(0x4) = CONST 
    0x3f1: v3f1 = CALLDATALOAD v3ef(0x4)
    0x3f2: v3f2 = AND v3f1, v3ee(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f3: v3f3(0x998) = CONST 
    0x3f6: JUMP v3f3(0x998)

    Begin block 0x998
    prev=[0x3e3], succ=[0xf17c]
    =================================
    0x999: v999(0xb) = CONST 
    0x99b: v99b(0x20) = CONST 
    0x99d: MSTORE v99b(0x20), v999(0xb)
    0x99e: v99e(0x0) = CONST 
    0x9a2: MSTORE v99e(0x0), v3f2
    0x9a3: v9a3(0x40) = CONST 
    0x9a6: v9a6 = SHA3 v99e(0x0), v9a3(0x40)
    0x9a7: v9a7 = SLOAD v9a6
    0x9a8: v9a8(0xff) = CONST 
    0x9aa: v9aa = AND v9a8(0xff), v9a7
    0x9ac: JUMP v3e4(0xf17c)

    Begin block 0xf17c
    prev=[0x998], succ=[]
    =================================
    0xf17d: vf17d(0x40) = CONST 
    0xf17f: vf17f = MLOAD vf17d(0x40)
    0xf181: vf181 = ISZERO v9aa
    0xf182: vf182 = ISZERO vf181
    0xf184: MSTORE vf17f, vf182
    0xf185: vf185(0x20) = CONST 
    0xf187: vf187 = ADD vf185(0x20), vf17f
    0xf188: vf188(0x40) = CONST 
    0xf18a: vf18a = MLOAD vf188(0x40)
    0xf18d: vf18d = SUB vf187, vf18a
    0xf18f: RETURN vf18a, vf18d

}

function setMinBalance(uint256)() public {
    Begin block 0x3f7
    prev=[], succ=[0x3fe, 0x402]
    =================================
    0x3f8: v3f8 = CALLVALUE 
    0x3f9: v3f9 = ISZERO v3f8
    0x3fa: v3fa(0x402) = CONST 
    0x3fd: JUMPI v3fa(0x402), v3f9

    Begin block 0x3fe
    prev=[0x3f7], succ=[]
    =================================
    0x3fe: v3fe(0x0) = CONST 
    0x401: REVERT v3fe(0x0), v3fe(0x0)

    Begin block 0x402
    prev=[0x3f7], succ=[0x9ad]
    =================================
    0x403: v403(0xf1af) = CONST 
    0x406: v406(0x4) = CONST 
    0x408: v408 = CALLDATALOAD v406(0x4)
    0x409: v409(0x9ad) = CONST 
    0x40c: JUMP v409(0x9ad)

    Begin block 0x9ad
    prev=[0x402], succ=[0x9c4, 0x9c8]
    =================================
    0x9ae: v9ae(0x0) = CONST 
    0x9b0: v9b0 = SLOAD v9ae(0x0)
    0x9b1: v9b1 = CALLER 
    0x9b2: v9b2(0x1) = CONST 
    0x9b4: v9b4(0xa0) = CONST 
    0x9b6: v9b6(0x2) = CONST 
    0x9b8: v9b8(0x10000000000000000000000000000000000000000) = EXP v9b6(0x2), v9b4(0xa0)
    0x9b9: v9b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b8(0x10000000000000000000000000000000000000000), v9b2(0x1)
    0x9bc: v9bc = AND v9b9(0xffffffffffffffffffffffffffffffffffffffff), v9b1
    0x9be: v9be = AND v9b0, v9b9(0xffffffffffffffffffffffffffffffffffffffff)
    0x9bf: v9bf = EQ v9be, v9bc
    0x9c0: v9c0(0x9c8) = CONST 
    0x9c3: JUMPI v9c0(0x9c8), v9bf

    Begin block 0x9c4
    prev=[0x9ad], succ=[]
    =================================
    0x9c4: v9c4(0x0) = CONST 
    0x9c7: REVERT v9c4(0x0), v9c4(0x0)

    Begin block 0x9c8
    prev=[0x9ad], succ=[0xf1af]
    =================================
    0x9c9: v9c9(0x38d7ea4c68000) = CONST 
    0x9d1: v9d1 = MUL v9c9(0x38d7ea4c68000), v408
    0x9d2: v9d2(0x7) = CONST 
    0x9d4: SSTORE v9d2(0x7), v9d1
    0x9d5: JUMP v403(0xf1af)

    Begin block 0xf1af
    prev=[0x9c8], succ=[]
    =================================
    0xf1b0: STOP 

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x40d
    prev=[], succ=[0x414, 0x418]
    =================================
    0x40e: v40e = CALLVALUE 
    0x40f: v40f = ISZERO v40e
    0x410: v410(0x418) = CONST 
    0x413: JUMPI v410(0x418), v40f

    Begin block 0x414
    prev=[0x40d], succ=[]
    =================================
    0x414: v414(0x0) = CONST 
    0x417: REVERT v414(0x0), v414(0x0)

    Begin block 0x418
    prev=[0x40d], succ=[0xf1d0]
    =================================
    0x419: v419(0xf1d0) = CONST 
    0x41c: v41c(0x4) = CONST 
    0x41f: v41f = CALLDATALOAD v41c(0x4)
    0x420: v420(0x1) = CONST 
    0x422: v422(0xa0) = CONST 
    0x424: v424(0x2) = CONST 
    0x426: v426(0x10000000000000000000000000000000000000000) = EXP v424(0x2), v422(0xa0)
    0x427: v427(0xffffffffffffffffffffffffffffffffffffffff) = SUB v426(0x10000000000000000000000000000000000000000), v420(0x1)
    0x428: v428 = AND v427(0xffffffffffffffffffffffffffffffffffffffff), v41f
    0x42a: v42a(0x24) = CONST 
    0x42d: v42d = CALLDATALOAD v42a(0x24)
    0x430: v430(0x64) = CONST 
    0x433: v433(0x44) = CONST 
    0x435: v435 = CALLDATALOAD v433(0x44)
    0x438: v438 = ADD v435, v42a(0x24)
    0x43b: v43b = ADD v41c(0x4), v435
    0x43c: v43c = CALLDATALOAD v43b
    0x43e: v43e(0x20) = CONST 
    0x440: v440(0x1f) = CONST 
    0x443: v443 = ADD v43c, v440(0x1f)
    0x446: v446 = DIV v443, v43e(0x20)
    0x448: v448 = MUL v43e(0x20), v446
    0x449: v449 = ADD v448, v43e(0x20)
    0x44a: v44a(0x40) = CONST 
    0x44c: v44c = MLOAD v44a(0x40)
    0x44f: v44f = ADD v44c, v449
    0x450: v450(0x40) = CONST 
    0x452: MSTORE v450(0x40), v44f
    0x455: MSTORE v44c, v43c
    0x459: v459(0x20) = CONST 
    0x45c: v45c = ADD v44c, v459(0x20)
    0x462: CALLDATACOPY v45c, v438, v43c
    0x467: v467(0x9d6) = CONST 
    0x471: v471_0 = CALLPRIVATE v467(0x9d6), v44c, v42d, v428, v419(0xf1d0)

    Begin block 0xf1d0
    prev=[0x418], succ=[]
    =================================
    0xf1d1: vf1d1(0x40) = CONST 
    0xf1d3: vf1d3 = MLOAD vf1d1(0x40)
    0xf1d5: vf1d5 = ISZERO v471_0
    0xf1d6: vf1d6 = ISZERO vf1d5
    0xf1d8: MSTORE vf1d3, vf1d6
    0xf1d9: vf1d9(0x20) = CONST 
    0xf1db: vf1db = ADD vf1d9(0x20), vf1d3
    0xf1dc: vf1dc(0x40) = CONST 
    0xf1de: vf1de = MLOAD vf1dc(0x40)
    0xf1e1: vf1e1 = SUB vf1db, vf1de
    0xf1e3: RETURN vf1de, vf1e1

}

function allowance(address,address)() public {
    Begin block 0x472
    prev=[], succ=[0x479, 0x47d]
    =================================
    0x473: v473 = CALLVALUE 
    0x474: v474 = ISZERO v473
    0x475: v475(0x47d) = CONST 
    0x478: JUMPI v475(0x47d), v474

    Begin block 0x479
    prev=[0x472], succ=[]
    =================================
    0x479: v479(0x0) = CONST 
    0x47c: REVERT v479(0x0), v479(0x0)

    Begin block 0x47d
    prev=[0x472], succ=[0xb08]
    =================================
    0x47e: v47e(0xf203) = CONST 
    0x481: v481(0x1) = CONST 
    0x483: v483(0xa0) = CONST 
    0x485: v485(0x2) = CONST 
    0x487: v487(0x10000000000000000000000000000000000000000) = EXP v485(0x2), v483(0xa0)
    0x488: v488(0xffffffffffffffffffffffffffffffffffffffff) = SUB v487(0x10000000000000000000000000000000000000000), v481(0x1)
    0x489: v489(0x4) = CONST 
    0x48b: v48b = CALLDATALOAD v489(0x4)
    0x48d: v48d = AND v488(0xffffffffffffffffffffffffffffffffffffffff), v48b
    0x48f: v48f(0x24) = CONST 
    0x491: v491 = CALLDATALOAD v48f(0x24)
    0x492: v492 = AND v491, v488(0xffffffffffffffffffffffffffffffffffffffff)
    0x493: v493(0xb08) = CONST 
    0x496: JUMP v493(0xb08)

    Begin block 0xb08
    prev=[0x47d], succ=[0xf203]
    =================================
    0xb09: vb09(0x6) = CONST 
    0xb0b: vb0b(0x20) = CONST 
    0xb0f: MSTORE vb0b(0x20), vb09(0x6)
    0xb10: vb10(0x0) = CONST 
    0xb14: MSTORE vb10(0x0), v48d
    0xb15: vb15(0x40) = CONST 
    0xb19: vb19 = SHA3 vb10(0x0), vb15(0x40)
    0xb1c: MSTORE vb0b(0x20), vb19
    0xb1f: MSTORE vb10(0x0), v492
    0xb21: vb21 = SHA3 vb10(0x0), vb15(0x40)
    0xb22: vb22 = SLOAD vb21
    0xb24: JUMP v47e(0xf203)

    Begin block 0xf203
    prev=[0xb08], succ=[]
    =================================
    0xf204: vf204(0x40) = CONST 
    0xf206: vf206 = MLOAD vf204(0x40)
    0xf209: MSTORE vf206, vb22
    0xf20a: vf20a(0x20) = CONST 
    0xf20c: vf20c = ADD vf20a(0x20), vf206
    0xf20d: vf20d(0x40) = CONST 
    0xf20f: vf20f = MLOAD vf20d(0x40)
    0xf212: vf212 = SUB vf20c, vf20f
    0xf214: RETURN vf20f, vf212

}

function sendEtherToOwner()() public {
    Begin block 0x497
    prev=[], succ=[0x49e, 0x4a2]
    =================================
    0x498: v498 = CALLVALUE 
    0x499: v499 = ISZERO v498
    0x49a: v49a(0x4a2) = CONST 
    0x49d: JUMPI v49a(0x4a2), v499

    Begin block 0x49e
    prev=[0x497], succ=[]
    =================================
    0x49e: v49e(0x0) = CONST 
    0x4a1: REVERT v49e(0x0), v49e(0x0)

    Begin block 0x4a2
    prev=[0x497], succ=[0xf234]
    =================================
    0x4a3: v4a3(0xf234) = CONST 
    0x4a6: v4a6(0xb25) = CONST 
    0x4a9: CALLPRIVATE v4a6(0xb25), v4a3(0xf234)

    Begin block 0xf234
    prev=[0x4a2], succ=[]
    =================================
    0xf235: STOP 

}

function sell(uint256)() public {
    Begin block 0x4aa
    prev=[], succ=[0x4b1, 0x4b5]
    =================================
    0x4ab: v4ab = CALLVALUE 
    0x4ac: v4ac = ISZERO v4ab
    0x4ad: v4ad(0x4b5) = CONST 
    0x4b0: JUMPI v4ad(0x4b5), v4ac

    Begin block 0x4b1
    prev=[0x4aa], succ=[]
    =================================
    0x4b1: v4b1(0x0) = CONST 
    0x4b4: REVERT v4b1(0x0), v4b1(0x0)

    Begin block 0x4b5
    prev=[0x4aa], succ=[0xf255]
    =================================
    0x4b6: v4b6(0xf255) = CONST 
    0x4b9: v4b9(0x4) = CONST 
    0x4bb: v4bb = CALLDATALOAD v4b9(0x4)
    0x4bc: v4bc(0xb7b) = CONST 
    0x4bf: CALLPRIVATE v4bc(0xb7b), v4bb, v4b6(0xf255)

    Begin block 0xf255
    prev=[0x4b5], succ=[]
    =================================
    0xf256: STOP 

}

function freezeAccount(address,bool)() public {
    Begin block 0x4c0
    prev=[], succ=[0x4c7, 0x4cb]
    =================================
    0x4c1: v4c1 = CALLVALUE 
    0x4c2: v4c2 = ISZERO v4c1
    0x4c3: v4c3(0x4cb) = CONST 
    0x4c6: JUMPI v4c3(0x4cb), v4c2

    Begin block 0x4c7
    prev=[0x4c0], succ=[]
    =================================
    0x4c7: v4c7(0x0) = CONST 
    0x4ca: REVERT v4c7(0x0), v4c7(0x0)

    Begin block 0x4cb
    prev=[0x4c0], succ=[0xbf7]
    =================================
    0x4cc: v4cc(0xf276) = CONST 
    0x4cf: v4cf(0x1) = CONST 
    0x4d1: v4d1(0xa0) = CONST 
    0x4d3: v4d3(0x2) = CONST 
    0x4d5: v4d5(0x10000000000000000000000000000000000000000) = EXP v4d3(0x2), v4d1(0xa0)
    0x4d6: v4d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d5(0x10000000000000000000000000000000000000000), v4cf(0x1)
    0x4d7: v4d7(0x4) = CONST 
    0x4d9: v4d9 = CALLDATALOAD v4d7(0x4)
    0x4da: v4da = AND v4d9, v4d6(0xffffffffffffffffffffffffffffffffffffffff)
    0x4db: v4db(0x24) = CONST 
    0x4dd: v4dd = CALLDATALOAD v4db(0x24)
    0x4de: v4de = ISZERO v4dd
    0x4df: v4df = ISZERO v4de
    0x4e0: v4e0(0xbf7) = CONST 
    0x4e3: JUMP v4e0(0xbf7)

    Begin block 0xbf7
    prev=[0x4cb], succ=[0xc0e, 0xc12]
    =================================
    0xbf8: vbf8(0x0) = CONST 
    0xbfa: vbfa = SLOAD vbf8(0x0)
    0xbfb: vbfb = CALLER 
    0xbfc: vbfc(0x1) = CONST 
    0xbfe: vbfe(0xa0) = CONST 
    0xc00: vc00(0x2) = CONST 
    0xc02: vc02(0x10000000000000000000000000000000000000000) = EXP vc00(0x2), vbfe(0xa0)
    0xc03: vc03(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc02(0x10000000000000000000000000000000000000000), vbfc(0x1)
    0xc06: vc06 = AND vc03(0xffffffffffffffffffffffffffffffffffffffff), vbfb
    0xc08: vc08 = AND vbfa, vc03(0xffffffffffffffffffffffffffffffffffffffff)
    0xc09: vc09 = EQ vc08, vc06
    0xc0a: vc0a(0xc12) = CONST 
    0xc0d: JUMPI vc0a(0xc12), vc09

    Begin block 0xc0e
    prev=[0xbf7], succ=[]
    =================================
    0xc0e: vc0e(0x0) = CONST 
    0xc11: REVERT vc0e(0x0), vc0e(0x0)

    Begin block 0xc12
    prev=[0xbf7], succ=[0xf276]
    =================================
    0xc13: vc13(0x1) = CONST 
    0xc15: vc15(0xa0) = CONST 
    0xc17: vc17(0x2) = CONST 
    0xc19: vc19(0x10000000000000000000000000000000000000000) = EXP vc17(0x2), vc15(0xa0)
    0xc1a: vc1a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc19(0x10000000000000000000000000000000000000000), vc13(0x1)
    0xc1c: vc1c = AND v4da, vc1a(0xffffffffffffffffffffffffffffffffffffffff)
    0xc1d: vc1d(0x0) = CONST 
    0xc21: MSTORE vc1d(0x0), vc1c
    0xc22: vc22(0xb) = CONST 
    0xc24: vc24(0x20) = CONST 
    0xc26: MSTORE vc24(0x20), vc22(0xb)
    0xc27: vc27(0x40) = CONST 
    0xc2c: vc2c = SHA3 vc1d(0x0), vc27(0x40)
    0xc2e: vc2e = SLOAD vc2c
    0xc2f: vc2f(0xff) = CONST 
    0xc31: vc31(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vc2f(0xff)
    0xc32: vc32 = AND vc31(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vc2e
    0xc34: vc34 = ISZERO v4df
    0xc35: vc35 = ISZERO vc34
    0xc36: vc36 = OR vc35, vc32
    0xc38: SSTORE vc2c, vc36
    0xc39: vc39(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0xc5f: vc5f = MLOAD vc27(0x40)
    0xc60: vc60(0x1) = CONST 
    0xc62: vc62(0xa0) = CONST 
    0xc64: vc64(0x2) = CONST 
    0xc66: vc66(0x10000000000000000000000000000000000000000) = EXP vc64(0x2), vc62(0xa0)
    0xc67: vc67(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc66(0x10000000000000000000000000000000000000000), vc60(0x1)
    0xc6a: vc6a = AND v4da, vc67(0xffffffffffffffffffffffffffffffffffffffff)
    0xc6c: MSTORE vc5f, vc6a
    0xc6d: vc6d = ISZERO v4df
    0xc6e: vc6e = ISZERO vc6d
    0xc6f: vc6f(0x20) = CONST 
    0xc72: vc72 = ADD vc5f, vc6f(0x20)
    0xc73: MSTORE vc72, vc6e
    0xc74: vc74(0x40) = CONST 
    0xc78: vc78 = ADD vc74(0x40), vc5f
    0xc7a: vc7a = MLOAD vc74(0x40)
    0xc7d: vc7d = SUB vc78, vc7a
    0xc7f: LOG1 vc7a, vc7d, vc39(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0xc82: JUMP v4cc(0xf276)

    Begin block 0xf276
    prev=[0xc12], succ=[]
    =================================
    0xf277: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x4e4
    prev=[], succ=[0x4eb, 0x4ef]
    =================================
    0x4e5: v4e5 = CALLVALUE 
    0x4e6: v4e6 = ISZERO v4e5
    0x4e7: v4e7(0x4ef) = CONST 
    0x4ea: JUMPI v4e7(0x4ef), v4e6

    Begin block 0x4eb
    prev=[0x4e4], succ=[]
    =================================
    0x4eb: v4eb(0x0) = CONST 
    0x4ee: REVERT v4eb(0x0), v4eb(0x0)

    Begin block 0x4ef
    prev=[0x4e4], succ=[0xf297]
    =================================
    0x4f0: v4f0(0xf297) = CONST 
    0x4f3: v4f3(0x1) = CONST 
    0x4f5: v4f5(0xa0) = CONST 
    0x4f7: v4f7(0x2) = CONST 
    0x4f9: v4f9(0x10000000000000000000000000000000000000000) = EXP v4f7(0x2), v4f5(0xa0)
    0x4fa: v4fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f9(0x10000000000000000000000000000000000000000), v4f3(0x1)
    0x4fb: v4fb(0x4) = CONST 
    0x4fd: v4fd = CALLDATALOAD v4fb(0x4)
    0x4fe: v4fe = AND v4fd, v4fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ff: v4ff(0xc83) = CONST 
    0x502: CALLPRIVATE v4ff(0xc83), v4fe, v4f0(0xf297)

    Begin block 0xf297
    prev=[0x4ef], succ=[]
    =================================
    0xf298: STOP 

}

function 0x503(v503arg0) private {
    Begin block 0x503
    prev=[], succ=[0xf2b8]
    =================================
    0x504: v504(0xa) = CONST 
    0x506: v506 = SLOAD v504(0xa)
    0x507: v507(0x0) = CONST 
    0x509: v509 = SLOAD v507(0x0)
    0x50a: v50a = CALLVALUE 
    0x50d: v50d = MUL v506, v50a
    0x50f: v50f(0xf2b8) = CONST 
    0x513: v513(0x1) = CONST 
    0x515: v515(0xa0) = CONST 
    0x517: v517(0x2) = CONST 
    0x519: v519(0x10000000000000000000000000000000000000000) = EXP v517(0x2), v515(0xa0)
    0x51a: v51a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v519(0x10000000000000000000000000000000000000000), v513(0x1)
    0x51b: v51b = AND v51a(0xffffffffffffffffffffffffffffffffffffffff), v509
    0x51c: v51c = CALLER 
    0x51e: v51e(0xcda) = CONST 
    0x521: CALLPRIVATE v51e(0xcda), v50d, v51c, v51b, v50f(0xf2b8)

    Begin block 0xf2b8
    prev=[0x503], succ=[]
    =================================
    0xf2ba: RETURNPRIVATE v503arg0

}

function 0x54b(v54barg0) private {
    Begin block 0x54b
    prev=[], succ=[0x59b, 0xf2da]
    =================================
    0x54c: v54c(0x1) = CONST 
    0x54f: v54f = SLOAD v54c(0x1)
    0x550: v550(0x1) = CONST 
    0x553: v553(0x1) = CONST 
    0x555: v555 = AND v553(0x1), v54f
    0x556: v556 = ISZERO v555
    0x557: v557(0x100) = CONST 
    0x55a: v55a = MUL v557(0x100), v556
    0x55b: v55b = SUB v55a, v550(0x1)
    0x55c: v55c = AND v55b, v54f
    0x55d: v55d(0x2) = CONST 
    0x560: v560 = DIV v55c, v55d(0x2)
    0x562: v562(0x1f) = CONST 
    0x564: v564 = ADD v562(0x1f), v560
    0x565: v565(0x20) = CONST 
    0x569: v569 = DIV v564, v565(0x20)
    0x56a: v56a = MUL v569, v565(0x20)
    0x56b: v56b(0x20) = CONST 
    0x56d: v56d = ADD v56b(0x20), v56a
    0x56e: v56e(0x40) = CONST 
    0x570: v570 = MLOAD v56e(0x40)
    0x573: v573 = ADD v570, v56d
    0x574: v574(0x40) = CONST 
    0x576: MSTORE v574(0x40), v573
    0x57d: MSTORE v570, v560
    0x57e: v57e(0x20) = CONST 
    0x580: v580 = ADD v57e(0x20), v570
    0x583: v583 = SLOAD v54c(0x1)
    0x584: v584(0x1) = CONST 
    0x587: v587(0x1) = CONST 
    0x589: v589 = AND v587(0x1), v583
    0x58a: v58a = ISZERO v589
    0x58b: v58b(0x100) = CONST 
    0x58e: v58e = MUL v58b(0x100), v58a
    0x58f: v58f = SUB v58e, v584(0x1)
    0x590: v590 = AND v58f, v583
    0x591: v591(0x2) = CONST 
    0x594: v594 = DIV v590, v591(0x2)
    0x596: v596 = ISZERO v594
    0x597: v597(0xf2da) = CONST 
    0x59a: JUMPI v597(0xf2da), v596

    Begin block 0x59b
    prev=[0x54b], succ=[0x5a3, 0x5b60x54b]
    =================================
    0x59c: v59c(0x1f) = CONST 
    0x59e: v59e = LT v59c(0x1f), v594
    0x59f: v59f(0x5b6) = CONST 
    0x5a2: JUMPI v59f(0x5b6), v59e

    Begin block 0x5a3
    prev=[0x59b], succ=[0xf301]
    =================================
    0x5a3: v5a3(0x100) = CONST 
    0x5a8: v5a8 = SLOAD v54c(0x1)
    0x5a9: v5a9 = DIV v5a8, v5a3(0x100)
    0x5aa: v5aa = MUL v5a9, v5a3(0x100)
    0x5ac: MSTORE v580, v5aa
    0x5ae: v5ae(0x20) = CONST 
    0x5b0: v5b0 = ADD v5ae(0x20), v580
    0x5b2: v5b2(0xf301) = CONST 
    0x5b5: JUMP v5b2(0xf301)

    Begin block 0xf301
    prev=[0x5a3], succ=[]
    =================================
    0xf308: RETURNPRIVATE v54barg0, v570, v54barg0

    Begin block 0x5b60x54b
    prev=[0x59b], succ=[0x5c40x54b]
    =================================
    0x5b80x54b: v54b5b8 = ADD v580, v594
    0x5bb0x54b: v54b5bb(0x0) = CONST 
    0x5bd0x54b: MSTORE v54b5bb(0x0), v54c(0x1)
    0x5be0x54b: v54b5be(0x20) = CONST 
    0x5c00x54b: v54b5c0(0x0) = CONST 
    0x5c20x54b: v54b5c2 = SHA3 v54b5c0(0x0), v54b5be(0x20)
    0x32560x54b: v54b3256(0x5c4) = CONST 
    0x32760x54b: JUMP v54b3256(0x5c4)

    Begin block 0x5c40x54b
    prev=[0x5c40x54b, 0x5b60x54b], succ=[0x5c40x54b, 0x5d80x54b]
    =================================
    0x5c40x54b_0x0: v5c454b_0 = PHI v580, v54b5d0
    0x5c40x54b_0x1: v5c454b_1 = PHI v54b5c2, v54b5cc
    0x5c60x54b: v54b5c6 = SLOAD v5c454b_1
    0x5c80x54b: MSTORE v5c454b_0, v54b5c6
    0x5ca0x54b: v54b5ca(0x1) = CONST 
    0x5cc0x54b: v54b5cc = ADD v54b5ca(0x1), v5c454b_1
    0x5ce0x54b: v54b5ce(0x20) = CONST 
    0x5d00x54b: v54b5d0 = ADD v54b5ce(0x20), v5c454b_0
    0x5d30x54b: v54b5d3 = GT v54b5b8, v54b5d0
    0x5d40x54b: v54b5d4(0x5c4) = CONST 
    0x5d70x54b: JUMPI v54b5d4(0x5c4), v54b5d3

    Begin block 0x5d80x54b
    prev=[0x5c40x54b], succ=[0xf3e10x54b]
    =================================
    0x5da0x54b: v54b5da = SUB v54b5d0, v54b5b8
    0x5db0x54b: v54b5db(0x1f) = CONST 
    0x5dd0x54b: v54b5dd = AND v54b5db(0x1f), v54b5da
    0x5df0x54b: v54b5df = ADD v54b5b8, v54b5dd
    0x3c560x54b: v54b3c56(0xf3e1) = CONST 
    0x3c760x54b: JUMP v54b3c56(0xf3e1)

    Begin block 0xf3e10x54b
    prev=[0x5d80x54b], succ=[]
    =================================
    0xf3e80x54b: RETURNPRIVATE v54barg0, v570, v54barg0

    Begin block 0xf2da
    prev=[0x54b], succ=[]
    =================================
    0xf2e1: RETURNPRIVATE v54barg0, v570, v54barg0

}

function 0x5e9(v5e9arg0, v5e9arg1, v5e9arg2) private {
    Begin block 0x5e9
    prev=[], succ=[]
    =================================
    0x5ea: v5ea(0x1) = CONST 
    0x5ec: v5ec(0xa0) = CONST 
    0x5ee: v5ee(0x2) = CONST 
    0x5f0: v5f0(0x10000000000000000000000000000000000000000) = EXP v5ee(0x2), v5ec(0xa0)
    0x5f1: v5f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f0(0x10000000000000000000000000000000000000000), v5ea(0x1)
    0x5f2: v5f2 = CALLER 
    0x5f4: v5f4 = AND v5f1(0xffffffffffffffffffffffffffffffffffffffff), v5f2
    0x5f5: v5f5(0x0) = CONST 
    0x5f9: MSTORE v5f5(0x0), v5f4
    0x5fa: v5fa(0x6) = CONST 
    0x5fc: v5fc(0x20) = CONST 
    0x600: MSTORE v5fc(0x20), v5fa(0x6)
    0x601: v601(0x40) = CONST 
    0x605: v605 = SHA3 v5f5(0x0), v601(0x40)
    0x608: v608 = AND v5e9arg1, v5f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x60a: MSTORE v5f5(0x0), v608
    0x60d: MSTORE v5fc(0x20), v605
    0x60e: v60e = SHA3 v5f5(0x0), v601(0x40)
    0x611: SSTORE v60e, v5e9arg0
    0x612: v612(0x1) = CONST 
    0x618: RETURNPRIVATE v5e9arg2, v612(0x1)

}

function 0x91e(v91earg0) private {
    Begin block 0x91e
    prev=[], succ=[0x96e, 0xf328]
    =================================
    0x91f: v91f(0x2) = CONST 
    0x922: v922 = SLOAD v91f(0x2)
    0x923: v923(0x1) = CONST 
    0x926: v926(0x1) = CONST 
    0x928: v928 = AND v926(0x1), v922
    0x929: v929 = ISZERO v928
    0x92a: v92a(0x100) = CONST 
    0x92d: v92d = MUL v92a(0x100), v929
    0x92e: v92e = SUB v92d, v923(0x1)
    0x92f: v92f = AND v92e, v922
    0x930: v930(0x2) = CONST 
    0x933: v933 = DIV v92f, v930(0x2)
    0x935: v935(0x1f) = CONST 
    0x937: v937 = ADD v935(0x1f), v933
    0x938: v938(0x20) = CONST 
    0x93c: v93c = DIV v937, v938(0x20)
    0x93d: v93d = MUL v93c, v938(0x20)
    0x93e: v93e(0x20) = CONST 
    0x940: v940 = ADD v93e(0x20), v93d
    0x941: v941(0x40) = CONST 
    0x943: v943 = MLOAD v941(0x40)
    0x946: v946 = ADD v943, v940
    0x947: v947(0x40) = CONST 
    0x949: MSTORE v947(0x40), v946
    0x950: MSTORE v943, v933
    0x951: v951(0x20) = CONST 
    0x953: v953 = ADD v951(0x20), v943
    0x956: v956 = SLOAD v91f(0x2)
    0x957: v957(0x1) = CONST 
    0x95a: v95a(0x1) = CONST 
    0x95c: v95c = AND v95a(0x1), v956
    0x95d: v95d = ISZERO v95c
    0x95e: v95e(0x100) = CONST 
    0x961: v961 = MUL v95e(0x100), v95d
    0x962: v962 = SUB v961, v957(0x1)
    0x963: v963 = AND v962, v956
    0x964: v964(0x2) = CONST 
    0x967: v967 = DIV v963, v964(0x2)
    0x969: v969 = ISZERO v967
    0x96a: v96a(0xf328) = CONST 
    0x96d: JUMPI v96a(0xf328), v969

    Begin block 0x96e
    prev=[0x91e], succ=[0x976, 0x5b60x91e]
    =================================
    0x96f: v96f(0x1f) = CONST 
    0x971: v971 = LT v96f(0x1f), v967
    0x972: v972(0x5b6) = CONST 
    0x975: JUMPI v972(0x5b6), v971

    Begin block 0x976
    prev=[0x96e], succ=[0xf34f]
    =================================
    0x976: v976(0x100) = CONST 
    0x97b: v97b = SLOAD v91f(0x2)
    0x97c: v97c = DIV v97b, v976(0x100)
    0x97d: v97d = MUL v97c, v976(0x100)
    0x97f: MSTORE v953, v97d
    0x981: v981(0x20) = CONST 
    0x983: v983 = ADD v981(0x20), v953
    0x985: v985(0xf34f) = CONST 
    0x988: JUMP v985(0xf34f)

    Begin block 0xf34f
    prev=[0x976], succ=[]
    =================================
    0xf356: RETURNPRIVATE v91earg0, v943, v91earg0

    Begin block 0x5b60x91e
    prev=[0x96e], succ=[0x5c40x91e]
    =================================
    0x5b80x91e: v91e5b8 = ADD v953, v967
    0x5bb0x91e: v91e5bb(0x0) = CONST 
    0x5bd0x91e: MSTORE v91e5bb(0x0), v91f(0x2)
    0x5be0x91e: v91e5be(0x20) = CONST 
    0x5c00x91e: v91e5c0(0x0) = CONST 
    0x5c20x91e: v91e5c2 = SHA3 v91e5c0(0x0), v91e5be(0x20)
    0x32560x91e: v91e3256(0x5c4) = CONST 
    0x32760x91e: JUMP v91e3256(0x5c4)

    Begin block 0x5c40x91e
    prev=[0x5c40x91e, 0x5b60x91e], succ=[0x5d80x91e, 0x5c40x91e]
    =================================
    0x5c40x91e_0x0: v5c491e_0 = PHI v953, v91e5d0
    0x5c40x91e_0x1: v5c491e_1 = PHI v91e5c2, v91e5cc
    0x5c60x91e: v91e5c6 = SLOAD v5c491e_1
    0x5c80x91e: MSTORE v5c491e_0, v91e5c6
    0x5ca0x91e: v91e5ca(0x1) = CONST 
    0x5cc0x91e: v91e5cc = ADD v91e5ca(0x1), v5c491e_1
    0x5ce0x91e: v91e5ce(0x20) = CONST 
    0x5d00x91e: v91e5d0 = ADD v91e5ce(0x20), v5c491e_0
    0x5d30x91e: v91e5d3 = GT v91e5b8, v91e5d0
    0x5d40x91e: v91e5d4(0x5c4) = CONST 
    0x5d70x91e: JUMPI v91e5d4(0x5c4), v91e5d3

    Begin block 0x5d80x91e
    prev=[0x5c40x91e], succ=[0xf3e10x91e]
    =================================
    0x5da0x91e: v91e5da = SUB v91e5d0, v91e5b8
    0x5db0x91e: v91e5db(0x1f) = CONST 
    0x5dd0x91e: v91e5dd = AND v91e5db(0x1f), v91e5da
    0x5df0x91e: v91e5df = ADD v91e5b8, v91e5dd
    0x3c560x91e: v91e3c56(0xf3e1) = CONST 
    0x3c760x91e: JUMP v91e3c56(0xf3e1)

    Begin block 0xf3e10x91e
    prev=[0x5d80x91e], succ=[]
    =================================
    0xf3e80x91e: RETURNPRIVATE v91earg0, v943, v91earg0

    Begin block 0xf328
    prev=[0x91e], succ=[]
    =================================
    0xf32f: RETURNPRIVATE v91earg0, v943, v91earg0

}

function 0x989(v989arg0, v989arg1, v989arg2) private {
    Begin block 0x989
    prev=[], succ=[0x994]
    =================================
    0x98a: v98a(0x994) = CONST 
    0x98d: v98d = CALLER 
    0x990: v990(0xcda) = CONST 
    0x993: CALLPRIVATE v990(0xcda), v989arg0, v989arg1, v98d, v98a(0x994)

    Begin block 0x994
    prev=[0x989], succ=[]
    =================================
    0x997: RETURNPRIVATE v989arg2

}

function 0x9d6(v9d6arg0, v9d6arg1, v9d6arg2, v9d6arg3) private {
    Begin block 0x9d6
    prev=[], succ=[0x9e3]
    =================================
    0x9d7: v9d7(0x0) = CONST 
    0x9da: v9da(0x9e3) = CONST 
    0x9df: v9df(0x5e9) = CONST 
    0x9e2: v9e2_0 = CALLPRIVATE v9df(0x5e9), v9d6arg1, v9d6arg2, v9da(0x9e3)

    Begin block 0x9e3
    prev=[0x9d6], succ=[0x9e9, 0xf376]
    =================================
    0x9e4: v9e4 = ISZERO v9e2_0
    0x9e5: v9e5(0xf376) = CONST 
    0x9e8: JUMPI v9e5(0xf376), v9e4

    Begin block 0x9e9
    prev=[0x9e3], succ=[0xa81]
    =================================
    0x9ea: v9ea(0x1) = CONST 
    0x9ec: v9ec(0xa0) = CONST 
    0x9ee: v9ee(0x2) = CONST 
    0x9f0: v9f0(0x10000000000000000000000000000000000000000) = EXP v9ee(0x2), v9ec(0xa0)
    0x9f1: v9f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f0(0x10000000000000000000000000000000000000000), v9ea(0x1)
    0x9f2: v9f2 = AND v9f1(0xffffffffffffffffffffffffffffffffffffffff), v9d6arg2
    0x9f3: v9f3(0x8f4ffcb1) = CONST 
    0x9f8: v9f8 = CALLER 
    0x9fa: v9fa = ADDRESS 
    0x9fc: v9fc(0x40) = CONST 
    0x9fe: v9fe = MLOAD v9fc(0x40)
    0xa00: va00(0xffffffff) = CONST 
    0xa05: va05(0x8f4ffcb1) = AND va00(0xffffffff), v9f3(0x8f4ffcb1)
    0xa06: va06(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xa24: va24(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL va06(0x100000000000000000000000000000000000000000000000000000000), va05(0x8f4ffcb1)
    0xa26: MSTORE v9fe, va24(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0xa27: va27(0x4) = CONST 
    0xa29: va29 = ADD va27(0x4), v9fe
    0xa2c: va2c(0x1) = CONST 
    0xa2e: va2e(0xa0) = CONST 
    0xa30: va30(0x2) = CONST 
    0xa32: va32(0x10000000000000000000000000000000000000000) = EXP va30(0x2), va2e(0xa0)
    0xa33: va33(0xffffffffffffffffffffffffffffffffffffffff) = SUB va32(0x10000000000000000000000000000000000000000), va2c(0x1)
    0xa34: va34 = AND va33(0xffffffffffffffffffffffffffffffffffffffff), v9f8
    0xa35: va35(0x1) = CONST 
    0xa37: va37(0xa0) = CONST 
    0xa39: va39(0x2) = CONST 
    0xa3b: va3b(0x10000000000000000000000000000000000000000) = EXP va39(0x2), va37(0xa0)
    0xa3c: va3c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va3b(0x10000000000000000000000000000000000000000), va35(0x1)
    0xa3d: va3d = AND va3c(0xffffffffffffffffffffffffffffffffffffffff), va34
    0xa3f: MSTORE va29, va3d
    0xa40: va40(0x20) = CONST 
    0xa42: va42 = ADD va40(0x20), va29
    0xa45: MSTORE va42, v9d6arg1
    0xa46: va46(0x20) = CONST 
    0xa48: va48 = ADD va46(0x20), va42
    0xa4a: va4a(0x1) = CONST 
    0xa4c: va4c(0xa0) = CONST 
    0xa4e: va4e(0x2) = CONST 
    0xa50: va50(0x10000000000000000000000000000000000000000) = EXP va4e(0x2), va4c(0xa0)
    0xa51: va51(0xffffffffffffffffffffffffffffffffffffffff) = SUB va50(0x10000000000000000000000000000000000000000), va4a(0x1)
    0xa52: va52 = AND va51(0xffffffffffffffffffffffffffffffffffffffff), v9fa
    0xa53: va53(0x1) = CONST 
    0xa55: va55(0xa0) = CONST 
    0xa57: va57(0x2) = CONST 
    0xa59: va59(0x10000000000000000000000000000000000000000) = EXP va57(0x2), va55(0xa0)
    0xa5a: va5a(0xffffffffffffffffffffffffffffffffffffffff) = SUB va59(0x10000000000000000000000000000000000000000), va53(0x1)
    0xa5b: va5b = AND va5a(0xffffffffffffffffffffffffffffffffffffffff), va52
    0xa5d: MSTORE va48, va5b
    0xa5e: va5e(0x20) = CONST 
    0xa60: va60 = ADD va5e(0x20), va48
    0xa62: va62(0x20) = CONST 
    0xa64: va64 = ADD va62(0x20), va60
    0xa67: va67 = SUB va64, va29
    0xa69: MSTORE va60, va67
    0xa6d: va6d = MLOAD v9d6arg0
    0xa6f: MSTORE va64, va6d
    0xa70: va70(0x20) = CONST 
    0xa72: va72 = ADD va70(0x20), va64
    0xa76: va76 = MLOAD v9d6arg0
    0xa78: va78(0x20) = CONST 
    0xa7a: va7a = ADD va78(0x20), v9d6arg0
    0xa7f: va7f(0x0) = CONST 
    0x4656: v4656(0xa81) = CONST 
    0x4676: JUMP v4656(0xa81)

    Begin block 0xa81
    prev=[0x9e9, 0xa8a], succ=[0xa8a, 0xa99]
    =================================
    0xa81_0x0: va81_0 = PHI va7f(0x0), va94
    0xa84: va84 = LT va81_0, va76
    0xa85: va85 = ISZERO va84
    0xa86: va86(0xa99) = CONST 
    0xa89: JUMPI va86(0xa99), va85

    Begin block 0xa8a
    prev=[0xa81], succ=[0xa81]
    =================================
    0xa8a_0x0: va8a_0 = PHI va7f(0x0), va94
    0xa8c: va8c = ADD va7a, va8a_0
    0xa8d: va8d = MLOAD va8c
    0xa90: va90 = ADD va8a_0, va72
    0xa91: MSTORE va90, va8d
    0xa92: va92(0x20) = CONST 
    0xa94: va94 = ADD va92(0x20), va8a_0
    0xa95: va95(0xa81) = CONST 
    0xa98: JUMP va95(0xa81)

    Begin block 0xa99
    prev=[0xa81], succ=[0xaad, 0xac6]
    =================================
    0xaa2: vaa2 = ADD va76, va72
    0xaa4: vaa4(0x1f) = CONST 
    0xaa6: vaa6 = AND vaa4(0x1f), va76
    0xaa8: vaa8 = ISZERO vaa6
    0xaa9: vaa9(0xac6) = CONST 
    0xaac: JUMPI vaa9(0xac6), vaa8

    Begin block 0xaad
    prev=[0xa99], succ=[0xac6]
    =================================
    0xaaf: vaaf = SUB vaa2, vaa6
    0xab1: vab1 = MLOAD vaaf
    0xab2: vab2(0x1) = CONST 
    0xab5: vab5(0x20) = CONST 
    0xab7: vab7 = SUB vab5(0x20), vaa6
    0xab8: vab8(0x100) = CONST 
    0xabb: vabb = EXP vab8(0x100), vab7
    0xabc: vabc = SUB vabb, vab2(0x1)
    0xabd: vabd = NOT vabc
    0xabe: vabe = AND vabd, vab1
    0xac0: MSTORE vaaf, vabe
    0xac1: vac1(0x20) = CONST 
    0xac3: vac3 = ADD vac1(0x20), vaaf
    0x5056: v5056(0xac6) = CONST 
    0x5076: JUMP v5056(0xac6)

    Begin block 0xac6
    prev=[0xa99, 0xaad], succ=[0xae3, 0xae7]
    =================================
    0xac6_0x1: vac6_1 = PHI vaa2, vac3
    0xacf: vacf(0x0) = CONST 
    0xad1: vad1(0x40) = CONST 
    0xad3: vad3 = MLOAD vad1(0x40)
    0xad6: vad6 = SUB vac6_1, vad3
    0xad8: vad8(0x0) = CONST 
    0xadc: vadc = EXTCODESIZE v9f2
    0xadd: vadd = ISZERO vadc
    0xade: vade = ISZERO vadd
    0xadf: vadf(0xae7) = CONST 
    0xae2: JUMPI vadf(0xae7), vade

    Begin block 0xae3
    prev=[0xac6], succ=[]
    =================================
    0xae3: vae3(0x0) = CONST 
    0xae6: REVERT vae3(0x0), vae3(0x0)

    Begin block 0xae7
    prev=[0xac6], succ=[0xaf4, 0xaf8]
    =================================
    0xae8: vae8(0x2c6) = CONST 
    0xaeb: vaeb = GAS 
    0xaec: vaec = SUB vaeb, vae8(0x2c6)
    0xaed: vaed = CALL vaec, v9f2, vad8(0x0), vad3, vad6, vad3, vacf(0x0)
    0xaee: vaee = ISZERO vaed
    0xaef: vaef = ISZERO vaee
    0xaf0: vaf0(0xaf8) = CONST 
    0xaf3: JUMPI vaf0(0xaf8), vaef

    Begin block 0xaf4
    prev=[0xae7], succ=[]
    =================================
    0xaf4: vaf4(0x0) = CONST 
    0xaf7: REVERT vaf4(0x0), vaf4(0x0)

    Begin block 0xaf8
    prev=[0xae7], succ=[0xf408]
    =================================
    0xafc: vafc(0x1) = CONST 
    0x5a56: v5a56(0xf408) = CONST 
    0x5a76: JUMP v5a56(0xf408)

    Begin block 0xf408
    prev=[0xaf8], succ=[]
    =================================
    0xf40f: RETURNPRIVATE v9d6arg3, vafc(0x1)

    Begin block 0xf376
    prev=[0x9e3], succ=[]
    =================================
    0xf37d: RETURNPRIVATE v9d6arg3, v9d7(0x0)

}

function 0xb25(vb25arg0) private {
    Begin block 0xb25
    prev=[], succ=[0xb3c, 0xb40]
    =================================
    0xb26: vb26(0x0) = CONST 
    0xb28: vb28 = SLOAD vb26(0x0)
    0xb29: vb29 = CALLER 
    0xb2a: vb2a(0x1) = CONST 
    0xb2c: vb2c(0xa0) = CONST 
    0xb2e: vb2e(0x2) = CONST 
    0xb30: vb30(0x10000000000000000000000000000000000000000) = EXP vb2e(0x2), vb2c(0xa0)
    0xb31: vb31(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb30(0x10000000000000000000000000000000000000000), vb2a(0x1)
    0xb34: vb34 = AND vb31(0xffffffffffffffffffffffffffffffffffffffff), vb29
    0xb36: vb36 = AND vb28, vb31(0xffffffffffffffffffffffffffffffffffffffff)
    0xb37: vb37 = EQ vb36, vb34
    0xb38: vb38(0xb40) = CONST 
    0xb3b: JUMPI vb38(0xb40), vb37

    Begin block 0xb3c
    prev=[0xb25], succ=[]
    =================================
    0xb3c: vb3c(0x0) = CONST 
    0xb3f: REVERT vb3c(0x0), vb3c(0x0)

    Begin block 0xb40
    prev=[0xb25], succ=[0xb75, 0xb79]
    =================================
    0xb41: vb41(0x0) = CONST 
    0xb43: vb43 = SLOAD vb41(0x0)
    0xb44: vb44(0x1) = CONST 
    0xb46: vb46(0xa0) = CONST 
    0xb48: vb48(0x2) = CONST 
    0xb4a: vb4a(0x10000000000000000000000000000000000000000) = EXP vb48(0x2), vb46(0xa0)
    0xb4b: vb4b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb4a(0x10000000000000000000000000000000000000000), vb44(0x1)
    0xb4e: vb4e = AND vb4b(0xffffffffffffffffffffffffffffffffffffffff), vb43
    0xb50: vb50 = ADDRESS 
    0xb51: vb51 = AND vb50, vb4b(0xffffffffffffffffffffffffffffffffffffffff)
    0xb52: vb52 = BALANCE vb51
    0xb54: vb54 = ISZERO vb52
    0xb55: vb55(0x8fc) = CONST 
    0xb58: vb58 = MUL vb55(0x8fc), vb54
    0xb5a: vb5a(0x40) = CONST 
    0xb5c: vb5c = MLOAD vb5a(0x40)
    0xb5d: vb5d(0x0) = CONST 
    0xb5f: vb5f(0x40) = CONST 
    0xb61: vb61 = MLOAD vb5f(0x40)
    0xb64: vb64 = SUB vb5c, vb61
    0xb69: vb69 = CALL vb58, vb4e, vb52, vb61, vb64, vb61, vb5d(0x0)
    0xb6f: vb6f = ISZERO vb69
    0xb70: vb70 = ISZERO vb6f
    0xb71: vb71(0xb79) = CONST 
    0xb74: JUMPI vb71(0xb79), vb70

    Begin block 0xb75
    prev=[0xb40], succ=[]
    =================================
    0xb75: vb75(0x0) = CONST 
    0xb78: REVERT vb75(0x0), vb75(0x0)

    Begin block 0xb79
    prev=[0xb40], succ=[]
    =================================
    0xb7a: RETURNPRIVATE vb25arg0

}

function 0xb7b(vb7barg0, vb7barg1) private {
    Begin block 0xb7b
    prev=[], succ=[0xb87, 0xb88]
    =================================
    0xb7c: vb7c(0x9) = CONST 
    0xb7e: vb7e = SLOAD vb7c(0x9)
    0xb81: vb81 = ISZERO vb7e
    0xb82: vb82 = ISZERO vb81
    0xb83: vb83(0xb88) = CONST 
    0xb86: JUMPI vb83(0xb88), vb82

    Begin block 0xb87
    prev=[0xb7b], succ=[]
    =================================
    0xb87: THROW 

    Begin block 0xb88
    prev=[0xb7b], succ=[0xb9b, 0xb9f]
    =================================
    0xb89: vb89 = DIV vb7barg0, vb7e
    0xb8a: vb8a(0x1) = CONST 
    0xb8c: vb8c(0xa0) = CONST 
    0xb8e: vb8e(0x2) = CONST 
    0xb90: vb90(0x10000000000000000000000000000000000000000) = EXP vb8e(0x2), vb8c(0xa0)
    0xb91: vb91(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb90(0x10000000000000000000000000000000000000000), vb8a(0x1)
    0xb92: vb92 = ADDRESS 
    0xb93: vb93 = AND vb92, vb91(0xffffffffffffffffffffffffffffffffffffffff)
    0xb94: vb94 = BALANCE vb93
    0xb95: vb95 = LT vb94, vb89
    0xb96: vb96 = ISZERO vb95
    0xb97: vb97(0xb9f) = CONST 
    0xb9a: JUMPI vb97(0xb9f), vb96

    Begin block 0xb9b
    prev=[0xb88], succ=[]
    =================================
    0xb9b: vb9b(0x0) = CONST 
    0xb9e: REVERT vb9b(0x0), vb9b(0x0)

    Begin block 0xb9f
    prev=[0xb88], succ=[0xbb7]
    =================================
    0xba0: vba0(0x0) = CONST 
    0xba2: vba2 = SLOAD vba0(0x0)
    0xba3: vba3(0xbb7) = CONST 
    0xba7: vba7 = CALLER 
    0xba9: vba9(0x1) = CONST 
    0xbab: vbab(0xa0) = CONST 
    0xbad: vbad(0x2) = CONST 
    0xbaf: vbaf(0x10000000000000000000000000000000000000000) = EXP vbad(0x2), vbab(0xa0)
    0xbb0: vbb0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbaf(0x10000000000000000000000000000000000000000), vba9(0x1)
    0xbb1: vbb1 = AND vbb0(0xffffffffffffffffffffffffffffffffffffffff), vba2
    0xbb3: vbb3(0xcda) = CONST 
    0xbb6: CALLPRIVATE vbb3(0xcda), vb7barg0, vbb1, vba7, vba3(0xbb7)

    Begin block 0xbb7
    prev=[0xb9f], succ=[0xbd0, 0xbd1]
    =================================
    0xbb8: vbb8 = CALLER 
    0xbb9: vbb9(0x1) = CONST 
    0xbbb: vbbb(0xa0) = CONST 
    0xbbd: vbbd(0x2) = CONST 
    0xbbf: vbbf(0x10000000000000000000000000000000000000000) = EXP vbbd(0x2), vbbb(0xa0)
    0xbc0: vbc0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbbf(0x10000000000000000000000000000000000000000), vbb9(0x1)
    0xbc1: vbc1 = AND vbc0(0xffffffffffffffffffffffffffffffffffffffff), vbb8
    0xbc2: vbc2(0x8fc) = CONST 
    0xbc5: vbc5(0x9) = CONST 
    0xbc7: vbc7 = SLOAD vbc5(0x9)
    0xbca: vbca = ISZERO vbc7
    0xbcb: vbcb = ISZERO vbca
    0xbcc: vbcc(0xbd1) = CONST 
    0xbcf: JUMPI vbcc(0xbd1), vbcb

    Begin block 0xbd0
    prev=[0xbb7], succ=[]
    =================================
    0xbd0: THROW 

    Begin block 0xbd1
    prev=[0xbb7], succ=[0xbf3, 0xf39d]
    =================================
    0xbd2: vbd2 = DIV vb7barg0, vbc7
    0xbd5: vbd5 = ISZERO vbd2
    0xbd6: vbd6 = MUL vbd5, vbc2(0x8fc)
    0xbd8: vbd8(0x40) = CONST 
    0xbda: vbda = MLOAD vbd8(0x40)
    0xbdb: vbdb(0x0) = CONST 
    0xbdd: vbdd(0x40) = CONST 
    0xbdf: vbdf = MLOAD vbdd(0x40)
    0xbe2: vbe2 = SUB vbda, vbdf
    0xbe7: vbe7 = CALL vbd6, vbc1, vbd2, vbdf, vbe2, vbdf, vbdb(0x0)
    0xbed: vbed = ISZERO vbe7
    0xbee: vbee = ISZERO vbed
    0xbef: vbef(0xf39d) = CONST 
    0xbf2: JUMPI vbef(0xf39d), vbee

    Begin block 0xbf3
    prev=[0xbd1], succ=[]
    =================================
    0xbf3: vbf3(0x0) = CONST 
    0xbf6: REVERT vbf3(0x0), vbf3(0x0)

    Begin block 0xf39d
    prev=[0xbd1], succ=[]
    =================================
    0xf39f: RETURNPRIVATE vb7barg1

}

function 0xc83(vc83arg0, vc83arg1) private {
    Begin block 0xc83
    prev=[], succ=[0xc9a, 0xc9e]
    =================================
    0xc84: vc84(0x0) = CONST 
    0xc86: vc86 = SLOAD vc84(0x0)
    0xc87: vc87 = CALLER 
    0xc88: vc88(0x1) = CONST 
    0xc8a: vc8a(0xa0) = CONST 
    0xc8c: vc8c(0x2) = CONST 
    0xc8e: vc8e(0x10000000000000000000000000000000000000000) = EXP vc8c(0x2), vc8a(0xa0)
    0xc8f: vc8f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc8e(0x10000000000000000000000000000000000000000), vc88(0x1)
    0xc92: vc92 = AND vc8f(0xffffffffffffffffffffffffffffffffffffffff), vc87
    0xc94: vc94 = AND vc86, vc8f(0xffffffffffffffffffffffffffffffffffffffff)
    0xc95: vc95 = EQ vc94, vc92
    0xc96: vc96(0xc9e) = CONST 
    0xc99: JUMPI vc96(0xc9e), vc95

    Begin block 0xc9a
    prev=[0xc83], succ=[]
    =================================
    0xc9a: vc9a(0x0) = CONST 
    0xc9d: REVERT vc9a(0x0), vc9a(0x0)

    Begin block 0xc9e
    prev=[0xc83], succ=[0xcae, 0xf3bf]
    =================================
    0xc9f: vc9f(0x1) = CONST 
    0xca1: vca1(0xa0) = CONST 
    0xca3: vca3(0x2) = CONST 
    0xca5: vca5(0x10000000000000000000000000000000000000000) = EXP vca3(0x2), vca1(0xa0)
    0xca6: vca6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca5(0x10000000000000000000000000000000000000000), vc9f(0x1)
    0xca8: vca8 = AND vc83arg0, vca6(0xffffffffffffffffffffffffffffffffffffffff)
    0xca9: vca9 = ISZERO vca8
    0xcaa: vcaa(0xf3bf) = CONST 
    0xcad: JUMPI vcaa(0xf3bf), vca9

    Begin block 0xcae
    prev=[0xc9e], succ=[]
    =================================
    0xcae: vcae(0x0) = CONST 
    0xcb1: vcb1 = SLOAD vcae(0x0)
    0xcb2: vcb2(0x1) = CONST 
    0xcb4: vcb4(0xa0) = CONST 
    0xcb6: vcb6(0x2) = CONST 
    0xcb8: vcb8(0x10000000000000000000000000000000000000000) = EXP vcb6(0x2), vcb4(0xa0)
    0xcb9: vcb9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcb8(0x10000000000000000000000000000000000000000), vcb2(0x1)
    0xcbb: vcbb = AND vc83arg0, vcb9(0xffffffffffffffffffffffffffffffffffffffff)
    0xcbc: vcbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd1: vcd1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vcbc(0xffffffffffffffffffffffffffffffffffffffff)
    0xcd4: vcd4 = AND vcb1, vcd1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xcd5: vcd5 = OR vcd4, vcbb
    0xcd7: SSTORE vcae(0x0), vcd5
    0xcd9: RETURNPRIVATE vc83arg1

    Begin block 0xf3bf
    prev=[0xc9e], succ=[]
    =================================
    0xf3c1: RETURNPRIVATE vc83arg1

}

function 0xcda(vcdaarg0, vcdaarg1, vcdaarg2, vcdaarg3) private {
    Begin block 0xcda
    prev=[], succ=[0xced, 0xcf1]
    =================================
    0xcdb: vcdb(0x0) = CONST 
    0xcdd: vcdd(0x1) = CONST 
    0xcdf: vcdf(0xa0) = CONST 
    0xce1: vce1(0x2) = CONST 
    0xce3: vce3(0x10000000000000000000000000000000000000000) = EXP vce1(0x2), vcdf(0xa0)
    0xce4: vce4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vce3(0x10000000000000000000000000000000000000000), vcdd(0x1)
    0xce6: vce6 = AND vcdaarg1, vce4(0xffffffffffffffffffffffffffffffffffffffff)
    0xce7: vce7 = ISZERO vce6
    0xce8: vce8 = ISZERO vce7
    0xce9: vce9(0xcf1) = CONST 
    0xcec: JUMPI vce9(0xcf1), vce8

    Begin block 0xced
    prev=[0xcda], succ=[]
    =================================
    0xced: vced(0x0) = CONST 
    0xcf0: REVERT vced(0x0), vced(0x0)

    Begin block 0xcf1
    prev=[0xcda], succ=[0xd13, 0xd17]
    =================================
    0xcf2: vcf2(0x1) = CONST 
    0xcf4: vcf4(0xa0) = CONST 
    0xcf6: vcf6(0x2) = CONST 
    0xcf8: vcf8(0x10000000000000000000000000000000000000000) = EXP vcf6(0x2), vcf4(0xa0)
    0xcf9: vcf9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcf8(0x10000000000000000000000000000000000000000), vcf2(0x1)
    0xcfb: vcfb = AND vcdaarg2, vcf9(0xffffffffffffffffffffffffffffffffffffffff)
    0xcfc: vcfc(0x0) = CONST 
    0xd00: MSTORE vcfc(0x0), vcfb
    0xd01: vd01(0x5) = CONST 
    0xd03: vd03(0x20) = CONST 
    0xd05: MSTORE vd03(0x20), vd01(0x5)
    0xd06: vd06(0x40) = CONST 
    0xd09: vd09 = SHA3 vcfc(0x0), vd06(0x40)
    0xd0a: vd0a = SLOAD vd09
    0xd0d: vd0d = LT vd0a, vcdaarg0
    0xd0e: vd0e = ISZERO vd0d
    0xd0f: vd0f(0xd17) = CONST 
    0xd12: JUMPI vd0f(0xd17), vd0e

    Begin block 0xd13
    prev=[0xcf1], succ=[]
    =================================
    0xd13: vd13(0x0) = CONST 
    0xd16: REVERT vd13(0x0), vd13(0x0)

    Begin block 0xd17
    prev=[0xcf1], succ=[0xd39, 0xd3d]
    =================================
    0xd18: vd18(0x1) = CONST 
    0xd1a: vd1a(0xa0) = CONST 
    0xd1c: vd1c(0x2) = CONST 
    0xd1e: vd1e(0x10000000000000000000000000000000000000000) = EXP vd1c(0x2), vd1a(0xa0)
    0xd1f: vd1f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd1e(0x10000000000000000000000000000000000000000), vd18(0x1)
    0xd21: vd21 = AND vcdaarg1, vd1f(0xffffffffffffffffffffffffffffffffffffffff)
    0xd22: vd22(0x0) = CONST 
    0xd26: MSTORE vd22(0x0), vd21
    0xd27: vd27(0x5) = CONST 
    0xd29: vd29(0x20) = CONST 
    0xd2b: MSTORE vd29(0x20), vd27(0x5)
    0xd2c: vd2c(0x40) = CONST 
    0xd2f: vd2f = SHA3 vd22(0x0), vd2c(0x40)
    0xd30: vd30 = SLOAD vd2f
    0xd33: vd33 = ADD vd30, vcdaarg0
    0xd34: vd34 = GT vd33, vd30
    0xd35: vd35(0xd3d) = CONST 
    0xd38: JUMPI vd35(0xd3d), vd34

    Begin block 0xd39
    prev=[0xd17], succ=[]
    =================================
    0xd39: vd39(0x0) = CONST 
    0xd3c: REVERT vd39(0x0), vd39(0x0)

    Begin block 0xd3d
    prev=[0xd17], succ=[0xd5f, 0xd63]
    =================================
    0xd3e: vd3e(0x1) = CONST 
    0xd40: vd40(0xa0) = CONST 
    0xd42: vd42(0x2) = CONST 
    0xd44: vd44(0x10000000000000000000000000000000000000000) = EXP vd42(0x2), vd40(0xa0)
    0xd45: vd45(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd44(0x10000000000000000000000000000000000000000), vd3e(0x1)
    0xd47: vd47 = AND vcdaarg2, vd45(0xffffffffffffffffffffffffffffffffffffffff)
    0xd48: vd48(0x0) = CONST 
    0xd4c: MSTORE vd48(0x0), vd47
    0xd4d: vd4d(0xb) = CONST 
    0xd4f: vd4f(0x20) = CONST 
    0xd51: MSTORE vd4f(0x20), vd4d(0xb)
    0xd52: vd52(0x40) = CONST 
    0xd55: vd55 = SHA3 vd48(0x0), vd52(0x40)
    0xd56: vd56 = SLOAD vd55
    0xd57: vd57(0xff) = CONST 
    0xd59: vd59 = AND vd57(0xff), vd56
    0xd5a: vd5a = ISZERO vd59
    0xd5b: vd5b(0xd63) = CONST 
    0xd5e: JUMPI vd5b(0xd63), vd5a

    Begin block 0xd5f
    prev=[0xd3d], succ=[]
    =================================
    0xd5f: vd5f(0x0) = CONST 
    0xd62: REVERT vd5f(0x0), vd5f(0x0)

    Begin block 0xd63
    prev=[0xd3d], succ=[0xd85, 0xd89]
    =================================
    0xd64: vd64(0x1) = CONST 
    0xd66: vd66(0xa0) = CONST 
    0xd68: vd68(0x2) = CONST 
    0xd6a: vd6a(0x10000000000000000000000000000000000000000) = EXP vd68(0x2), vd66(0xa0)
    0xd6b: vd6b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd6a(0x10000000000000000000000000000000000000000), vd64(0x1)
    0xd6d: vd6d = AND vcdaarg1, vd6b(0xffffffffffffffffffffffffffffffffffffffff)
    0xd6e: vd6e(0x0) = CONST 
    0xd72: MSTORE vd6e(0x0), vd6d
    0xd73: vd73(0xb) = CONST 
    0xd75: vd75(0x20) = CONST 
    0xd77: MSTORE vd75(0x20), vd73(0xb)
    0xd78: vd78(0x40) = CONST 
    0xd7b: vd7b = SHA3 vd6e(0x0), vd78(0x40)
    0xd7c: vd7c = SLOAD vd7b
    0xd7d: vd7d(0xff) = CONST 
    0xd7f: vd7f = AND vd7d(0xff), vd7c
    0xd80: vd80 = ISZERO vd7f
    0xd81: vd81(0xd89) = CONST 
    0xd84: JUMPI vd81(0xd89), vd80

    Begin block 0xd85
    prev=[0xd63], succ=[]
    =================================
    0xd85: vd85(0x0) = CONST 
    0xd88: REVERT vd85(0x0), vd85(0x0)

    Begin block 0xd89
    prev=[0xd63], succ=[0xdec, 0xe55]
    =================================
    0xd8a: vd8a(0x1) = CONST 
    0xd8c: vd8c(0xa0) = CONST 
    0xd8e: vd8e(0x2) = CONST 
    0xd90: vd90(0x10000000000000000000000000000000000000000) = EXP vd8e(0x2), vd8c(0xa0)
    0xd91: vd91(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd90(0x10000000000000000000000000000000000000000), vd8a(0x1)
    0xd94: vd94 = AND vd91(0xffffffffffffffffffffffffffffffffffffffff), vcdaarg2
    0xd95: vd95(0x0) = CONST 
    0xd99: MSTORE vd95(0x0), vd94
    0xd9a: vd9a(0x5) = CONST 
    0xd9c: vd9c(0x20) = CONST 
    0xd9e: MSTORE vd9c(0x20), vd9a(0x5)
    0xd9f: vd9f(0x40) = CONST 
    0xda3: vda3 = SHA3 vd95(0x0), vd9f(0x40)
    0xda5: vda5 = SLOAD vda3
    0xda8: vda8 = SUB vda5, vcdaarg0
    0xdaa: SSTORE vda3, vda8
    0xdab: vdab(0x8) = CONST 
    0xdae: vdae = SLOAD vdab(0x8)
    0xdb0: vdb0 = SLOAD vd95(0x0)
    0xdb2: vdb2 = AND vd91(0xffffffffffffffffffffffffffffffffffffffff), vdb0
    0xdb4: MSTORE vd95(0x0), vdb2
    0xdb7: vdb7 = SHA3 vd95(0x0), vd9f(0x40)
    0xdb9: vdb9 = SLOAD vdb7
    0xdba: vdba(0x64) = CONST 
    0xdbe: vdbe = MUL vcdaarg0, vdae
    0xdc1: vdc1 = DIV vdbe, vdba(0x64)
    0xdc2: vdc2 = ADD vdc1, vdb9
    0xdc4: SSTORE vdb7, vdc2
    0xdc6: vdc6 = SLOAD vdab(0x8)
    0xdc9: vdc9 = AND vcdaarg1, vd91(0xffffffffffffffffffffffffffffffffffffffff)
    0xdcc: MSTORE vd95(0x0), vdc9
    0xdd0: vdd0 = SHA3 vd95(0x0), vd9f(0x40)
    0xdd2: vdd2 = SLOAD vdd0
    0xdd5: vdd5 = MUL vcdaarg0, vdc6
    0xdd9: vdd9 = DIV vdd5, vdba(0x64)
    0xddb: vddb = SUB vcdaarg0, vdd9
    0xdde: vdde = ADD vdd2, vddb
    0xde0: SSTORE vdd0, vdde
    0xde1: vde1(0x7) = CONST 
    0xde3: vde3 = SLOAD vde1(0x7)
    0xde5: vde5 = BALANCE vdc9
    0xde6: vde6 = LT vde5, vde3
    0xde7: vde7 = ISZERO vde6
    0xde8: vde8(0xe55) = CONST 
    0xdeb: JUMPI vde8(0xe55), vde7

    Begin block 0xdec
    prev=[0xd89], succ=[0xe15]
    =================================
    0xded: vded(0x9) = CONST 
    0xdef: vdef = SLOAD vded(0x9)
    0xdf0: vdf0(0x7) = CONST 
    0xdf2: vdf2 = SLOAD vdf0(0x7)
    0xdf3: vdf3(0x0) = CONST 
    0xdf5: vdf5 = SLOAD vdf3(0x0)
    0xdf6: vdf6(0x1) = CONST 
    0xdf8: vdf8(0xa0) = CONST 
    0xdfa: vdfa(0x2) = CONST 
    0xdfc: vdfc(0x10000000000000000000000000000000000000000) = EXP vdfa(0x2), vdf8(0xa0)
    0xdfd: vdfd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdfc(0x10000000000000000000000000000000000000000), vdf6(0x1)
    0xe00: ve00 = AND vcdaarg1, vdfd(0xffffffffffffffffffffffffffffffffffffffff)
    0xe01: ve01 = BALANCE ve00
    0xe04: ve04 = SUB vdf2, ve01
    0xe07: ve07 = MUL vdef, ve04
    0xe09: ve09(0xe15) = CONST 
    0xe0f: ve0f = AND vdf5, vdfd(0xffffffffffffffffffffffffffffffffffffffff)
    0xe11: ve11(0xcda) = CONST 
    0xe14: CALLPRIVATE ve11(0xcda), ve07, ve0f, vcdaarg1, ve09(0xe15)

    Begin block 0xe15
    prev=[0xdec], succ=[0xe2e, 0xe2f]
    =================================
    0xe17: ve17(0x1) = CONST 
    0xe19: ve19(0xa0) = CONST 
    0xe1b: ve1b(0x2) = CONST 
    0xe1d: ve1d(0x10000000000000000000000000000000000000000) = EXP ve1b(0x2), ve19(0xa0)
    0xe1e: ve1e(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve1d(0x10000000000000000000000000000000000000000), ve17(0x1)
    0xe1f: ve1f = AND ve1e(0xffffffffffffffffffffffffffffffffffffffff), vcdaarg1
    0xe20: ve20(0x8fc) = CONST 
    0xe23: ve23(0x9) = CONST 
    0xe25: ve25 = SLOAD ve23(0x9)
    0xe28: ve28 = ISZERO ve25
    0xe29: ve29 = ISZERO ve28
    0xe2a: ve2a(0xe2f) = CONST 
    0xe2d: JUMPI ve2a(0xe2f), ve29

    Begin block 0xe2e
    prev=[0xe15], succ=[]
    =================================
    0xe2e: THROW 

    Begin block 0xe2f
    prev=[0xe15], succ=[0xe51, 0xe55]
    =================================
    0xe30: ve30 = DIV ve07, ve25
    0xe33: ve33 = ISZERO ve30
    0xe34: ve34 = MUL ve33, ve20(0x8fc)
    0xe36: ve36(0x40) = CONST 
    0xe38: ve38 = MLOAD ve36(0x40)
    0xe39: ve39(0x0) = CONST 
    0xe3b: ve3b(0x40) = CONST 
    0xe3d: ve3d = MLOAD ve3b(0x40)
    0xe40: ve40 = SUB ve38, ve3d
    0xe45: ve45 = CALL ve34, ve1f, ve30, ve3d, ve40, ve3d, ve39(0x0)
    0xe4b: ve4b = ISZERO ve45
    0xe4c: ve4c = ISZERO ve4b
    0xe4d: ve4d(0xe55) = CONST 
    0xe50: JUMPI ve4d(0xe55), ve4c

    Begin block 0xe51
    prev=[0xe2f], succ=[]
    =================================
    0xe51: ve51(0x0) = CONST 
    0xe54: REVERT ve51(0x0), ve51(0x0)

    Begin block 0xe55
    prev=[0xd89, 0xe2f], succ=[0xec3, 0xec4]
    =================================
    0xe56: ve56(0x0) = CONST 
    0xe58: ve58 = SLOAD ve56(0x0)
    0xe59: ve59(0x8) = CONST 
    0xe5b: ve5b = SLOAD ve59(0x8)
    0xe5c: ve5c(0x1) = CONST 
    0xe5e: ve5e(0xa0) = CONST 
    0xe60: ve60(0x2) = CONST 
    0xe62: ve62(0x10000000000000000000000000000000000000000) = EXP ve60(0x2), ve5e(0xa0)
    0xe63: ve63(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve62(0x10000000000000000000000000000000000000000), ve5c(0x1)
    0xe66: ve66 = AND ve63(0xffffffffffffffffffffffffffffffffffffffff), ve58
    0xe69: ve69 = AND vcdaarg2, ve63(0xffffffffffffffffffffffffffffffffffffffff)
    0xe6b: ve6b(0x0) = CONST 
    0xe6e: ve6e = MLOAD ve6b(0x0)
    0xe6f: ve6f(0x20) = CONST 
    0xe71: ve71(0xedf) = CONST 
    0xe79: MSTORE ve6b(0x0), ve6e
    0xe7b: ve7b(0x64) = CONST 
    0xe7f: ve7f = MUL vcdaarg0, ve5b
    0xe80: ve80 = DIV ve7f, ve7b(0x64)
    0xe81: ve81(0x40) = CONST 
    0xe83: ve83 = MLOAD ve81(0x40)
    0xe86: MSTORE ve83, ve80
    0xe87: ve87(0x20) = CONST 
    0xe89: ve89 = ADD ve87(0x20), ve83
    0xe8a: ve8a(0x40) = CONST 
    0xe8c: ve8c = MLOAD ve8a(0x40)
    0xe8f: ve8f = SUB ve89, ve8c
    0xe91: LOG3 ve8c, ve8f, v42c5e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), ve69, ve66
    0xe93: ve93(0x1) = CONST 
    0xe95: ve95(0xa0) = CONST 
    0xe97: ve97(0x2) = CONST 
    0xe99: ve99(0x10000000000000000000000000000000000000000) = EXP ve97(0x2), ve95(0xa0)
    0xe9a: ve9a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve99(0x10000000000000000000000000000000000000000), ve93(0x1)
    0xe9b: ve9b = AND ve9a(0xffffffffffffffffffffffffffffffffffffffff), vcdaarg1
    0xe9d: ve9d(0x1) = CONST 
    0xe9f: ve9f(0xa0) = CONST 
    0xea1: vea1(0x2) = CONST 
    0xea3: vea3(0x10000000000000000000000000000000000000000) = EXP vea1(0x2), ve9f(0xa0)
    0xea4: vea4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vea3(0x10000000000000000000000000000000000000000), ve9d(0x1)
    0xea5: vea5 = AND vea4(0xffffffffffffffffffffffffffffffffffffffff), vcdaarg2
    0xea6: vea6(0x0) = CONST 
    0xea9: vea9 = MLOAD vea6(0x0)
    0xeaa: veaa(0x20) = CONST 
    0xeac: veac(0xedf) = CONST 
    0xeb4: MSTORE vea6(0x0), vea9
    0xeb5: veb5(0x64) = CONST 
    0xeb7: veb7(0x8) = CONST 
    0xeb9: veb9 = SLOAD veb7(0x8)
    0xebb: vebb = MUL vcdaarg0, veb9
    0xebd: vebd(0x0) = ISZERO veb5(0x64)
    0xebe: vebe(0x1) = ISZERO vebd(0x0)
    0xebf: vebf(0xec4) = CONST 
    0xec2: JUMPI vebf(0xec4), vebe(0x1)
    0x42c5e: v42c5e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x4405e: v4405e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xec3
    prev=[0xe55], succ=[]
    =================================
    0xec3: THROW 

    Begin block 0xec4
    prev=[0xe55], succ=[]
    =================================
    0xec5: vec5 = DIV vebb, veb5(0x64)
    0xec7: vec7 = SUB vcdaarg0, vec5
    0xec8: vec8(0x40) = CONST 
    0xeca: veca = MLOAD vec8(0x40)
    0xecd: MSTORE veca, vec7
    0xece: vece(0x20) = CONST 
    0xed0: ved0 = ADD vece(0x20), veca
    0xed1: ved1(0x40) = CONST 
    0xed3: ved3 = MLOAD ved1(0x40)
    0xed6: ved6 = SUB ved0, ved3
    0xed8: LOG3 ved3, ved6, v4405e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vea5, ve9b
    0xedd: RETURNPRIVATE vcdaarg3

}

