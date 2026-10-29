// ---- Gigahorse recovered facts ----
// Contract: b04_contract_148
// Public functions (18):
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   amount_eth()  [0x46465ef9]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   token_price()  [0x7b4fd96e]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (11 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x5eff886ea0ce6ca488a3d6e336d6c0f75f46d19b42c06ce5ee98e42c96d256c7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5eff886ea0ce6ca488a3d6e336d6c0f75f46d19b42c06ce5ee98e42c96d256c7]
// Access-guarded functions (3):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   transferAnyERC20Token(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x260ac]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1acac: v1acac(0x260ac) = CONST 
    0x1accc: JUMPI v1acac(0x260ac), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x26aac]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x1b6ac: v1b6ac(0x26aac) = CONST 
    0x1b6cc: JUMPI v1b6ac(0x26aac), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x274ac]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x1c0ac: v1c0ac(0x274ac) = CONST 
    0x1c0cc: JUMPI v1c0ac(0x274ac), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x27eac]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x1caac: v1caac(0x27eac) = CONST 
    0x1cacc: JUMPI v1caac(0x27eac), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x288ac]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x1d4ac: v1d4ac(0x288ac) = CONST 
    0x1d4cc: JUMPI v1d4ac(0x288ac), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x292ac]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x1deac: v1deac(0x292ac) = CONST 
    0x1decc: JUMPI v1deac(0x292ac), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x29cac]
    =================================
    0x6d: v6d(0x46465ef9) = CONST 
    0x72: v72 = EQ v6d(0x46465ef9), v34
    0x1e8ac: v1e8ac(0x29cac) = CONST 
    0x1e8cc: JUMPI v1e8ac(0x29cac), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2a6ac]
    =================================
    0x78: v78(0x70a08231) = CONST 
    0x7d: v7d = EQ v78(0x70a08231), v34
    0x1f2ac: v1f2ac(0x2a6ac) = CONST 
    0x1f2cc: JUMPI v1f2ac(0x2a6ac), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2b0ac]
    =================================
    0x83: v83(0x79ba5097) = CONST 
    0x88: v88 = EQ v83(0x79ba5097), v34
    0x1fcac: v1fcac(0x2b0ac) = CONST 
    0x1fccc: JUMPI v1fcac(0x2b0ac), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2baac]
    =================================
    0x8e: v8e(0x7b4fd96e) = CONST 
    0x93: v93 = EQ v8e(0x7b4fd96e), v34
    0x206ac: v206ac(0x2baac) = CONST 
    0x206cc: JUMPI v206ac(0x2baac), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2c4ac]
    =================================
    0x99: v99(0x8da5cb5b) = CONST 
    0x9e: v9e = EQ v99(0x8da5cb5b), v34
    0x210ac: v210ac(0x2c4ac) = CONST 
    0x210cc: JUMPI v210ac(0x2c4ac), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2ceac]
    =================================
    0xa4: va4(0x95d89b41) = CONST 
    0xa9: va9 = EQ va4(0x95d89b41), v34
    0x21aac: v21aac(0x2ceac) = CONST 
    0x21acc: JUMPI v21aac(0x2ceac), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2d8ac]
    =================================
    0xaf: vaf(0xa9059cbb) = CONST 
    0xb4: vb4 = EQ vaf(0xa9059cbb), v34
    0x224ac: v224ac(0x2d8ac) = CONST 
    0x224cc: JUMPI v224ac(0x2d8ac), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2e2ac]
    =================================
    0xba: vba(0xcae9ca51) = CONST 
    0xbf: vbf = EQ vba(0xcae9ca51), v34
    0x22eac: v22eac(0x2e2ac) = CONST 
    0x22ecc: JUMPI v22eac(0x2e2ac), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2ecac]
    =================================
    0xc5: vc5(0xd4ee1d90) = CONST 
    0xca: vca = EQ vc5(0xd4ee1d90), v34
    0x238ac: v238ac(0x2ecac) = CONST 
    0x238cc: JUMPI v238ac(0x2ecac), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2f6ac]
    =================================
    0xd0: vd0(0xdc39d06d) = CONST 
    0xd5: vd5 = EQ vd0(0xdc39d06d), v34
    0x242ac: v242ac(0x2f6ac) = CONST 
    0x242cc: JUMPI v242ac(0x2f6ac), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x300ac]
    =================================
    0xdb: vdb(0xdd62ed3e) = CONST 
    0xe0: ve0 = EQ vdb(0xdd62ed3e), v34
    0x24cac: v24cac(0x300ac) = CONST 
    0x24ccc: JUMPI v24cac(0x300ac), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0x260ac, 0x30aac]
    =================================
    0xe6: ve6(0xf2fde38b) = CONST 
    0xeb: veb = EQ ve6(0xf2fde38b), v34
    0x256ac: v256ac(0x30aac) = CONST 
    0x256cc: JUMPI v256ac(0x30aac), veb

    Begin block 0x260ac
    prev=[0x0, 0xe5], succ=[]
    =================================
    0x260cc: v260cc(0xf0) = CONST 
    0x260ec: CALLPRIVATE v260cc(0xf0)

    Begin block 0x30aac
    prev=[0xe5], succ=[]
    =================================
    0x30acc: v30acc(0x46c) = CONST 
    0x30aec: CALLPRIVATE v30acc(0x46c)

    Begin block 0x300ac
    prev=[0xda], succ=[]
    =================================
    0x300cc: v300cc(0x445) = CONST 
    0x300ec: CALLPRIVATE v300cc(0x445)

    Begin block 0x2f6ac
    prev=[0xcf], succ=[]
    =================================
    0x2f6cc: v2f6cc(0x421) = CONST 
    0x2f6ec: CALLPRIVATE v2f6cc(0x421)

    Begin block 0x2ecac
    prev=[0xc4], succ=[]
    =================================
    0x2eccc: v2eccc(0x40c) = CONST 
    0x2ecec: CALLPRIVATE v2eccc(0x40c)

    Begin block 0x2e2ac
    prev=[0xb9], succ=[]
    =================================
    0x2e2cc: v2e2cc(0x3a3) = CONST 
    0x2e2ec: CALLPRIVATE v2e2cc(0x3a3)

    Begin block 0x2d8ac
    prev=[0xae], succ=[]
    =================================
    0x2d8cc: v2d8cc(0x37f) = CONST 
    0x2d8ec: CALLPRIVATE v2d8cc(0x37f)

    Begin block 0x2ceac
    prev=[0xa3], succ=[]
    =================================
    0x2cecc: v2cecc(0x36a) = CONST 
    0x2ceec: CALLPRIVATE v2cecc(0x36a)

    Begin block 0x2c4ac
    prev=[0x98], succ=[]
    =================================
    0x2c4cc: v2c4cc(0x339) = CONST 
    0x2c4ec: CALLPRIVATE v2c4cc(0x339)

    Begin block 0x2baac
    prev=[0x8d], succ=[]
    =================================
    0x2bacc: v2bacc(0x324) = CONST 
    0x2baec: CALLPRIVATE v2bacc(0x324)

    Begin block 0x2b0ac
    prev=[0x82], succ=[]
    =================================
    0x2b0cc: v2b0cc(0x30d) = CONST 
    0x2b0ec: CALLPRIVATE v2b0cc(0x30d)

    Begin block 0x2a6ac
    prev=[0x77], succ=[]
    =================================
    0x2a6cc: v2a6cc(0x2ec) = CONST 
    0x2a6ec: CALLPRIVATE v2a6cc(0x2ec)

    Begin block 0x29cac
    prev=[0x6c], succ=[]
    =================================
    0x29ccc: v29ccc(0x2d7) = CONST 
    0x29cec: CALLPRIVATE v29ccc(0x2d7)

    Begin block 0x292ac
    prev=[0x61], succ=[]
    =================================
    0x292cc: v292cc(0x2ac) = CONST 
    0x292ec: CALLPRIVATE v292cc(0x2ac)

    Begin block 0x288ac
    prev=[0x56], succ=[]
    =================================
    0x288cc: v288cc(0x282) = CONST 
    0x288ec: CALLPRIVATE v288cc(0x282)

    Begin block 0x27eac
    prev=[0x4b], succ=[]
    =================================
    0x27ecc: v27ecc(0x25b) = CONST 
    0x27eec: CALLPRIVATE v27ecc(0x25b)

    Begin block 0x274ac
    prev=[0x40], succ=[]
    =================================
    0x274cc: v274cc(0x223) = CONST 
    0x274ec: CALLPRIVATE v274cc(0x223)

    Begin block 0x26aac
    prev=[0xd], succ=[]
    =================================
    0x26acc: v26acc(0x199) = CONST 
    0x26aec: CALLPRIVATE v26acc(0x199)

}

function name()() public {
    Begin block 0x199
    prev=[], succ=[0x1a1, 0x1a5]
    =================================
    0x19a: v19a = CALLVALUE 
    0x19c: v19c = ISZERO v19a
    0x19d: v19d(0x1a5) = CONST 
    0x1a0: JUMPI v19d(0x1a5), v19c

    Begin block 0x1a1
    prev=[0x199], succ=[]
    =================================
    0x1a1: v1a1(0x0) = CONST 
    0x1a4: REVERT v1a1(0x0), v1a1(0x0)

    Begin block 0x1a5
    prev=[0x199], succ=[0xa6d8]
    =================================
    0x1a7: v1a7(0xa6d8) = CONST 
    0x1aa: v1aa(0x48d) = CONST 
    0x1ad: v1ad_0, v1ad_1 = CALLPRIVATE v1aa(0x48d), v1a7(0xa6d8)

    Begin block 0xa6d8
    prev=[0x1a5], succ=[0x1d00x199]
    =================================
    0xa6d9: va6d9(0x40) = CONST 
    0xa6dc: va6dc = MLOAD va6d9(0x40)
    0xa6dd: va6dd(0x20) = CONST 
    0xa6e1: MSTORE va6dc, va6dd(0x20)
    0xa6e3: va6e3 = MLOAD v1ad_0
    0xa6e6: va6e6 = ADD va6dc, va6dd(0x20)
    0xa6e7: MSTORE va6e6, va6e3
    0xa6e9: va6e9 = MLOAD v1ad_0
    0xa6f0: va6f0 = ADD va6dc, va6d9(0x40)
    0xa6f3: va6f3 = ADD v1ad_0, va6dd(0x20)
    0xa6f8: va6f8(0x0) = CONST 
    0xbc66: vbc66(0x1d0) = CONST 
    0xbc86: JUMP vbc66(0x1d0)

    Begin block 0x1d00x199
    prev=[0xa6d8, 0x1d90x199], succ=[0x1d90x199, 0x1e80x199]
    =================================
    0x1d00x199_0x0: v1d0199_0 = PHI va6f8(0x0), v1991e3
    0x1d30x199: v1991d3 = LT v1d0199_0, va6e9
    0x1d40x199: v1991d4 = ISZERO v1991d3
    0x1d50x199: v1991d5(0x1e8) = CONST 
    0x1d80x199: JUMPI v1991d5(0x1e8), v1991d4

    Begin block 0x1d90x199
    prev=[0x1d00x199], succ=[0x1d00x199]
    =================================
    0x1d90x199_0x0: v1d9199_0 = PHI va6f8(0x0), v1991e3
    0x1db0x199: v1991db = ADD v1d9199_0, va6f3
    0x1dc0x199: v1991dc = MLOAD v1991db
    0x1df0x199: v1991df = ADD v1d9199_0, va6f0
    0x1e00x199: MSTORE v1991df, v1991dc
    0x1e10x199: v1991e1(0x20) = CONST 
    0x1e30x199: v1991e3 = ADD v1991e1(0x20), v1d9199_0
    0x1e40x199: v1991e4(0x1d0) = CONST 
    0x1e70x199: JUMP v1991e4(0x1d0)

    Begin block 0x1e80x199
    prev=[0x1d00x199], succ=[0x1fc0x199, 0x2150x199]
    =================================
    0x1f10x199: v1991f1 = ADD va6e9, va6f0
    0x1f30x199: v1991f3(0x1f) = CONST 
    0x1f50x199: v1991f5 = AND v1991f3(0x1f), va6e9
    0x1f70x199: v1991f7 = ISZERO v1991f5
    0x1f80x199: v1991f8(0x215) = CONST 
    0x1fb0x199: JUMPI v1991f8(0x215), v1991f7

    Begin block 0x1fc0x199
    prev=[0x1e80x199], succ=[0x2150x199]
    =================================
    0x1fe0x199: v1991fe = SUB v1991f1, v1991f5
    0x2000x199: v199200 = MLOAD v1991fe
    0x2010x199: v199201(0x1) = CONST 
    0x2040x199: v199204(0x20) = CONST 
    0x2060x199: v199206 = SUB v199204(0x20), v1991f5
    0x2070x199: v199207(0x100) = CONST 
    0x20a0x199: v19920a = EXP v199207(0x100), v199206
    0x20b0x199: v19920b = SUB v19920a, v199201(0x1)
    0x20c0x199: v19920c = NOT v19920b
    0x20d0x199: v19920d = AND v19920c, v199200
    0x20f0x199: MSTORE v1991fe, v19920d
    0x2100x199: v199210(0x20) = CONST 
    0x2120x199: v199212 = ADD v199210(0x20), v1991fe
    0x213c0x199: v199213c(0x215) = CONST 
    0x215c0x199: JUMP v199213c(0x215)

    Begin block 0x2150x199
    prev=[0x1e80x199, 0x1fc0x199], succ=[]
    =================================
    0x2150x199_0x1: v215199_1 = PHI v199212, v1991f1
    0x21b0x199: v19921b(0x40) = CONST 
    0x21d0x199: v19921d = MLOAD v19921b(0x40)
    0x2200x199: v199220 = SUB v215199_1, v19921d
    0x2220x199: RETURN v19921d, v199220

}

function approve(address,uint256)() public {
    Begin block 0x223
    prev=[], succ=[0x22b, 0x22f]
    =================================
    0x224: v224 = CALLVALUE 
    0x226: v226 = ISZERO v224
    0x227: v227(0x22f) = CONST 
    0x22a: JUMPI v227(0x22f), v226

    Begin block 0x22b
    prev=[0x223], succ=[]
    =================================
    0x22b: v22b(0x0) = CONST 
    0x22e: REVERT v22b(0x0), v22b(0x0)

    Begin block 0x22f
    prev=[0x223], succ=[0xbca6]
    =================================
    0x231: v231(0xbca6) = CONST 
    0x234: v234(0x1) = CONST 
    0x236: v236(0xa0) = CONST 
    0x238: v238(0x2) = CONST 
    0x23a: v23a(0x10000000000000000000000000000000000000000) = EXP v238(0x2), v236(0xa0)
    0x23b: v23b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23a(0x10000000000000000000000000000000000000000), v234(0x1)
    0x23c: v23c(0x4) = CONST 
    0x23e: v23e = CALLDATALOAD v23c(0x4)
    0x23f: v23f = AND v23e, v23b(0xffffffffffffffffffffffffffffffffffffffff)
    0x240: v240(0x24) = CONST 
    0x242: v242 = CALLDATALOAD v240(0x24)
    0x243: v243(0x51b) = CONST 
    0x246: v246_0 = CALLPRIVATE v243(0x51b), v242, v23f, v231(0xbca6)

    Begin block 0xbca6
    prev=[0x22f], succ=[]
    =================================
    0xbca7: vbca7(0x40) = CONST 
    0xbcaa: vbcaa = MLOAD vbca7(0x40)
    0xbcac: vbcac = ISZERO v246_0
    0xbcad: vbcad = ISZERO vbcac
    0xbcaf: MSTORE vbcaa, vbcad
    0xbcb0: vbcb0 = MLOAD vbca7(0x40)
    0xbcb4: vbcb4 = SUB vbcaa, vbcb0
    0xbcb5: vbcb5(0x20) = CONST 
    0xbcb7: vbcb7 = ADD vbcb5(0x20), vbcb4
    0xbcb9: RETURN vbcb0, vbcb7

}

function totalSupply()() public {
    Begin block 0x25b
    prev=[], succ=[0x263, 0x267]
    =================================
    0x25c: v25c = CALLVALUE 
    0x25e: v25e = ISZERO v25c
    0x25f: v25f(0x267) = CONST 
    0x262: JUMPI v25f(0x267), v25e

    Begin block 0x263
    prev=[0x25b], succ=[]
    =================================
    0x263: v263(0x0) = CONST 
    0x266: REVERT v263(0x0), v263(0x0)

    Begin block 0x267
    prev=[0x25b], succ=[0xbcd9]
    =================================
    0x269: v269(0xbcd9) = CONST 
    0x26c: v26c(0x582) = CONST 
    0x26f: v26f_0 = CALLPRIVATE v26c(0x582), v269(0xbcd9)

    Begin block 0xbcd9
    prev=[0x267], succ=[]
    =================================
    0xbcda: vbcda(0x40) = CONST 
    0xbcdd: vbcdd = MLOAD vbcda(0x40)
    0xbce0: MSTORE vbcdd, v26f_0
    0xbce1: vbce1 = MLOAD vbcda(0x40)
    0xbce5: vbce5 = SUB vbcdd, vbce1
    0xbce6: vbce6(0x20) = CONST 
    0xbce8: vbce8 = ADD vbce6(0x20), vbce5
    0xbcea: RETURN vbce1, vbce8

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x282
    prev=[], succ=[0x28a, 0x28e]
    =================================
    0x283: v283 = CALLVALUE 
    0x285: v285 = ISZERO v283
    0x286: v286(0x28e) = CONST 
    0x289: JUMPI v286(0x28e), v285

    Begin block 0x28a
    prev=[0x282], succ=[]
    =================================
    0x28a: v28a(0x0) = CONST 
    0x28d: REVERT v28a(0x0), v28a(0x0)

    Begin block 0x28e
    prev=[0x282], succ=[0x5c5]
    =================================
    0x290: v290(0xbd0a) = CONST 
    0x293: v293(0x1) = CONST 
    0x295: v295(0xa0) = CONST 
    0x297: v297(0x2) = CONST 
    0x299: v299(0x10000000000000000000000000000000000000000) = EXP v297(0x2), v295(0xa0)
    0x29a: v29a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v299(0x10000000000000000000000000000000000000000), v293(0x1)
    0x29b: v29b(0x4) = CONST 
    0x29d: v29d = CALLDATALOAD v29b(0x4)
    0x29f: v29f = AND v29a(0xffffffffffffffffffffffffffffffffffffffff), v29d
    0x2a1: v2a1(0x24) = CONST 
    0x2a3: v2a3 = CALLDATALOAD v2a1(0x24)
    0x2a4: v2a4 = AND v2a3, v29a(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a5: v2a5(0x44) = CONST 
    0x2a7: v2a7 = CALLDATALOAD v2a5(0x44)
    0x2a8: v2a8(0x5c5) = CONST 
    0x2ab: JUMP v2a8(0x5c5)

    Begin block 0x5c5
    prev=[0x28e], succ=[0x5ee]
    =================================
    0x5c6: v5c6(0x1) = CONST 
    0x5c8: v5c8(0xa0) = CONST 
    0x5ca: v5ca(0x2) = CONST 
    0x5cc: v5cc(0x10000000000000000000000000000000000000000) = EXP v5ca(0x2), v5c8(0xa0)
    0x5cd: v5cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5cc(0x10000000000000000000000000000000000000000), v5c6(0x1)
    0x5cf: v5cf = AND v29f, v5cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d0: v5d0(0x0) = CONST 
    0x5d4: MSTORE v5d0(0x0), v5cf
    0x5d5: v5d5(0x8) = CONST 
    0x5d7: v5d7(0x20) = CONST 
    0x5d9: MSTORE v5d7(0x20), v5d5(0x8)
    0x5da: v5da(0x40) = CONST 
    0x5dd: v5dd = SHA3 v5d0(0x0), v5da(0x40)
    0x5de: v5de = SLOAD v5dd
    0x5df: v5df(0x5ee) = CONST 
    0x5e4: v5e4(0xffffffff) = CONST 
    0x5e9: v5e9(0xb3e) = CONST 
    0x5ec: v5ec(0xb3e) = AND v5e9(0xb3e), v5e4(0xffffffff)
    0x5ed: v5ed_0 = CALLPRIVATE v5ec(0xb3e), v2a7, v5de, v5df(0x5ee)

    Begin block 0x5ee
    prev=[0x5c5], succ=[0x62b]
    =================================
    0x5ef: v5ef(0x1) = CONST 
    0x5f1: v5f1(0xa0) = CONST 
    0x5f3: v5f3(0x2) = CONST 
    0x5f5: v5f5(0x10000000000000000000000000000000000000000) = EXP v5f3(0x2), v5f1(0xa0)
    0x5f6: v5f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f5(0x10000000000000000000000000000000000000000), v5ef(0x1)
    0x5f8: v5f8 = AND v29f, v5f6(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f9: v5f9(0x0) = CONST 
    0x5fd: MSTORE v5f9(0x0), v5f8
    0x5fe: v5fe(0x8) = CONST 
    0x600: v600(0x20) = CONST 
    0x604: MSTORE v600(0x20), v5fe(0x8)
    0x605: v605(0x40) = CONST 
    0x609: v609 = SHA3 v5f9(0x0), v605(0x40)
    0x60d: SSTORE v609, v5ed_0
    0x60e: v60e(0x9) = CONST 
    0x611: MSTORE v600(0x20), v60e(0x9)
    0x614: v614 = SHA3 v5f9(0x0), v605(0x40)
    0x615: v615 = CALLER 
    0x617: MSTORE v5f9(0x0), v615
    0x619: MSTORE v600(0x20), v614
    0x61a: v61a = SHA3 v5f9(0x0), v605(0x40)
    0x61b: v61b = SLOAD v61a
    0x61c: v61c(0x62b) = CONST 
    0x621: v621(0xffffffff) = CONST 
    0x626: v626(0xb3e) = CONST 
    0x629: v629(0xb3e) = AND v626(0xb3e), v621(0xffffffff)
    0x62a: v62a_0 = CALLPRIVATE v629(0xb3e), v2a7, v61b, v61c(0x62b)

    Begin block 0x62b
    prev=[0x5ee], succ=[0x66f]
    =================================
    0x62c: v62c(0x1) = CONST 
    0x62e: v62e(0xa0) = CONST 
    0x630: v630(0x2) = CONST 
    0x632: v632(0x10000000000000000000000000000000000000000) = EXP v630(0x2), v62e(0xa0)
    0x633: v633(0xffffffffffffffffffffffffffffffffffffffff) = SUB v632(0x10000000000000000000000000000000000000000), v62c(0x1)
    0x636: v636 = AND v29f, v633(0xffffffffffffffffffffffffffffffffffffffff)
    0x637: v637(0x0) = CONST 
    0x63b: MSTORE v637(0x0), v636
    0x63c: v63c(0x9) = CONST 
    0x63e: v63e(0x20) = CONST 
    0x642: MSTORE v63e(0x20), v63c(0x9)
    0x643: v643(0x40) = CONST 
    0x647: v647 = SHA3 v637(0x0), v643(0x40)
    0x648: v648 = CALLER 
    0x64a: MSTORE v637(0x0), v648
    0x64c: MSTORE v63e(0x20), v647
    0x64f: v64f = SHA3 v637(0x0), v643(0x40)
    0x653: SSTORE v64f, v62a_0
    0x656: v656 = AND v2a4, v633(0xffffffffffffffffffffffffffffffffffffffff)
    0x658: MSTORE v637(0x0), v656
    0x659: v659(0x8) = CONST 
    0x65d: MSTORE v63e(0x20), v659(0x8)
    0x65e: v65e = SHA3 v637(0x0), v643(0x40)
    0x65f: v65f = SLOAD v65e
    0x660: v660(0x66f) = CONST 
    0x665: v665(0xffffffff) = CONST 
    0x66a: v66a(0xb53) = CONST 
    0x66d: v66d(0xb53) = AND v66a(0xb53), v665(0xffffffff)
    0x66e: v66e_0 = CALLPRIVATE v66d(0xb53), v2a7, v65f, v660(0x66f)

    Begin block 0x66f
    prev=[0x62b], succ=[0xbd0a]
    =================================
    0x670: v670(0x1) = CONST 
    0x672: v672(0xa0) = CONST 
    0x674: v674(0x2) = CONST 
    0x676: v676(0x10000000000000000000000000000000000000000) = EXP v674(0x2), v672(0xa0)
    0x677: v677(0xffffffffffffffffffffffffffffffffffffffff) = SUB v676(0x10000000000000000000000000000000000000000), v670(0x1)
    0x67a: v67a = AND v2a4, v677(0xffffffffffffffffffffffffffffffffffffffff)
    0x67b: v67b(0x0) = CONST 
    0x67f: MSTORE v67b(0x0), v67a
    0x680: v680(0x8) = CONST 
    0x682: v682(0x20) = CONST 
    0x686: MSTORE v682(0x20), v680(0x8)
    0x687: v687(0x40) = CONST 
    0x68c: v68c = SHA3 v67b(0x0), v687(0x40)
    0x690: SSTORE v68c, v66e_0
    0x692: v692 = MLOAD v687(0x40)
    0x695: MSTORE v692, v2a7
    0x697: v697 = MLOAD v687(0x40)
    0x69c: v69c = AND v29f, v677(0xffffffffffffffffffffffffffffffffffffffff)
    0x69e: v69e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x6c3: v6c3 = SUB v692, v697
    0x6c4: v6c4 = ADD v6c3, v682(0x20)
    0x6c6: LOG3 v697, v6c4, v69e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v69c, v67a
    0x6c8: v6c8(0x1) = CONST 
    0x6cf: JUMP v290(0xbd0a)

    Begin block 0xbd0a
    prev=[0x66f], succ=[]
    =================================
    0xbd0b: vbd0b(0x40) = CONST 
    0xbd0e: vbd0e = MLOAD vbd0b(0x40)
    0xbd10: vbd10 = ISZERO v6c8(0x1)
    0xbd11: vbd11 = ISZERO vbd10
    0xbd13: MSTORE vbd0e, vbd11
    0xbd14: vbd14 = MLOAD vbd0b(0x40)
    0xbd18: vbd18 = SUB vbd0e, vbd14
    0xbd19: vbd19(0x20) = CONST 
    0xbd1b: vbd1b = ADD vbd19(0x20), vbd18
    0xbd1d: RETURN vbd14, vbd1b

}

function decimals()() public {
    Begin block 0x2ac
    prev=[], succ=[0x2b4, 0x2b8]
    =================================
    0x2ad: v2ad = CALLVALUE 
    0x2af: v2af = ISZERO v2ad
    0x2b0: v2b0(0x2b8) = CONST 
    0x2b3: JUMPI v2b0(0x2b8), v2af

    Begin block 0x2b4
    prev=[0x2ac], succ=[]
    =================================
    0x2b4: v2b4(0x0) = CONST 
    0x2b7: REVERT v2b4(0x0), v2b4(0x0)

    Begin block 0x2b8
    prev=[0x2ac], succ=[0x6d0]
    =================================
    0x2ba: v2ba(0xbd3d) = CONST 
    0x2bd: v2bd(0x6d0) = CONST 
    0x2c0: JUMP v2bd(0x6d0)

    Begin block 0x6d0
    prev=[0x2b8], succ=[0xbd3d]
    =================================
    0x6d1: v6d1(0x4) = CONST 
    0x6d3: v6d3 = SLOAD v6d1(0x4)
    0x6d4: v6d4(0xff) = CONST 
    0x6d6: v6d6 = AND v6d4(0xff), v6d3
    0x6d8: JUMP v2ba(0xbd3d)

    Begin block 0xbd3d
    prev=[0x6d0], succ=[]
    =================================
    0xbd3e: vbd3e(0x40) = CONST 
    0xbd41: vbd41 = MLOAD vbd3e(0x40)
    0xbd42: vbd42(0xff) = CONST 
    0xbd46: vbd46 = AND v6d6, vbd42(0xff)
    0xbd48: MSTORE vbd41, vbd46
    0xbd49: vbd49 = MLOAD vbd3e(0x40)
    0xbd4d: vbd4d = SUB vbd41, vbd49
    0xbd4e: vbd4e(0x20) = CONST 
    0xbd50: vbd50 = ADD vbd4e(0x20), vbd4d
    0xbd52: RETURN vbd49, vbd50

}

function amount_eth()() public {
    Begin block 0x2d7
    prev=[], succ=[0x2df, 0x2e3]
    =================================
    0x2d8: v2d8 = CALLVALUE 
    0x2da: v2da = ISZERO v2d8
    0x2db: v2db(0x2e3) = CONST 
    0x2de: JUMPI v2db(0x2e3), v2da

    Begin block 0x2df
    prev=[0x2d7], succ=[]
    =================================
    0x2df: v2df(0x0) = CONST 
    0x2e2: REVERT v2df(0x0), v2df(0x0)

    Begin block 0x2e3
    prev=[0x2d7], succ=[0x6d9]
    =================================
    0x2e5: v2e5(0xbd72) = CONST 
    0x2e8: v2e8(0x6d9) = CONST 
    0x2eb: JUMP v2e8(0x6d9)

    Begin block 0x6d9
    prev=[0x2e3], succ=[0xbd72]
    =================================
    0x6da: v6da(0x5) = CONST 
    0x6dc: v6dc = SLOAD v6da(0x5)
    0x6de: JUMP v2e5(0xbd72)

    Begin block 0xbd72
    prev=[0x6d9], succ=[]
    =================================
    0xbd73: vbd73(0x40) = CONST 
    0xbd76: vbd76 = MLOAD vbd73(0x40)
    0xbd79: MSTORE vbd76, v6dc
    0xbd7a: vbd7a = MLOAD vbd73(0x40)
    0xbd7e: vbd7e = SUB vbd76, vbd7a
    0xbd7f: vbd7f(0x20) = CONST 
    0xbd81: vbd81 = ADD vbd7f(0x20), vbd7e
    0xbd83: RETURN vbd7a, vbd81

}

function balanceOf(address)() public {
    Begin block 0x2ec
    prev=[], succ=[0x2f4, 0x2f8]
    =================================
    0x2ed: v2ed = CALLVALUE 
    0x2ef: v2ef = ISZERO v2ed
    0x2f0: v2f0(0x2f8) = CONST 
    0x2f3: JUMPI v2f0(0x2f8), v2ef

    Begin block 0x2f4
    prev=[0x2ec], succ=[]
    =================================
    0x2f4: v2f4(0x0) = CONST 
    0x2f7: REVERT v2f4(0x0), v2f4(0x0)

    Begin block 0x2f8
    prev=[0x2ec], succ=[0x6df]
    =================================
    0x2fa: v2fa(0xbda3) = CONST 
    0x2fd: v2fd(0x1) = CONST 
    0x2ff: v2ff(0xa0) = CONST 
    0x301: v301(0x2) = CONST 
    0x303: v303(0x10000000000000000000000000000000000000000) = EXP v301(0x2), v2ff(0xa0)
    0x304: v304(0xffffffffffffffffffffffffffffffffffffffff) = SUB v303(0x10000000000000000000000000000000000000000), v2fd(0x1)
    0x305: v305(0x4) = CONST 
    0x307: v307 = CALLDATALOAD v305(0x4)
    0x308: v308 = AND v307, v304(0xffffffffffffffffffffffffffffffffffffffff)
    0x309: v309(0x6df) = CONST 
    0x30c: JUMP v309(0x6df)

    Begin block 0x6df
    prev=[0x2f8], succ=[0xbda3]
    =================================
    0x6e0: v6e0(0x1) = CONST 
    0x6e2: v6e2(0xa0) = CONST 
    0x6e4: v6e4(0x2) = CONST 
    0x6e6: v6e6(0x10000000000000000000000000000000000000000) = EXP v6e4(0x2), v6e2(0xa0)
    0x6e7: v6e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6e6(0x10000000000000000000000000000000000000000), v6e0(0x1)
    0x6e8: v6e8 = AND v6e7(0xffffffffffffffffffffffffffffffffffffffff), v308
    0x6e9: v6e9(0x0) = CONST 
    0x6ed: MSTORE v6e9(0x0), v6e8
    0x6ee: v6ee(0x8) = CONST 
    0x6f0: v6f0(0x20) = CONST 
    0x6f2: MSTORE v6f0(0x20), v6ee(0x8)
    0x6f3: v6f3(0x40) = CONST 
    0x6f6: v6f6 = SHA3 v6e9(0x0), v6f3(0x40)
    0x6f7: v6f7 = SLOAD v6f6
    0x6f9: JUMP v2fa(0xbda3)

    Begin block 0xbda3
    prev=[0x6df], succ=[]
    =================================
    0xbda4: vbda4(0x40) = CONST 
    0xbda7: vbda7 = MLOAD vbda4(0x40)
    0xbdaa: MSTORE vbda7, v6f7
    0xbdab: vbdab = MLOAD vbda4(0x40)
    0xbdaf: vbdaf = SUB vbda7, vbdab
    0xbdb0: vbdb0(0x20) = CONST 
    0xbdb2: vbdb2 = ADD vbdb0(0x20), vbdaf
    0xbdb4: RETURN vbdab, vbdb2

}

function acceptOwnership()() public {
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
    prev=[0x30d], succ=[0x6fa]
    =================================
    0x31b: v31b(0xbdd4) = CONST 
    0x31e: v31e(0x6fa) = CONST 
    0x321: JUMP v31e(0x6fa)

    Begin block 0x6fa
    prev=[0x319], succ=[0x70d, 0x711]
    =================================
    0x6fb: v6fb(0x1) = CONST 
    0x6fd: v6fd = SLOAD v6fb(0x1)
    0x6fe: v6fe(0x1) = CONST 
    0x700: v700(0xa0) = CONST 
    0x702: v702(0x2) = CONST 
    0x704: v704(0x10000000000000000000000000000000000000000) = EXP v702(0x2), v700(0xa0)
    0x705: v705(0xffffffffffffffffffffffffffffffffffffffff) = SUB v704(0x10000000000000000000000000000000000000000), v6fe(0x1)
    0x706: v706 = AND v705(0xffffffffffffffffffffffffffffffffffffffff), v6fd
    0x707: v707 = CALLER 
    0x708: v708 = EQ v707, v706
    0x709: v709(0x711) = CONST 
    0x70c: JUMPI v709(0x711), v708

    Begin block 0x70d
    prev=[0x6fa], succ=[]
    =================================
    0x70d: v70d(0x0) = CONST 
    0x710: REVERT v70d(0x0), v70d(0x0)

    Begin block 0x711
    prev=[0x6fa], succ=[0xbdd4]
    =================================
    0x712: v712(0x1) = CONST 
    0x714: v714 = SLOAD v712(0x1)
    0x715: v715(0x0) = CONST 
    0x718: v718 = SLOAD v715(0x0)
    0x719: v719(0x40) = CONST 
    0x71b: v71b = MLOAD v719(0x40)
    0x71c: v71c(0x1) = CONST 
    0x71e: v71e(0xa0) = CONST 
    0x720: v720(0x2) = CONST 
    0x722: v722(0x10000000000000000000000000000000000000000) = EXP v720(0x2), v71e(0xa0)
    0x723: v723(0xffffffffffffffffffffffffffffffffffffffff) = SUB v722(0x10000000000000000000000000000000000000000), v71c(0x1)
    0x726: v726 = AND v723(0xffffffffffffffffffffffffffffffffffffffff), v714
    0x72a: v72a = AND v718, v723(0xffffffffffffffffffffffffffffffffffffffff)
    0x72c: v72c(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x74e: LOG3 v71b, v715(0x0), v72c(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v72a, v726
    0x74f: v74f(0x1) = CONST 
    0x752: v752 = SLOAD v74f(0x1)
    0x753: v753(0x0) = CONST 
    0x756: v756 = SLOAD v753(0x0)
    0x757: v757(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76c: v76c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v757(0xffffffffffffffffffffffffffffffffffffffff)
    0x76f: v76f = AND v76c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v756
    0x770: v770(0x1) = CONST 
    0x772: v772(0xa0) = CONST 
    0x774: v774(0x2) = CONST 
    0x776: v776(0x10000000000000000000000000000000000000000) = EXP v774(0x2), v772(0xa0)
    0x777: v777(0xffffffffffffffffffffffffffffffffffffffff) = SUB v776(0x10000000000000000000000000000000000000000), v770(0x1)
    0x779: v779 = AND v752, v777(0xffffffffffffffffffffffffffffffffffffffff)
    0x77a: v77a = OR v779, v76f
    0x77d: SSTORE v753(0x0), v77a
    0x77e: v77e = AND v76c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v752
    0x780: SSTORE v74f(0x1), v77e
    0x781: JUMP v31b(0xbdd4)

    Begin block 0xbdd4
    prev=[0x711], succ=[]
    =================================
    0xbdd5: STOP 

}

function token_price()() public {
    Begin block 0x324
    prev=[], succ=[0x32c, 0x330]
    =================================
    0x325: v325 = CALLVALUE 
    0x327: v327 = ISZERO v325
    0x328: v328(0x330) = CONST 
    0x32b: JUMPI v328(0x330), v327

    Begin block 0x32c
    prev=[0x324], succ=[]
    =================================
    0x32c: v32c(0x0) = CONST 
    0x32f: REVERT v32c(0x0), v32c(0x0)

    Begin block 0x330
    prev=[0x324], succ=[0x782]
    =================================
    0x332: v332(0xbdf5) = CONST 
    0x335: v335(0x782) = CONST 
    0x338: JUMP v335(0x782)

    Begin block 0x782
    prev=[0x330], succ=[0xbdf5]
    =================================
    0x783: v783(0x6) = CONST 
    0x785: v785 = SLOAD v783(0x6)
    0x786: v786(0xff) = CONST 
    0x788: v788 = AND v786(0xff), v785
    0x78a: JUMP v332(0xbdf5)

    Begin block 0xbdf5
    prev=[0x782], succ=[]
    =================================
    0xbdf6: vbdf6(0x40) = CONST 
    0xbdf9: vbdf9 = MLOAD vbdf6(0x40)
    0xbdfa: vbdfa(0xff) = CONST 
    0xbdfe: vbdfe = AND v788, vbdfa(0xff)
    0xbe00: MSTORE vbdf9, vbdfe
    0xbe01: vbe01 = MLOAD vbdf6(0x40)
    0xbe05: vbe05 = SUB vbdf9, vbe01
    0xbe06: vbe06(0x20) = CONST 
    0xbe08: vbe08 = ADD vbe06(0x20), vbe05
    0xbe0a: RETURN vbe01, vbe08

}

function owner()() public {
    Begin block 0x339
    prev=[], succ=[0x341, 0x345]
    =================================
    0x33a: v33a = CALLVALUE 
    0x33c: v33c = ISZERO v33a
    0x33d: v33d(0x345) = CONST 
    0x340: JUMPI v33d(0x345), v33c

    Begin block 0x341
    prev=[0x339], succ=[]
    =================================
    0x341: v341(0x0) = CONST 
    0x344: REVERT v341(0x0), v341(0x0)

    Begin block 0x345
    prev=[0x339], succ=[0x78b]
    =================================
    0x347: v347(0xbe2a) = CONST 
    0x34a: v34a(0x78b) = CONST 
    0x34d: JUMP v34a(0x78b)

    Begin block 0x78b
    prev=[0x345], succ=[0xbe2a]
    =================================
    0x78c: v78c(0x0) = CONST 
    0x78e: v78e = SLOAD v78c(0x0)
    0x78f: v78f(0x1) = CONST 
    0x791: v791(0xa0) = CONST 
    0x793: v793(0x2) = CONST 
    0x795: v795(0x10000000000000000000000000000000000000000) = EXP v793(0x2), v791(0xa0)
    0x796: v796(0xffffffffffffffffffffffffffffffffffffffff) = SUB v795(0x10000000000000000000000000000000000000000), v78f(0x1)
    0x797: v797 = AND v796(0xffffffffffffffffffffffffffffffffffffffff), v78e
    0x799: JUMP v347(0xbe2a)

    Begin block 0xbe2a
    prev=[0x78b], succ=[]
    =================================
    0xbe2b: vbe2b(0x40) = CONST 
    0xbe2e: vbe2e = MLOAD vbe2b(0x40)
    0xbe2f: vbe2f(0x1) = CONST 
    0xbe31: vbe31(0xa0) = CONST 
    0xbe33: vbe33(0x2) = CONST 
    0xbe35: vbe35(0x10000000000000000000000000000000000000000) = EXP vbe33(0x2), vbe31(0xa0)
    0xbe36: vbe36(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbe35(0x10000000000000000000000000000000000000000), vbe2f(0x1)
    0xbe39: vbe39 = AND v797, vbe36(0xffffffffffffffffffffffffffffffffffffffff)
    0xbe3b: MSTORE vbe2e, vbe39
    0xbe3c: vbe3c = MLOAD vbe2b(0x40)
    0xbe40: vbe40 = SUB vbe2e, vbe3c
    0xbe41: vbe41(0x20) = CONST 
    0xbe43: vbe43 = ADD vbe41(0x20), vbe40
    0xbe45: RETURN vbe3c, vbe43

}

function symbol()() public {
    Begin block 0x36a
    prev=[], succ=[0x372, 0x376]
    =================================
    0x36b: v36b = CALLVALUE 
    0x36d: v36d = ISZERO v36b
    0x36e: v36e(0x376) = CONST 
    0x371: JUMPI v36e(0x376), v36d

    Begin block 0x372
    prev=[0x36a], succ=[]
    =================================
    0x372: v372(0x0) = CONST 
    0x375: REVERT v372(0x0), v372(0x0)

    Begin block 0x376
    prev=[0x36a], succ=[0xbe65]
    =================================
    0x378: v378(0xbe65) = CONST 
    0x37b: v37b(0x79a) = CONST 
    0x37e: v37e_0, v37e_1 = CALLPRIVATE v37b(0x79a), v378(0xbe65)

    Begin block 0xbe65
    prev=[0x376], succ=[0x1d00x36a]
    =================================
    0xbe66: vbe66(0x40) = CONST 
    0xbe69: vbe69 = MLOAD vbe66(0x40)
    0xbe6a: vbe6a(0x20) = CONST 
    0xbe6e: MSTORE vbe69, vbe6a(0x20)
    0xbe70: vbe70 = MLOAD v37e_0
    0xbe73: vbe73 = ADD vbe69, vbe6a(0x20)
    0xbe74: MSTORE vbe73, vbe70
    0xbe76: vbe76 = MLOAD v37e_0
    0xbe7d: vbe7d = ADD vbe69, vbe66(0x40)
    0xbe80: vbe80 = ADD v37e_0, vbe6a(0x20)
    0xbe85: vbe85(0x0) = CONST 
    0xd3f3: vd3f3(0x1d0) = CONST 
    0xd413: JUMP vd3f3(0x1d0)

    Begin block 0x1d00x36a
    prev=[0xbe65, 0x1d90x36a], succ=[0x1e80x36a, 0x1d90x36a]
    =================================
    0x1d00x36a_0x0: v1d036a_0 = PHI vbe85(0x0), v36a1e3
    0x1d30x36a: v36a1d3 = LT v1d036a_0, vbe76
    0x1d40x36a: v36a1d4 = ISZERO v36a1d3
    0x1d50x36a: v36a1d5(0x1e8) = CONST 
    0x1d80x36a: JUMPI v36a1d5(0x1e8), v36a1d4

    Begin block 0x1e80x36a
    prev=[0x1d00x36a], succ=[0x1fc0x36a, 0x2150x36a]
    =================================
    0x1f10x36a: v36a1f1 = ADD vbe76, vbe7d
    0x1f30x36a: v36a1f3(0x1f) = CONST 
    0x1f50x36a: v36a1f5 = AND v36a1f3(0x1f), vbe76
    0x1f70x36a: v36a1f7 = ISZERO v36a1f5
    0x1f80x36a: v36a1f8(0x215) = CONST 
    0x1fb0x36a: JUMPI v36a1f8(0x215), v36a1f7

    Begin block 0x1fc0x36a
    prev=[0x1e80x36a], succ=[0x2150x36a]
    =================================
    0x1fe0x36a: v36a1fe = SUB v36a1f1, v36a1f5
    0x2000x36a: v36a200 = MLOAD v36a1fe
    0x2010x36a: v36a201(0x1) = CONST 
    0x2040x36a: v36a204(0x20) = CONST 
    0x2060x36a: v36a206 = SUB v36a204(0x20), v36a1f5
    0x2070x36a: v36a207(0x100) = CONST 
    0x20a0x36a: v36a20a = EXP v36a207(0x100), v36a206
    0x20b0x36a: v36a20b = SUB v36a20a, v36a201(0x1)
    0x20c0x36a: v36a20c = NOT v36a20b
    0x20d0x36a: v36a20d = AND v36a20c, v36a200
    0x20f0x36a: MSTORE v36a1fe, v36a20d
    0x2100x36a: v36a210(0x20) = CONST 
    0x2120x36a: v36a212 = ADD v36a210(0x20), v36a1fe
    0x213c0x36a: v36a213c(0x215) = CONST 
    0x215c0x36a: JUMP v36a213c(0x215)

    Begin block 0x2150x36a
    prev=[0x1e80x36a, 0x1fc0x36a], succ=[]
    =================================
    0x2150x36a_0x1: v21536a_1 = PHI v36a1f1, v36a212
    0x21b0x36a: v36a21b(0x40) = CONST 
    0x21d0x36a: v36a21d = MLOAD v36a21b(0x40)
    0x2200x36a: v36a220 = SUB v21536a_1, v36a21d
    0x2220x36a: RETURN v36a21d, v36a220

    Begin block 0x1d90x36a
    prev=[0x1d00x36a], succ=[0x1d00x36a]
    =================================
    0x1d90x36a_0x0: v1d936a_0 = PHI vbe85(0x0), v36a1e3
    0x1db0x36a: v36a1db = ADD v1d936a_0, vbe80
    0x1dc0x36a: v36a1dc = MLOAD v36a1db
    0x1df0x36a: v36a1df = ADD v1d936a_0, vbe7d
    0x1e00x36a: MSTORE v36a1df, v36a1dc
    0x1e10x36a: v36a1e1(0x20) = CONST 
    0x1e30x36a: v36a1e3 = ADD v36a1e1(0x20), v1d936a_0
    0x1e40x36a: v36a1e4(0x1d0) = CONST 
    0x1e70x36a: JUMP v36a1e4(0x1d0)

}

function transfer(address,uint256)() public {
    Begin block 0x37f
    prev=[], succ=[0x387, 0x38b]
    =================================
    0x380: v380 = CALLVALUE 
    0x382: v382 = ISZERO v380
    0x383: v383(0x38b) = CONST 
    0x386: JUMPI v383(0x38b), v382

    Begin block 0x387
    prev=[0x37f], succ=[]
    =================================
    0x387: v387(0x0) = CONST 
    0x38a: REVERT v387(0x0), v387(0x0)

    Begin block 0x38b
    prev=[0x37f], succ=[0x7f2]
    =================================
    0x38d: v38d(0xd433) = CONST 
    0x390: v390(0x1) = CONST 
    0x392: v392(0xa0) = CONST 
    0x394: v394(0x2) = CONST 
    0x396: v396(0x10000000000000000000000000000000000000000) = EXP v394(0x2), v392(0xa0)
    0x397: v397(0xffffffffffffffffffffffffffffffffffffffff) = SUB v396(0x10000000000000000000000000000000000000000), v390(0x1)
    0x398: v398(0x4) = CONST 
    0x39a: v39a = CALLDATALOAD v398(0x4)
    0x39b: v39b = AND v39a, v397(0xffffffffffffffffffffffffffffffffffffffff)
    0x39c: v39c(0x24) = CONST 
    0x39e: v39e = CALLDATALOAD v39c(0x24)
    0x39f: v39f(0x7f2) = CONST 
    0x3a2: JUMP v39f(0x7f2)

    Begin block 0x7f2
    prev=[0x38b], succ=[0x812]
    =================================
    0x7f3: v7f3 = CALLER 
    0x7f4: v7f4(0x0) = CONST 
    0x7f8: MSTORE v7f4(0x0), v7f3
    0x7f9: v7f9(0x8) = CONST 
    0x7fb: v7fb(0x20) = CONST 
    0x7fd: MSTORE v7fb(0x20), v7f9(0x8)
    0x7fe: v7fe(0x40) = CONST 
    0x801: v801 = SHA3 v7f4(0x0), v7fe(0x40)
    0x802: v802 = SLOAD v801
    0x803: v803(0x812) = CONST 
    0x808: v808(0xffffffff) = CONST 
    0x80d: v80d(0xb3e) = CONST 
    0x810: v810(0xb3e) = AND v80d(0xb3e), v808(0xffffffff)
    0x811: v811_0 = CALLPRIVATE v810(0xb3e), v39e, v802, v803(0x812)

    Begin block 0x812
    prev=[0x7f2], succ=[0x844]
    =================================
    0x813: v813 = CALLER 
    0x814: v814(0x0) = CONST 
    0x818: MSTORE v814(0x0), v813
    0x819: v819(0x8) = CONST 
    0x81b: v81b(0x20) = CONST 
    0x81d: MSTORE v81b(0x20), v819(0x8)
    0x81e: v81e(0x40) = CONST 
    0x822: v822 = SHA3 v814(0x0), v81e(0x40)
    0x826: SSTORE v822, v811_0
    0x827: v827(0x1) = CONST 
    0x829: v829(0xa0) = CONST 
    0x82b: v82b(0x2) = CONST 
    0x82d: v82d(0x10000000000000000000000000000000000000000) = EXP v82b(0x2), v829(0xa0)
    0x82e: v82e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v82d(0x10000000000000000000000000000000000000000), v827(0x1)
    0x830: v830 = AND v39b, v82e(0xffffffffffffffffffffffffffffffffffffffff)
    0x832: MSTORE v814(0x0), v830
    0x833: v833 = SHA3 v814(0x0), v81e(0x40)
    0x834: v834 = SLOAD v833
    0x835: v835(0x844) = CONST 
    0x83a: v83a(0xffffffff) = CONST 
    0x83f: v83f(0xb53) = CONST 
    0x842: v842(0xb53) = AND v83f(0xb53), v83a(0xffffffff)
    0x843: v843_0 = CALLPRIVATE v842(0xb53), v39e, v834, v835(0x844)

    Begin block 0x844
    prev=[0x812], succ=[0xd433]
    =================================
    0x845: v845(0x1) = CONST 
    0x847: v847(0xa0) = CONST 
    0x849: v849(0x2) = CONST 
    0x84b: v84b(0x10000000000000000000000000000000000000000) = EXP v849(0x2), v847(0xa0)
    0x84c: v84c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v84b(0x10000000000000000000000000000000000000000), v845(0x1)
    0x84e: v84e = AND v39b, v84c(0xffffffffffffffffffffffffffffffffffffffff)
    0x84f: v84f(0x0) = CONST 
    0x853: MSTORE v84f(0x0), v84e
    0x854: v854(0x8) = CONST 
    0x856: v856(0x20) = CONST 
    0x85a: MSTORE v856(0x20), v854(0x8)
    0x85b: v85b(0x40) = CONST 
    0x860: v860 = SHA3 v84f(0x0), v85b(0x40)
    0x864: SSTORE v860, v843_0
    0x866: v866 = MLOAD v85b(0x40)
    0x869: MSTORE v866, v39e
    0x86b: v86b = MLOAD v85b(0x40)
    0x86e: v86e = CALLER 
    0x870: v870(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x894: v894 = SUB v866, v86b
    0x897: v897 = ADD v856(0x20), v894
    0x899: LOG3 v86b, v897, v870(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v86e, v84e
    0x89b: v89b(0x1) = CONST 
    0x8a1: JUMP v38d(0xd433)

    Begin block 0xd433
    prev=[0x844], succ=[]
    =================================
    0xd434: vd434(0x40) = CONST 
    0xd437: vd437 = MLOAD vd434(0x40)
    0xd439: vd439 = ISZERO v89b(0x1)
    0xd43a: vd43a = ISZERO vd439
    0xd43c: MSTORE vd437, vd43a
    0xd43d: vd43d = MLOAD vd434(0x40)
    0xd441: vd441 = SUB vd437, vd43d
    0xd442: vd442(0x20) = CONST 
    0xd444: vd444 = ADD vd442(0x20), vd441
    0xd446: RETURN vd43d, vd444

}

function approveAndCall(address,uint256,bytes)() public {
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
    prev=[0x3a3], succ=[0x8a2]
    =================================
    0x3b1: v3b1(0x40) = CONST 
    0x3b4: v3b4 = MLOAD v3b1(0x40)
    0x3b5: v3b5(0x20) = CONST 
    0x3b7: v3b7(0x4) = CONST 
    0x3b9: v3b9(0x44) = CONST 
    0x3bb: v3bb = CALLDATALOAD v3b9(0x44)
    0x3be: v3be = ADD v3bb, v3b7(0x4)
    0x3bf: v3bf = CALLDATALOAD v3be
    0x3c0: v3c0(0x1f) = CONST 
    0x3c3: v3c3 = ADD v3bf, v3c0(0x1f)
    0x3c6: v3c6 = DIV v3c3, v3b5(0x20)
    0x3c8: v3c8 = MUL v3b5(0x20), v3c6
    0x3ca: v3ca = ADD v3b4, v3c8
    0x3cc: v3cc = ADD v3b5(0x20), v3ca
    0x3cf: MSTORE v3b1(0x40), v3cc
    0x3d2: MSTORE v3b4, v3bf
    0x3d3: v3d3(0xd466) = CONST 
    0x3d8: v3d8 = CALLDATALOAD v3b7(0x4)
    0x3d9: v3d9(0x1) = CONST 
    0x3db: v3db(0xa0) = CONST 
    0x3dd: v3dd(0x2) = CONST 
    0x3df: v3df(0x10000000000000000000000000000000000000000) = EXP v3dd(0x2), v3db(0xa0)
    0x3e0: v3e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3df(0x10000000000000000000000000000000000000000), v3d9(0x1)
    0x3e1: v3e1 = AND v3e0(0xffffffffffffffffffffffffffffffffffffffff), v3d8
    0x3e3: v3e3(0x24) = CONST 
    0x3e6: v3e6 = CALLDATALOAD v3e3(0x24)
    0x3e8: v3e8 = CALLDATASIZE 
    0x3eb: v3eb(0x64) = CONST 
    0x3ef: v3ef = ADD v3e3(0x24), v3bb
    0x3f5: v3f5 = ADD v3b4, v3b5(0x20)
    0x3fb: CALLDATACOPY v3f5, v3ef, v3bf
    0x400: v400(0x8a2) = CONST 
    0x40b: JUMP v400(0x8a2)

    Begin block 0x8a2
    prev=[0x3af], succ=[0x97a]
    =================================
    0x8a3: v8a3 = CALLER 
    0x8a4: v8a4(0x0) = CONST 
    0x8a8: MSTORE v8a4(0x0), v8a3
    0x8a9: v8a9(0x9) = CONST 
    0x8ab: v8ab(0x20) = CONST 
    0x8af: MSTORE v8ab(0x20), v8a9(0x9)
    0x8b0: v8b0(0x40) = CONST 
    0x8b4: v8b4 = SHA3 v8a4(0x0), v8b0(0x40)
    0x8b5: v8b5(0x1) = CONST 
    0x8b7: v8b7(0xa0) = CONST 
    0x8b9: v8b9(0x2) = CONST 
    0x8bb: v8bb(0x10000000000000000000000000000000000000000) = EXP v8b9(0x2), v8b7(0xa0)
    0x8bc: v8bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8bb(0x10000000000000000000000000000000000000000), v8b5(0x1)
    0x8be: v8be = AND v3e1, v8bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c1: MSTORE v8a4(0x0), v8be
    0x8c4: MSTORE v8ab(0x20), v8b4
    0x8c7: v8c7 = SHA3 v8a4(0x0), v8b0(0x40)
    0x8ca: SSTORE v8c7, v3e6
    0x8cc: v8cc = MLOAD v8b0(0x40)
    0x8cf: MSTORE v8cc, v3e6
    0x8d1: v8d1 = MLOAD v8b0(0x40)
    0x8d8: v8d8(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x8fc: v8fc = SUB v8cc, v8d1
    0x8fd: v8fd = ADD v8fc, v8ab(0x20)
    0x8ff: LOG3 v8d1, v8fd, v8d8(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v8a3, v8be
    0x900: v900(0x40) = CONST 
    0x902: v902 = MLOAD v900(0x40)
    0x903: v903(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = CONST 
    0x925: MSTORE v902, v903(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x926: v926 = CALLER 
    0x927: v927(0x4) = CONST 
    0x92a: v92a = ADD v902, v927(0x4)
    0x92d: MSTORE v92a, v926
    0x92e: v92e(0x24) = CONST 
    0x931: v931 = ADD v902, v92e(0x24)
    0x934: MSTORE v931, v3e6
    0x935: v935 = ADDRESS 
    0x936: v936(0x44) = CONST 
    0x939: v939 = ADD v902, v936(0x44)
    0x93c: MSTORE v939, v935
    0x93d: v93d(0x80) = CONST 
    0x93f: v93f(0x64) = CONST 
    0x942: v942 = ADD v902, v93f(0x64)
    0x945: MSTORE v942, v93d(0x80)
    0x947: v947 = MLOAD v3b4
    0x948: v948(0x84) = CONST 
    0x94b: v94b = ADD v902, v948(0x84)
    0x94c: MSTORE v94b, v947
    0x94e: v94e = MLOAD v3b4
    0x94f: v94f(0x1) = CONST 
    0x951: v951(0xa0) = CONST 
    0x953: v953(0x2) = CONST 
    0x955: v955(0x10000000000000000000000000000000000000000) = EXP v953(0x2), v951(0xa0)
    0x956: v956(0xffffffffffffffffffffffffffffffffffffffff) = SUB v955(0x10000000000000000000000000000000000000000), v94f(0x1)
    0x958: v958 = AND v3e1, v956(0xffffffffffffffffffffffffffffffffffffffff)
    0x95a: v95a(0x8f4ffcb1) = CONST 
    0x96a: v96a(0xa4) = CONST 
    0x96e: v96e = ADD v902, v96a(0xa4)
    0x970: v970(0x20) = CONST 
    0x973: v973 = ADD v3b4, v970(0x20)
    0x978: v978(0x0) = CONST 
    0x493c: v493c(0x97a) = CONST 
    0x495c: JUMP v493c(0x97a)

    Begin block 0x97a
    prev=[0x8a2, 0x983], succ=[0x983, 0x992]
    =================================
    0x97a_0x0: v97a_0 = PHI v978(0x0), v98d
    0x97d: v97d = LT v97a_0, v94e
    0x97e: v97e = ISZERO v97d
    0x97f: v97f(0x992) = CONST 
    0x982: JUMPI v97f(0x992), v97e

    Begin block 0x983
    prev=[0x97a], succ=[0x97a]
    =================================
    0x983_0x0: v983_0 = PHI v978(0x0), v98d
    0x985: v985 = ADD v983_0, v973
    0x986: v986 = MLOAD v985
    0x989: v989 = ADD v983_0, v96e
    0x98a: MSTORE v989, v986
    0x98b: v98b(0x20) = CONST 
    0x98d: v98d = ADD v98b(0x20), v983_0
    0x98e: v98e(0x97a) = CONST 
    0x991: JUMP v98e(0x97a)

    Begin block 0x992
    prev=[0x97a], succ=[0x9a6, 0x9bf]
    =================================
    0x99b: v99b = ADD v94e, v96e
    0x99d: v99d(0x1f) = CONST 
    0x99f: v99f = AND v99d(0x1f), v94e
    0x9a1: v9a1 = ISZERO v99f
    0x9a2: v9a2(0x9bf) = CONST 
    0x9a5: JUMPI v9a2(0x9bf), v9a1

    Begin block 0x9a6
    prev=[0x992], succ=[0x9bf]
    =================================
    0x9a8: v9a8 = SUB v99b, v99f
    0x9aa: v9aa = MLOAD v9a8
    0x9ab: v9ab(0x1) = CONST 
    0x9ae: v9ae(0x20) = CONST 
    0x9b0: v9b0 = SUB v9ae(0x20), v99f
    0x9b1: v9b1(0x100) = CONST 
    0x9b4: v9b4 = EXP v9b1(0x100), v9b0
    0x9b5: v9b5 = SUB v9b4, v9ab(0x1)
    0x9b6: v9b6 = NOT v9b5
    0x9b7: v9b7 = AND v9b6, v9aa
    0x9b9: MSTORE v9a8, v9b7
    0x9ba: v9ba(0x20) = CONST 
    0x9bc: v9bc = ADD v9ba(0x20), v9a8
    0x533c: v533c(0x9bf) = CONST 
    0x535c: JUMP v533c(0x9bf)

    Begin block 0x9bf
    prev=[0x992, 0x9a6], succ=[0x9dd, 0x9e1]
    =================================
    0x9bf_0x1: v9bf_1 = PHI v99b, v9bc
    0x9c8: v9c8(0x0) = CONST 
    0x9ca: v9ca(0x40) = CONST 
    0x9cc: v9cc = MLOAD v9ca(0x40)
    0x9cf: v9cf = SUB v9bf_1, v9cc
    0x9d1: v9d1(0x0) = CONST 
    0x9d5: v9d5 = EXTCODESIZE v958
    0x9d6: v9d6 = ISZERO v9d5
    0x9d8: v9d8 = ISZERO v9d6
    0x9d9: v9d9(0x9e1) = CONST 
    0x9dc: JUMPI v9d9(0x9e1), v9d8

    Begin block 0x9dd
    prev=[0x9bf], succ=[]
    =================================
    0x9dd: v9dd(0x0) = CONST 
    0x9e0: REVERT v9dd(0x0), v9dd(0x0)

    Begin block 0x9e1
    prev=[0x9bf], succ=[0x9ec, 0x9f5]
    =================================
    0x9e3: v9e3 = GAS 
    0x9e4: v9e4 = CALL v9e3, v958, v9d1(0x0), v9cc, v9cf, v9cc, v9c8(0x0)
    0x9e5: v9e5 = ISZERO v9e4
    0x9e7: v9e7 = ISZERO v9e5
    0x9e8: v9e8(0x9f5) = CONST 
    0x9eb: JUMPI v9e8(0x9f5), v9e7

    Begin block 0x9ec
    prev=[0x9e1], succ=[]
    =================================
    0x9ec: v9ec = RETURNDATASIZE 
    0x9ed: v9ed(0x0) = CONST 
    0x9f0: RETURNDATACOPY v9ed(0x0), v9ed(0x0), v9ec
    0x9f1: v9f1 = RETURNDATASIZE 
    0x9f2: v9f2(0x0) = CONST 
    0x9f4: REVERT v9f2(0x0), v9f1

    Begin block 0x9f5
    prev=[0x9e1], succ=[0xd466]
    =================================
    0x9f7: v9f7(0x1) = CONST 
    0xa02: JUMP v3d3(0xd466)

    Begin block 0xd466
    prev=[0x9f5], succ=[]
    =================================
    0xd467: vd467(0x40) = CONST 
    0xd46a: vd46a = MLOAD vd467(0x40)
    0xd46c: vd46c = ISZERO v9f7(0x1)
    0xd46d: vd46d = ISZERO vd46c
    0xd46f: MSTORE vd46a, vd46d
    0xd470: vd470 = MLOAD vd467(0x40)
    0xd474: vd474 = SUB vd46a, vd470
    0xd475: vd475(0x20) = CONST 
    0xd477: vd477 = ADD vd475(0x20), vd474
    0xd479: RETURN vd470, vd477

}

function newOwner()() public {
    Begin block 0x40c
    prev=[], succ=[0x414, 0x418]
    =================================
    0x40d: v40d = CALLVALUE 
    0x40f: v40f = ISZERO v40d
    0x410: v410(0x418) = CONST 
    0x413: JUMPI v410(0x418), v40f

    Begin block 0x414
    prev=[0x40c], succ=[]
    =================================
    0x414: v414(0x0) = CONST 
    0x417: REVERT v414(0x0), v414(0x0)

    Begin block 0x418
    prev=[0x40c], succ=[0xa03]
    =================================
    0x41a: v41a(0xd499) = CONST 
    0x41d: v41d(0xa03) = CONST 
    0x420: JUMP v41d(0xa03)

    Begin block 0xa03
    prev=[0x418], succ=[0xd499]
    =================================
    0xa04: va04(0x1) = CONST 
    0xa06: va06 = SLOAD va04(0x1)
    0xa07: va07(0x1) = CONST 
    0xa09: va09(0xa0) = CONST 
    0xa0b: va0b(0x2) = CONST 
    0xa0d: va0d(0x10000000000000000000000000000000000000000) = EXP va0b(0x2), va09(0xa0)
    0xa0e: va0e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va0d(0x10000000000000000000000000000000000000000), va07(0x1)
    0xa0f: va0f = AND va0e(0xffffffffffffffffffffffffffffffffffffffff), va06
    0xa11: JUMP v41a(0xd499)

    Begin block 0xd499
    prev=[0xa03], succ=[]
    =================================
    0xd49a: vd49a(0x40) = CONST 
    0xd49d: vd49d = MLOAD vd49a(0x40)
    0xd49e: vd49e(0x1) = CONST 
    0xd4a0: vd4a0(0xa0) = CONST 
    0xd4a2: vd4a2(0x2) = CONST 
    0xd4a4: vd4a4(0x10000000000000000000000000000000000000000) = EXP vd4a2(0x2), vd4a0(0xa0)
    0xd4a5: vd4a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd4a4(0x10000000000000000000000000000000000000000), vd49e(0x1)
    0xd4a8: vd4a8 = AND va0f, vd4a5(0xffffffffffffffffffffffffffffffffffffffff)
    0xd4aa: MSTORE vd49d, vd4a8
    0xd4ab: vd4ab = MLOAD vd49a(0x40)
    0xd4af: vd4af = SUB vd49d, vd4ab
    0xd4b0: vd4b0(0x20) = CONST 
    0xd4b2: vd4b2 = ADD vd4b0(0x20), vd4af
    0xd4b4: RETURN vd4ab, vd4b2

}

function transferAnyERC20Token(address,uint256)() public {
    Begin block 0x421
    prev=[], succ=[0x429, 0x42d]
    =================================
    0x422: v422 = CALLVALUE 
    0x424: v424 = ISZERO v422
    0x425: v425(0x42d) = CONST 
    0x428: JUMPI v425(0x42d), v424

    Begin block 0x429
    prev=[0x421], succ=[]
    =================================
    0x429: v429(0x0) = CONST 
    0x42c: REVERT v429(0x0), v429(0x0)

    Begin block 0x42d
    prev=[0x421], succ=[0xa12]
    =================================
    0x42f: v42f(0xd4d4) = CONST 
    0x432: v432(0x1) = CONST 
    0x434: v434(0xa0) = CONST 
    0x436: v436(0x2) = CONST 
    0x438: v438(0x10000000000000000000000000000000000000000) = EXP v436(0x2), v434(0xa0)
    0x439: v439(0xffffffffffffffffffffffffffffffffffffffff) = SUB v438(0x10000000000000000000000000000000000000000), v432(0x1)
    0x43a: v43a(0x4) = CONST 
    0x43c: v43c = CALLDATALOAD v43a(0x4)
    0x43d: v43d = AND v43c, v439(0xffffffffffffffffffffffffffffffffffffffff)
    0x43e: v43e(0x24) = CONST 
    0x440: v440 = CALLDATALOAD v43e(0x24)
    0x441: v441(0xa12) = CONST 
    0x444: JUMP v441(0xa12)

    Begin block 0xa12
    prev=[0x42d], succ=[0xa26, 0xa2a]
    =================================
    0xa13: va13(0x0) = CONST 
    0xa16: va16 = SLOAD va13(0x0)
    0xa17: va17(0x1) = CONST 
    0xa19: va19(0xa0) = CONST 
    0xa1b: va1b(0x2) = CONST 
    0xa1d: va1d(0x10000000000000000000000000000000000000000) = EXP va1b(0x2), va19(0xa0)
    0xa1e: va1e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va1d(0x10000000000000000000000000000000000000000), va17(0x1)
    0xa1f: va1f = AND va1e(0xffffffffffffffffffffffffffffffffffffffff), va16
    0xa20: va20 = CALLER 
    0xa21: va21 = EQ va20, va1f
    0xa22: va22(0xa2a) = CONST 
    0xa25: JUMPI va22(0xa2a), va21

    Begin block 0xa26
    prev=[0xa12], succ=[]
    =================================
    0xa26: va26(0x0) = CONST 
    0xa29: REVERT va26(0x0), va26(0x0)

    Begin block 0xa2a
    prev=[0xa12], succ=[0xa96, 0xa9a]
    =================================
    0xa2b: va2b(0x0) = CONST 
    0xa2e: va2e = SLOAD va2b(0x0)
    0xa2f: va2f(0x40) = CONST 
    0xa32: va32 = MLOAD va2f(0x40)
    0xa33: va33(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0xa55: MSTORE va32, va33(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xa56: va56(0x1) = CONST 
    0xa58: va58(0xa0) = CONST 
    0xa5a: va5a(0x2) = CONST 
    0xa5c: va5c(0x10000000000000000000000000000000000000000) = EXP va5a(0x2), va58(0xa0)
    0xa5d: va5d(0xffffffffffffffffffffffffffffffffffffffff) = SUB va5c(0x10000000000000000000000000000000000000000), va56(0x1)
    0xa60: va60 = AND va5d(0xffffffffffffffffffffffffffffffffffffffff), va2e
    0xa61: va61(0x4) = CONST 
    0xa64: va64 = ADD va32, va61(0x4)
    0xa65: MSTORE va64, va60
    0xa66: va66(0x24) = CONST 
    0xa69: va69 = ADD va32, va66(0x24)
    0xa6c: MSTORE va69, v440
    0xa6e: va6e = MLOAD va2f(0x40)
    0xa71: va71 = AND v43d, va5d(0xffffffffffffffffffffffffffffffffffffffff)
    0xa73: va73(0xa9059cbb) = CONST 
    0xa79: va79(0x44) = CONST 
    0xa7d: va7d = ADD va32, va79(0x44)
    0xa7f: va7f(0x20) = CONST 
    0xa85: va85 = SUB va32, va6e
    0xa88: va88 = ADD va79(0x44), va85
    0xa8e: va8e = EXTCODESIZE va71
    0xa8f: va8f = ISZERO va8e
    0xa91: va91 = ISZERO va8f
    0xa92: va92(0xa9a) = CONST 
    0xa95: JUMPI va92(0xa9a), va91

    Begin block 0xa96
    prev=[0xa2a], succ=[]
    =================================
    0xa96: va96(0x0) = CONST 
    0xa99: REVERT va96(0x0), va96(0x0)

    Begin block 0xa9a
    prev=[0xa2a], succ=[0xaa5, 0xaae]
    =================================
    0xa9c: va9c = GAS 
    0xa9d: va9d = CALL va9c, va71, va2b(0x0), va6e, va88, va6e, va7f(0x20)
    0xa9e: va9e = ISZERO va9d
    0xaa0: vaa0 = ISZERO va9e
    0xaa1: vaa1(0xaae) = CONST 
    0xaa4: JUMPI vaa1(0xaae), vaa0

    Begin block 0xaa5
    prev=[0xa9a], succ=[]
    =================================
    0xaa5: vaa5 = RETURNDATASIZE 
    0xaa6: vaa6(0x0) = CONST 
    0xaa9: RETURNDATACOPY vaa6(0x0), vaa6(0x0), vaa5
    0xaaa: vaaa = RETURNDATASIZE 
    0xaab: vaab(0x0) = CONST 
    0xaad: REVERT vaab(0x0), vaaa

    Begin block 0xaae
    prev=[0xa9a], succ=[0xac0, 0xac4]
    =================================
    0xab3: vab3(0x40) = CONST 
    0xab5: vab5 = MLOAD vab3(0x40)
    0xab6: vab6 = RETURNDATASIZE 
    0xab7: vab7(0x20) = CONST 
    0xaba: vaba = LT vab6, vab7(0x20)
    0xabb: vabb = ISZERO vaba
    0xabc: vabc(0xac4) = CONST 
    0xabf: JUMPI vabc(0xac4), vabb

    Begin block 0xac0
    prev=[0xaae], succ=[]
    =================================
    0xac0: vac0(0x0) = CONST 
    0xac3: REVERT vac0(0x0), vac0(0x0)

    Begin block 0xac4
    prev=[0xaae], succ=[0xd4d4]
    =================================
    0xac6: vac6 = MLOAD vab5
    0xacc: JUMP v42f(0xd4d4)

    Begin block 0xd4d4
    prev=[0xac4], succ=[]
    =================================
    0xd4d5: vd4d5(0x40) = CONST 
    0xd4d8: vd4d8 = MLOAD vd4d5(0x40)
    0xd4da: vd4da = ISZERO vac6
    0xd4db: vd4db = ISZERO vd4da
    0xd4dd: MSTORE vd4d8, vd4db
    0xd4de: vd4de = MLOAD vd4d5(0x40)
    0xd4e2: vd4e2 = SUB vd4d8, vd4de
    0xd4e3: vd4e3(0x20) = CONST 
    0xd4e5: vd4e5 = ADD vd4e3(0x20), vd4e2
    0xd4e7: RETURN vd4de, vd4e5

}

function allowance(address,address)() public {
    Begin block 0x445
    prev=[], succ=[0x44d, 0x451]
    =================================
    0x446: v446 = CALLVALUE 
    0x448: v448 = ISZERO v446
    0x449: v449(0x451) = CONST 
    0x44c: JUMPI v449(0x451), v448

    Begin block 0x44d
    prev=[0x445], succ=[]
    =================================
    0x44d: v44d(0x0) = CONST 
    0x450: REVERT v44d(0x0), v44d(0x0)

    Begin block 0x451
    prev=[0x445], succ=[0xacd]
    =================================
    0x453: v453(0xd507) = CONST 
    0x456: v456(0x1) = CONST 
    0x458: v458(0xa0) = CONST 
    0x45a: v45a(0x2) = CONST 
    0x45c: v45c(0x10000000000000000000000000000000000000000) = EXP v45a(0x2), v458(0xa0)
    0x45d: v45d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v45c(0x10000000000000000000000000000000000000000), v456(0x1)
    0x45e: v45e(0x4) = CONST 
    0x460: v460 = CALLDATALOAD v45e(0x4)
    0x462: v462 = AND v45d(0xffffffffffffffffffffffffffffffffffffffff), v460
    0x464: v464(0x24) = CONST 
    0x466: v466 = CALLDATALOAD v464(0x24)
    0x467: v467 = AND v466, v45d(0xffffffffffffffffffffffffffffffffffffffff)
    0x468: v468(0xacd) = CONST 
    0x46b: JUMP v468(0xacd)

    Begin block 0xacd
    prev=[0x451], succ=[0xd507]
    =================================
    0xace: vace(0x1) = CONST 
    0xad0: vad0(0xa0) = CONST 
    0xad2: vad2(0x2) = CONST 
    0xad4: vad4(0x10000000000000000000000000000000000000000) = EXP vad2(0x2), vad0(0xa0)
    0xad5: vad5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vad4(0x10000000000000000000000000000000000000000), vace(0x1)
    0xad8: vad8 = AND vad5(0xffffffffffffffffffffffffffffffffffffffff), v462
    0xad9: vad9(0x0) = CONST 
    0xadd: MSTORE vad9(0x0), vad8
    0xade: vade(0x9) = CONST 
    0xae0: vae0(0x20) = CONST 
    0xae4: MSTORE vae0(0x20), vade(0x9)
    0xae5: vae5(0x40) = CONST 
    0xae9: vae9 = SHA3 vad9(0x0), vae5(0x40)
    0xaed: vaed = AND vad5(0xffffffffffffffffffffffffffffffffffffffff), v467
    0xaef: MSTORE vad9(0x0), vaed
    0xaf3: MSTORE vae0(0x20), vae9
    0xaf4: vaf4 = SHA3 vad9(0x0), vae5(0x40)
    0xaf5: vaf5 = SLOAD vaf4
    0xaf7: JUMP v453(0xd507)

    Begin block 0xd507
    prev=[0xacd], succ=[]
    =================================
    0xd508: vd508(0x40) = CONST 
    0xd50b: vd50b = MLOAD vd508(0x40)
    0xd50e: MSTORE vd50b, vaf5
    0xd50f: vd50f = MLOAD vd508(0x40)
    0xd513: vd513 = SUB vd50b, vd50f
    0xd514: vd514(0x20) = CONST 
    0xd516: vd516 = ADD vd514(0x20), vd513
    0xd518: RETURN vd50f, vd516

}

function transferOwnership(address)() public {
    Begin block 0x46c
    prev=[], succ=[0x474, 0x478]
    =================================
    0x46d: v46d = CALLVALUE 
    0x46f: v46f = ISZERO v46d
    0x470: v470(0x478) = CONST 
    0x473: JUMPI v470(0x478), v46f

    Begin block 0x474
    prev=[0x46c], succ=[]
    =================================
    0x474: v474(0x0) = CONST 
    0x477: REVERT v474(0x0), v474(0x0)

    Begin block 0x478
    prev=[0x46c], succ=[0xaf8]
    =================================
    0x47a: v47a(0xd538) = CONST 
    0x47d: v47d(0x1) = CONST 
    0x47f: v47f(0xa0) = CONST 
    0x481: v481(0x2) = CONST 
    0x483: v483(0x10000000000000000000000000000000000000000) = EXP v481(0x2), v47f(0xa0)
    0x484: v484(0xffffffffffffffffffffffffffffffffffffffff) = SUB v483(0x10000000000000000000000000000000000000000), v47d(0x1)
    0x485: v485(0x4) = CONST 
    0x487: v487 = CALLDATALOAD v485(0x4)
    0x488: v488 = AND v487, v484(0xffffffffffffffffffffffffffffffffffffffff)
    0x489: v489(0xaf8) = CONST 
    0x48c: JUMP v489(0xaf8)

    Begin block 0xaf8
    prev=[0x478], succ=[0xb0b, 0xb0f]
    =================================
    0xaf9: vaf9(0x0) = CONST 
    0xafb: vafb = SLOAD vaf9(0x0)
    0xafc: vafc(0x1) = CONST 
    0xafe: vafe(0xa0) = CONST 
    0xb00: vb00(0x2) = CONST 
    0xb02: vb02(0x10000000000000000000000000000000000000000) = EXP vb00(0x2), vafe(0xa0)
    0xb03: vb03(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb02(0x10000000000000000000000000000000000000000), vafc(0x1)
    0xb04: vb04 = AND vb03(0xffffffffffffffffffffffffffffffffffffffff), vafb
    0xb05: vb05 = CALLER 
    0xb06: vb06 = EQ vb05, vb04
    0xb07: vb07(0xb0f) = CONST 
    0xb0a: JUMPI vb07(0xb0f), vb06

    Begin block 0xb0b
    prev=[0xaf8], succ=[]
    =================================
    0xb0b: vb0b(0x0) = CONST 
    0xb0e: REVERT vb0b(0x0), vb0b(0x0)

    Begin block 0xb0f
    prev=[0xaf8], succ=[0xd538]
    =================================
    0xb10: vb10(0x1) = CONST 
    0xb13: vb13 = SLOAD vb10(0x1)
    0xb14: vb14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb29: vb29(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb14(0xffffffffffffffffffffffffffffffffffffffff)
    0xb2a: vb2a = AND vb29(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb13
    0xb2b: vb2b(0x1) = CONST 
    0xb2d: vb2d(0xa0) = CONST 
    0xb2f: vb2f(0x2) = CONST 
    0xb31: vb31(0x10000000000000000000000000000000000000000) = EXP vb2f(0x2), vb2d(0xa0)
    0xb32: vb32(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb31(0x10000000000000000000000000000000000000000), vb2b(0x1)
    0xb36: vb36 = AND vb32(0xffffffffffffffffffffffffffffffffffffffff), v488
    0xb3a: vb3a = OR vb36, vb2a
    0xb3c: SSTORE vb10(0x1), vb3a
    0xb3d: JUMP v47a(0xd538)

    Begin block 0xd538
    prev=[0xb0f], succ=[]
    =================================
    0xd539: STOP 

}

function 0x48d(v48darg0) private {
    Begin block 0x48d
    prev=[], succ=[0x4cd, 0xd559]
    =================================
    0x48e: v48e(0x3) = CONST 
    0x491: v491 = SLOAD v48e(0x3)
    0x492: v492(0x40) = CONST 
    0x495: v495 = MLOAD v492(0x40)
    0x496: v496(0x20) = CONST 
    0x498: v498(0x2) = CONST 
    0x49a: v49a(0x1) = CONST 
    0x49d: v49d = AND v491, v49a(0x1)
    0x49e: v49e = ISZERO v49d
    0x49f: v49f(0x100) = CONST 
    0x4a2: v4a2 = MUL v49f(0x100), v49e
    0x4a3: v4a3(0x0) = CONST 
    0x4a5: v4a5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v4a3(0x0)
    0x4a6: v4a6 = ADD v4a5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v4a2
    0x4a9: v4a9 = AND v491, v4a6
    0x4ad: v4ad = DIV v4a9, v498(0x2)
    0x4ae: v4ae(0x1f) = CONST 
    0x4b1: v4b1 = ADD v4ad, v4ae(0x1f)
    0x4b4: v4b4 = DIV v4b1, v496(0x20)
    0x4b6: v4b6 = MUL v496(0x20), v4b4
    0x4b8: v4b8 = ADD v495, v4b6
    0x4ba: v4ba = ADD v496(0x20), v4b8
    0x4bd: MSTORE v492(0x40), v4ba
    0x4c0: MSTORE v495, v4ad
    0x4c4: v4c4 = ADD v495, v496(0x20)
    0x4c8: v4c8 = ISZERO v4ad
    0x4c9: v4c9(0xd559) = CONST 
    0x4cc: JUMPI v4c9(0xd559), v4c8

    Begin block 0x4cd
    prev=[0x48d], succ=[0x4d5, 0x4e80x48d]
    =================================
    0x4ce: v4ce(0x1f) = CONST 
    0x4d0: v4d0 = LT v4ce(0x1f), v4ad
    0x4d1: v4d1(0x4e8) = CONST 
    0x4d4: JUMPI v4d1(0x4e8), v4d0

    Begin block 0x4d5
    prev=[0x4cd], succ=[0xd580]
    =================================
    0x4d5: v4d5(0x100) = CONST 
    0x4da: v4da = SLOAD v48e(0x3)
    0x4db: v4db = DIV v4da, v4d5(0x100)
    0x4dc: v4dc = MUL v4db, v4d5(0x100)
    0x4de: MSTORE v4c4, v4dc
    0x4e0: v4e0(0x20) = CONST 
    0x4e2: v4e2 = ADD v4e0(0x20), v4c4
    0x4e4: v4e4(0xd580) = CONST 
    0x4e7: JUMP v4e4(0xd580)

    Begin block 0xd580
    prev=[0x4d5], succ=[]
    =================================
    0xd587: RETURNPRIVATE v48darg0, v495, v48darg0

    Begin block 0x4e80x48d
    prev=[0x4cd], succ=[0x4f60x48d]
    =================================
    0x4ea0x48d: v48d4ea = ADD v4c4, v4ad
    0x4ed0x48d: v48d4ed(0x0) = CONST 
    0x4ef0x48d: MSTORE v48d4ed(0x0), v48e(0x3)
    0x4f00x48d: v48d4f0(0x20) = CONST 
    0x4f20x48d: v48d4f2(0x0) = CONST 
    0x4f40x48d: v48d4f4 = SHA3 v48d4f2(0x0), v48d4f0(0x20)
    0x2b3c0x48d: v48d2b3c(0x4f6) = CONST 
    0x2b5c0x48d: JUMP v48d2b3c(0x4f6)

    Begin block 0x4f60x48d
    prev=[0x4f60x48d, 0x4e80x48d], succ=[0x4f60x48d, 0x50a0x48d]
    =================================
    0x4f60x48d_0x0: v4f648d_0 = PHI v4c4, v48d502
    0x4f60x48d_0x1: v4f648d_1 = PHI v48d4f4, v48d4fe
    0x4f80x48d: v48d4f8 = SLOAD v4f648d_1
    0x4fa0x48d: MSTORE v4f648d_0, v48d4f8
    0x4fc0x48d: v48d4fc(0x1) = CONST 
    0x4fe0x48d: v48d4fe = ADD v48d4fc(0x1), v4f648d_1
    0x5000x48d: v48d500(0x20) = CONST 
    0x5020x48d: v48d502 = ADD v48d500(0x20), v4f648d_0
    0x5050x48d: v48d505 = GT v48d4ea, v48d502
    0x5060x48d: v48d506(0x4f6) = CONST 
    0x5090x48d: JUMPI v48d506(0x4f6), v48d505

    Begin block 0x50a0x48d
    prev=[0x4f60x48d], succ=[0xd61a0x48d]
    =================================
    0x50c0x48d: v48d50c = SUB v48d502, v48d4ea
    0x50d0x48d: v48d50d(0x1f) = CONST 
    0x50f0x48d: v48d50f = AND v48d50d(0x1f), v48d50c
    0x5110x48d: v48d511 = ADD v48d4ea, v48d50f
    0x353c0x48d: v48d353c(0xd61a) = CONST 
    0x355c0x48d: JUMP v48d353c(0xd61a)

    Begin block 0xd61a0x48d
    prev=[0x50a0x48d], succ=[]
    =================================
    0xd6210x48d: RETURNPRIVATE v48darg0, v495, v48darg0

    Begin block 0xd559
    prev=[0x48d], succ=[]
    =================================
    0xd560: RETURNPRIVATE v48darg0, v495, v48darg0

}

function 0x51b(v51barg0, v51barg1, v51barg2) private {
    Begin block 0x51b
    prev=[], succ=[0xd641]
    =================================
    0x51c: v51c = CALLER 
    0x51d: v51d(0x0) = CONST 
    0x521: MSTORE v51d(0x0), v51c
    0x522: v522(0x9) = CONST 
    0x524: v524(0x20) = CONST 
    0x528: MSTORE v524(0x20), v522(0x9)
    0x529: v529(0x40) = CONST 
    0x52d: v52d = SHA3 v51d(0x0), v529(0x40)
    0x52e: v52e(0x1) = CONST 
    0x530: v530(0xa0) = CONST 
    0x532: v532(0x2) = CONST 
    0x534: v534(0x10000000000000000000000000000000000000000) = EXP v532(0x2), v530(0xa0)
    0x535: v535(0xffffffffffffffffffffffffffffffffffffffff) = SUB v534(0x10000000000000000000000000000000000000000), v52e(0x1)
    0x537: v537 = AND v51barg1, v535(0xffffffffffffffffffffffffffffffffffffffff)
    0x53a: MSTORE v51d(0x0), v537
    0x53d: MSTORE v524(0x20), v52d
    0x540: v540 = SHA3 v51d(0x0), v529(0x40)
    0x543: SSTORE v540, v51barg0
    0x545: v545 = MLOAD v529(0x40)
    0x548: MSTORE v545, v51barg0
    0x54a: v54a = MLOAD v529(0x40)
    0x551: v551(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x575: v575 = SUB v545, v54a
    0x576: v576 = ADD v575, v524(0x20)
    0x578: LOG3 v54a, v576, v551(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v51c, v537
    0x57a: v57a(0x1) = CONST 
    0x3f3c: v3f3c(0xd641) = CONST 
    0x3f5c: JUMP v3f3c(0xd641)

    Begin block 0xd641
    prev=[0x51b], succ=[]
    =================================
    0xd646: RETURNPRIVATE v51barg2, v57a(0x1)

}

function 0x582(v582arg0) private {
    Begin block 0x582
    prev=[], succ=[0x5c0]
    =================================
    0x583: v583(0x0) = CONST 
    0x587: MSTORE v583(0x0), v583(0x0)
    0x588: v588(0x8) = CONST 
    0x58a: v58a(0x20) = CONST 
    0x58c: MSTORE v58a(0x20), v588(0x8)
    0x58d: v58d(0x5eff886ea0ce6ca488a3d6e336d6c0f75f46d19b42c06ce5ee98e42c96d256c7) = CONST 
    0x5ae: v5ae = SLOAD v58d(0x5eff886ea0ce6ca488a3d6e336d6c0f75f46d19b42c06ce5ee98e42c96d256c7)
    0x5af: v5af(0x7) = CONST 
    0x5b1: v5b1 = SLOAD v5af(0x7)
    0x5b2: v5b2(0x5c0) = CONST 
    0x5b6: v5b6(0xffffffff) = CONST 
    0x5bb: v5bb(0xb3e) = CONST 
    0x5be: v5be(0xb3e) = AND v5bb(0xb3e), v5b6(0xffffffff)
    0x5bf: v5bf_0 = CALLPRIVATE v5be(0xb3e), v5ae, v5b1, v5b2(0x5c0)

    Begin block 0x5c0
    prev=[0x582], succ=[]
    =================================
    0x5c4: RETURNPRIVATE v582arg0, v5bf_0

}

function 0x79a(v79aarg0) private {
    Begin block 0x79a
    prev=[], succ=[0x7d7, 0xd5a7]
    =================================
    0x79b: v79b(0x2) = CONST 
    0x79e: v79e = SLOAD v79b(0x2)
    0x79f: v79f(0x40) = CONST 
    0x7a2: v7a2 = MLOAD v79f(0x40)
    0x7a3: v7a3(0x20) = CONST 
    0x7a5: v7a5(0x1) = CONST 
    0x7a8: v7a8 = AND v79e, v7a5(0x1)
    0x7a9: v7a9 = ISZERO v7a8
    0x7aa: v7aa(0x100) = CONST 
    0x7ad: v7ad = MUL v7aa(0x100), v7a9
    0x7ae: v7ae(0x0) = CONST 
    0x7b0: v7b0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v7ae(0x0)
    0x7b1: v7b1 = ADD v7b0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v7ad
    0x7b4: v7b4 = AND v79e, v7b1
    0x7b7: v7b7 = DIV v7b4, v79b(0x2)
    0x7b8: v7b8(0x1f) = CONST 
    0x7bb: v7bb = ADD v7b7, v7b8(0x1f)
    0x7be: v7be = DIV v7bb, v7a3(0x20)
    0x7c0: v7c0 = MUL v7a3(0x20), v7be
    0x7c2: v7c2 = ADD v7a2, v7c0
    0x7c4: v7c4 = ADD v7a3(0x20), v7c2
    0x7c7: MSTORE v79f(0x40), v7c4
    0x7ca: MSTORE v7a2, v7b7
    0x7ce: v7ce = ADD v7a2, v7a3(0x20)
    0x7d2: v7d2 = ISZERO v7b7
    0x7d3: v7d3(0xd5a7) = CONST 
    0x7d6: JUMPI v7d3(0xd5a7), v7d2

    Begin block 0x7d7
    prev=[0x79a], succ=[0x7df, 0x4e80x79a]
    =================================
    0x7d8: v7d8(0x1f) = CONST 
    0x7da: v7da = LT v7d8(0x1f), v7b7
    0x7db: v7db(0x4e8) = CONST 
    0x7de: JUMPI v7db(0x4e8), v7da

    Begin block 0x7df
    prev=[0x7d7], succ=[0xd5ce]
    =================================
    0x7df: v7df(0x100) = CONST 
    0x7e4: v7e4 = SLOAD v79b(0x2)
    0x7e5: v7e5 = DIV v7e4, v7df(0x100)
    0x7e6: v7e6 = MUL v7e5, v7df(0x100)
    0x7e8: MSTORE v7ce, v7e6
    0x7ea: v7ea(0x20) = CONST 
    0x7ec: v7ec = ADD v7ea(0x20), v7ce
    0x7ee: v7ee(0xd5ce) = CONST 
    0x7f1: JUMP v7ee(0xd5ce)

    Begin block 0xd5ce
    prev=[0x7df], succ=[]
    =================================
    0xd5d5: RETURNPRIVATE v79aarg0, v7a2, v79aarg0

    Begin block 0x4e80x79a
    prev=[0x7d7], succ=[0x4f60x79a]
    =================================
    0x4ea0x79a: v79a4ea = ADD v7ce, v7b7
    0x4ed0x79a: v79a4ed(0x0) = CONST 
    0x4ef0x79a: MSTORE v79a4ed(0x0), v79b(0x2)
    0x4f00x79a: v79a4f0(0x20) = CONST 
    0x4f20x79a: v79a4f2(0x0) = CONST 
    0x4f40x79a: v79a4f4 = SHA3 v79a4f2(0x0), v79a4f0(0x20)
    0x2b3c0x79a: v79a2b3c(0x4f6) = CONST 
    0x2b5c0x79a: JUMP v79a2b3c(0x4f6)

    Begin block 0x4f60x79a
    prev=[0x4e80x79a, 0x4f60x79a], succ=[0x4f60x79a, 0x50a0x79a]
    =================================
    0x4f60x79a_0x0: v4f679a_0 = PHI v7ce, v79a502
    0x4f60x79a_0x1: v4f679a_1 = PHI v79a4fe, v79a4f4
    0x4f80x79a: v79a4f8 = SLOAD v4f679a_1
    0x4fa0x79a: MSTORE v4f679a_0, v79a4f8
    0x4fc0x79a: v79a4fc(0x1) = CONST 
    0x4fe0x79a: v79a4fe = ADD v79a4fc(0x1), v4f679a_1
    0x5000x79a: v79a500(0x20) = CONST 
    0x5020x79a: v79a502 = ADD v79a500(0x20), v4f679a_0
    0x5050x79a: v79a505 = GT v79a4ea, v79a502
    0x5060x79a: v79a506(0x4f6) = CONST 
    0x5090x79a: JUMPI v79a506(0x4f6), v79a505

    Begin block 0x50a0x79a
    prev=[0x4f60x79a], succ=[0xd61a0x79a]
    =================================
    0x50c0x79a: v79a50c = SUB v79a502, v79a4ea
    0x50d0x79a: v79a50d(0x1f) = CONST 
    0x50f0x79a: v79a50f = AND v79a50d(0x1f), v79a50c
    0x5110x79a: v79a511 = ADD v79a4ea, v79a50f
    0x353c0x79a: v79a353c(0xd61a) = CONST 
    0x355c0x79a: JUMP v79a353c(0xd61a)

    Begin block 0xd61a0x79a
    prev=[0x50a0x79a], succ=[]
    =================================
    0xd6210x79a: RETURNPRIVATE v79aarg0, v7a2, v79aarg0

    Begin block 0xd5a7
    prev=[0x79a], succ=[]
    =================================
    0xd5ae: RETURNPRIVATE v79aarg0, v7a2, v79aarg0

}

function 0xb3e(vb3earg0, vb3earg1, vb3earg2) private {
    Begin block 0xb3e
    prev=[], succ=[0xb49, 0xb4d]
    =================================
    0xb3f: vb3f(0x0) = CONST 
    0xb43: vb43 = GT vb3earg0, vb3earg1
    0xb44: vb44 = ISZERO vb43
    0xb45: vb45(0xb4d) = CONST 
    0xb48: JUMPI vb45(0xb4d), vb44

    Begin block 0xb49
    prev=[0xb3e], succ=[]
    =================================
    0xb49: vb49(0x0) = CONST 
    0xb4c: REVERT vb49(0x0), vb49(0x0)

    Begin block 0xb4d
    prev=[0xb3e], succ=[]
    =================================
    0xb50: vb50 = SUB vb3earg1, vb3earg0
    0xb52: RETURNPRIVATE vb3earg2, vb50

}

function 0xb53(vb53arg0, vb53arg1, vb53arg2) private {
    Begin block 0xb53
    prev=[], succ=[0xb5f, 0xd5f5]
    =================================
    0xb56: vb56 = ADD vb53arg0, vb53arg1
    0xb59: vb59 = LT vb56, vb53arg1
    0xb5a: vb5a = ISZERO vb59
    0xb5b: vb5b(0xd5f5) = CONST 
    0xb5e: JUMPI vb5b(0xd5f5), vb5a

    Begin block 0xb5f
    prev=[0xb53], succ=[]
    =================================
    0xb5f: vb5f(0x0) = CONST 
    0xb62: REVERT vb5f(0x0), vb5f(0x0)

    Begin block 0xd5f5
    prev=[0xb53], succ=[]
    =================================
    0xd5fa: RETURNPRIVATE vb53arg2, vb56

}

function fallback()() public {
    Begin block 0xf0
    prev=[], succ=[0xfa, 0xfe]
    =================================
    0xf1: vf1(0x0) = CONST 
    0xf3: vf3 = CALLVALUE 
    0xf5: vf5 = LT vf1(0x0), vf3
    0xf6: vf6(0xfe) = CONST 
    0xf9: JUMPI vf6(0xfe), vf5

    Begin block 0xfa
    prev=[0xf0], succ=[]
    =================================
    0xfa: vfa(0x0) = CONST 
    0xfd: REVERT vfa(0x0), vfa(0x0)

    Begin block 0xfe
    prev=[0xf0], succ=[0x11e, 0x122]
    =================================
    0xff: vff(0x6) = CONST 
    0x101: v101 = SLOAD vff(0x6)
    0x102: v102 = ADDRESS 
    0x103: v103(0x0) = CONST 
    0x107: MSTORE v103(0x0), v102
    0x108: v108(0x8) = CONST 
    0x10a: v10a(0x20) = CONST 
    0x10c: MSTORE v10a(0x20), v108(0x8)
    0x10d: v10d(0x40) = CONST 
    0x110: v110 = SHA3 v103(0x0), v10d(0x40)
    0x111: v111 = SLOAD v110
    0x112: v112(0xff) = CONST 
    0x116: v116 = AND v101, v112(0xff)
    0x117: v117 = CALLVALUE 
    0x118: v118 = MUL v117, v116
    0x119: v119 = LT v118, v111
    0x11a: v11a(0x122) = CONST 
    0x11d: JUMPI v11a(0x122), v119

    Begin block 0x11e
    prev=[0xfe], succ=[]
    =================================
    0x11e: v11e(0x0) = CONST 
    0x121: REVERT v11e(0x0), v11e(0x0)

    Begin block 0x122
    prev=[0xfe], succ=[]
    =================================
    0x124: v124(0x6) = CONST 
    0x126: v126 = SLOAD v124(0x6)
    0x127: v127(0x5) = CONST 
    0x12a: v12a = SLOAD v127(0x5)
    0x12b: v12b = CALLVALUE 
    0x12e: v12e = ADD v12b, v12a
    0x131: SSTORE v127(0x5), v12e
    0x132: v132 = ADDRESS 
    0x133: v133(0x0) = CONST 
    0x137: MSTORE v133(0x0), v132
    0x138: v138(0x8) = CONST 
    0x13a: v13a(0x20) = CONST 
    0x13e: MSTORE v13a(0x20), v138(0x8)
    0x13f: v13f(0x40) = CONST 
    0x143: v143 = SHA3 v133(0x0), v13f(0x40)
    0x145: v145 = SLOAD v143
    0x146: v146(0xff) = CONST 
    0x14a: v14a = AND v126, v146(0xff)
    0x14d: v14d = MUL v12b, v14a
    0x151: v151 = SUB v145, v14d
    0x154: SSTORE v143, v151
    0x155: v155 = CALLER 
    0x158: MSTORE v133(0x0), v155
    0x15c: v15c = SHA3 v133(0x0), v13f(0x40)
    0x15e: v15e = SLOAD v15c
    0x160: v160 = ADD v14d, v15e
    0x162: SSTORE v15c, v160
    0x164: v164 = MLOAD v13f(0x40)
    0x167: MSTORE v164, v14d
    0x169: v169 = MLOAD v13f(0x40)
    0x16c: v16c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x191: v191 = SUB v164, v169
    0x194: v194 = ADD v13a(0x20), v191
    0x196: LOG3 v169, v194, v16c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v132, v155
    0x198: STOP 

}

