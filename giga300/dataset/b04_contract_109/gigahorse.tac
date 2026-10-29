// ---- Gigahorse recovered facts ----
// Contract: b04_contract_109
// Public functions (17):
//   INITIAL_SUPPLY()  [0x2ff2e9dc]
//   NSN(address)  [0xe87d31b6]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   pullBack(address,address,uint256)  [0x77eefa5a]
//   showMyTokenBalance(address)  [0x8fe47625]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw()  [0x3ccfd60b]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0xac33ff75c19e70fe83507db0d683fd3465c996598dc972688b7ace676c89077b, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xac33ff75c19e70fe83507db0d683fd3465c996598dc972688b7ace676c89077b]
// Access-guarded functions (5):
//   NSN(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   pullBack(address,address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x2
//   transferFrom(address,address,uint256) guarded by 0x4
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x235d8]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x18bd8: v18bd8(0x235d8) = CONST 
    0x18bf8: JUMPI v18bd8(0x235d8), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x253d8]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x195d8: v195d8(0x253d8) = CONST 
    0x195f8: JUMPI v195d8(0x253d8), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x25dd8]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x19fd8: v19fd8(0x25dd8) = CONST 
    0x19ff8: JUMPI v19fd8(0x25dd8), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x267d8]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x1a9d8: v1a9d8(0x267d8) = CONST 
    0x1a9f8: JUMPI v1a9d8(0x267d8), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x271d8]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x1b3d8: v1b3d8(0x271d8) = CONST 
    0x1b3f8: JUMPI v1b3d8(0x271d8), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x27bd8]
    =================================
    0x62: v62(0x2ff2e9dc) = CONST 
    0x67: v67 = EQ v62(0x2ff2e9dc), v34
    0x1bdd8: v1bdd8(0x27bd8) = CONST 
    0x1bdf8: JUMPI v1bdd8(0x27bd8), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x285d8]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x1c7d8: v1c7d8(0x285d8) = CONST 
    0x1c7f8: JUMPI v1c7d8(0x285d8), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x28fd8]
    =================================
    0x78: v78(0x3ccfd60b) = CONST 
    0x7d: v7d = EQ v78(0x3ccfd60b), v34
    0x1d1d8: v1d1d8(0x28fd8) = CONST 
    0x1d1f8: JUMPI v1d1d8(0x28fd8), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x31bd8]
    =================================
    0x83: v83(0x70a08231) = CONST 
    0x88: v88 = EQ v83(0x70a08231), v34
    0x1dbd8: v1dbd8(0x31bd8) = CONST 
    0x1dbf8: JUMPI v1dbd8(0x31bd8), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x299d8]
    =================================
    0x8e: v8e(0x77eefa5a) = CONST 
    0x93: v93 = EQ v8e(0x77eefa5a), v34
    0x1e5d8: v1e5d8(0x299d8) = CONST 
    0x1e5f8: JUMPI v1e5d8(0x299d8), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2a3d8]
    =================================
    0x99: v99(0x8da5cb5b) = CONST 
    0x9e: v9e = EQ v99(0x8da5cb5b), v34
    0x1efd8: v1efd8(0x2a3d8) = CONST 
    0x1eff8: JUMPI v1efd8(0x2a3d8), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x325d8]
    =================================
    0xa4: va4(0x8fe47625) = CONST 
    0xa9: va9 = EQ va4(0x8fe47625), v34
    0x1f9d8: v1f9d8(0x325d8) = CONST 
    0x1f9f8: JUMPI v1f9d8(0x325d8), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2add8]
    =================================
    0xaf: vaf(0x95d89b41) = CONST 
    0xb4: vb4 = EQ vaf(0x95d89b41), v34
    0x203d8: v203d8(0x2add8) = CONST 
    0x203f8: JUMPI v203d8(0x2add8), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2b7d8]
    =================================
    0xba: vba(0xa9059cbb) = CONST 
    0xbf: vbf = EQ vba(0xa9059cbb), v34
    0x20dd8: v20dd8(0x2b7d8) = CONST 
    0x20df8: JUMPI v20dd8(0x2b7d8), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2c1d8]
    =================================
    0xc5: vc5(0xdd62ed3e) = CONST 
    0xca: vca = EQ vc5(0xdd62ed3e), v34
    0x217d8: v217d8(0x2c1d8) = CONST 
    0x217f8: JUMPI v217d8(0x2c1d8), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2cbd8]
    =================================
    0xd0: vd0(0xe87d31b6) = CONST 
    0xd5: vd5 = EQ vd0(0xe87d31b6), v34
    0x221d8: v221d8(0x2cbd8) = CONST 
    0x221f8: JUMPI v221d8(0x2cbd8), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0x235d8, 0x2d5d8]
    =================================
    0xdb: vdb(0xf2fde38b) = CONST 
    0xe0: ve0 = EQ vdb(0xf2fde38b), v34
    0x22bd8: v22bd8(0x2d5d8) = CONST 
    0x22bf8: JUMPI v22bd8(0x2d5d8), ve0

    Begin block 0x235d8
    prev=[0x0, 0xda], succ=[]
    =================================
    0x235f8: v235f8(0xe5) = CONST 
    0x23618: CALLPRIVATE v235f8(0xe5)

    Begin block 0x2d5d8
    prev=[0xda], succ=[]
    =================================
    0x2d5f8: v2d5f8(0x38b) = CONST 
    0x2d618: CALLPRIVATE v2d5f8(0x38b)

    Begin block 0x2cbd8
    prev=[0xcf], succ=[]
    =================================
    0x2cbf8: v2cbf8(0x36a) = CONST 
    0x2cc18: CALLPRIVATE v2cbf8(0x36a)

    Begin block 0x2c1d8
    prev=[0xc4], succ=[]
    =================================
    0x2c1f8: v2c1f8(0x343) = CONST 
    0x2c218: CALLPRIVATE v2c1f8(0x343)

    Begin block 0x2b7d8
    prev=[0xb9], succ=[]
    =================================
    0x2b7f8: v2b7f8(0x31f) = CONST 
    0x2b818: CALLPRIVATE v2b7f8(0x31f)

    Begin block 0x2add8
    prev=[0xae], succ=[]
    =================================
    0x2adf8: v2adf8(0x30a) = CONST 
    0x2ae18: CALLPRIVATE v2adf8(0x30a)

    Begin block 0x325d8
    prev=[0xa3], succ=[]
    =================================
    0x325f8: v325f8(0x7754) = CONST 
    0x32618: CALLPRIVATE v325f8(0x7754)

    Begin block 0x2a3d8
    prev=[0x98], succ=[]
    =================================
    0x2a3f8: v2a3f8(0x2d9) = CONST 
    0x2a418: CALLPRIVATE v2a3f8(0x2d9)

    Begin block 0x299d8
    prev=[0x8d], succ=[]
    =================================
    0x299f8: v299f8(0x2af) = CONST 
    0x29a18: CALLPRIVATE v299f8(0x2af)

    Begin block 0x31bd8
    prev=[0x82], succ=[]
    =================================
    0x31bf8: v31bf8(0x514c) = CONST 
    0x31c18: CALLPRIVATE v31bf8(0x514c)

    Begin block 0x28fd8
    prev=[0x77], succ=[]
    =================================
    0x28ff8: v28ff8(0x277) = CONST 
    0x29018: CALLPRIVATE v28ff8(0x277)

    Begin block 0x285d8
    prev=[0x6c], succ=[]
    =================================
    0x285f8: v285f8(0x262) = CONST 
    0x28618: CALLPRIVATE v285f8(0x262)

    Begin block 0x27bd8
    prev=[0x61], succ=[]
    =================================
    0x27bf8: v27bf8(0x24d) = CONST 
    0x27c18: CALLPRIVATE v27bf8(0x24d)

    Begin block 0x271d8
    prev=[0x56], succ=[]
    =================================
    0x271f8: v271f8(0x223) = CONST 
    0x27218: CALLPRIVATE v271f8(0x223)

    Begin block 0x267d8
    prev=[0x4b], succ=[]
    =================================
    0x267f8: v267f8(0x1fc) = CONST 
    0x26818: CALLPRIVATE v267f8(0x1fc)

    Begin block 0x25dd8
    prev=[0x40], succ=[]
    =================================
    0x25df8: v25df8(0x1c4) = CONST 
    0x25e18: CALLPRIVATE v25df8(0x1c4)

    Begin block 0x253d8
    prev=[0xd], succ=[]
    =================================
    0x253f8: v253f8(0x13a) = CONST 
    0x25418: CALLPRIVATE v253f8(0x13a)

}

function name()() public {
    Begin block 0x13a
    prev=[], succ=[0x142, 0x146]
    =================================
    0x13b: v13b = CALLVALUE 
    0x13d: v13d = ISZERO v13b
    0x13e: v13e(0x146) = CONST 
    0x141: JUMPI v13e(0x146), v13d

    Begin block 0x142
    prev=[0x13a], succ=[]
    =================================
    0x142: v142(0x0) = CONST 
    0x145: REVERT v142(0x0), v142(0x0)

    Begin block 0x146
    prev=[0x13a], succ=[0x3ac]
    =================================
    0x148: v148(0x9d5c) = CONST 
    0x14b: v14b(0x3ac) = CONST 
    0x14e: JUMP v14b(0x3ac)

    Begin block 0x3ac
    prev=[0x146], succ=[0x9d5c]
    =================================
    0x3ad: v3ad(0x40) = CONST 
    0x3b0: v3b0 = MLOAD v3ad(0x40)
    0x3b3: v3b3 = ADD v3ad(0x40), v3b0
    0x3b6: MSTORE v3ad(0x40), v3b3
    0x3b7: v3b7(0x8) = CONST 
    0x3ba: MSTORE v3b0, v3b7(0x8)
    0x3bb: v3bb(0x4e6574736f6c6172000000000000000000000000000000000000000000000000) = CONST 
    0x3dc: v3dc(0x20) = CONST 
    0x3df: v3df = ADD v3b0, v3dc(0x20)
    0x3e0: MSTORE v3df, v3bb(0x4e6574736f6c6172000000000000000000000000000000000000000000000000)
    0x3e2: JUMP v148(0x9d5c)

    Begin block 0x9d5c
    prev=[0x3ac], succ=[0x1710x13a]
    =================================
    0x9d5d: v9d5d(0x40) = CONST 
    0x9d60: v9d60 = MLOAD v9d5d(0x40)
    0x9d61: v9d61(0x20) = CONST 
    0x9d65: MSTORE v9d60, v9d61(0x20)
    0x9d67: v9d67 = MLOAD v3b0
    0x9d6a: v9d6a = ADD v9d60, v9d61(0x20)
    0x9d6b: MSTORE v9d6a, v9d67
    0x9d6d: v9d6d = MLOAD v3b0
    0x9d74: v9d74 = ADD v9d60, v9d5d(0x40)
    0x9d77: v9d77 = ADD v3b0, v9d61(0x20)
    0x9d7c: v9d7c(0x0) = CONST 
    0xb063: vb063(0x171) = CONST 
    0xb083: JUMP vb063(0x171)

    Begin block 0x1710x13a
    prev=[0x9d5c, 0x17a0x13a], succ=[0x1890x13a, 0x17a0x13a]
    =================================
    0x1710x13a_0x0: v17113a_0 = PHI v9d7c(0x0), v13a184
    0x1740x13a: v13a174 = LT v17113a_0, v9d6d
    0x1750x13a: v13a175 = ISZERO v13a174
    0x1760x13a: v13a176(0x189) = CONST 
    0x1790x13a: JUMPI v13a176(0x189), v13a175

    Begin block 0x1890x13a
    prev=[0x1710x13a], succ=[0x1b60x13a, 0x19d0x13a]
    =================================
    0x1920x13a: v13a192 = ADD v9d6d, v9d74
    0x1940x13a: v13a194(0x1f) = CONST 
    0x1960x13a: v13a196 = AND v13a194(0x1f), v9d6d
    0x1980x13a: v13a198 = ISZERO v13a196
    0x1990x13a: v13a199(0x1b6) = CONST 
    0x19c0x13a: JUMPI v13a199(0x1b6), v13a198

    Begin block 0x1b60x13a
    prev=[0x1890x13a, 0x19d0x13a], succ=[]
    =================================
    0x1b60x13a_0x1: v1b613a_1 = PHI v13a1b3, v13a192
    0x1bc0x13a: v13a1bc(0x40) = CONST 
    0x1be0x13a: v13a1be = MLOAD v13a1bc(0x40)
    0x1c10x13a: v13a1c1 = SUB v1b613a_1, v13a1be
    0x1c30x13a: RETURN v13a1be, v13a1c1

    Begin block 0x19d0x13a
    prev=[0x1890x13a], succ=[0x1b60x13a]
    =================================
    0x19f0x13a: v13a19f = SUB v13a192, v13a196
    0x1a10x13a: v13a1a1 = MLOAD v13a19f
    0x1a20x13a: v13a1a2(0x1) = CONST 
    0x1a50x13a: v13a1a5(0x20) = CONST 
    0x1a70x13a: v13a1a7 = SUB v13a1a5(0x20), v13a196
    0x1a80x13a: v13a1a8(0x100) = CONST 
    0x1ab0x13a: v13a1ab = EXP v13a1a8(0x100), v13a1a7
    0x1ac0x13a: v13a1ac = SUB v13a1ab, v13a1a2(0x1)
    0x1ad0x13a: v13a1ad = NOT v13a1ac
    0x1ae0x13a: v13a1ae = AND v13a1ad, v13a1a1
    0x1b00x13a: MSTORE v13a19f, v13a1ae
    0x1b10x13a: v13a1b1(0x20) = CONST 
    0x1b30x13a: v13a1b3 = ADD v13a1b1(0x20), v13a19f
    0x1e560x13a: v13a1e56(0x1b6) = CONST 
    0x1e760x13a: JUMP v13a1e56(0x1b6)

    Begin block 0x17a0x13a
    prev=[0x1710x13a], succ=[0x1710x13a]
    =================================
    0x17a0x13a_0x0: v17a13a_0 = PHI v9d7c(0x0), v13a184
    0x17c0x13a: v13a17c = ADD v17a13a_0, v9d77
    0x17d0x13a: v13a17d = MLOAD v13a17c
    0x1800x13a: v13a180 = ADD v17a13a_0, v9d74
    0x1810x13a: MSTORE v13a180, v13a17d
    0x1820x13a: v13a182(0x20) = CONST 
    0x1840x13a: v13a184 = ADD v13a182(0x20), v17a13a_0
    0x1850x13a: v13a185(0x171) = CONST 
    0x1880x13a: JUMP v13a185(0x171)

}

function approve(address,uint256)() public {
    Begin block 0x1c4
    prev=[], succ=[0x1cc, 0x1d0]
    =================================
    0x1c5: v1c5 = CALLVALUE 
    0x1c7: v1c7 = ISZERO v1c5
    0x1c8: v1c8(0x1d0) = CONST 
    0x1cb: JUMPI v1c8(0x1d0), v1c7

    Begin block 0x1cc
    prev=[0x1c4], succ=[]
    =================================
    0x1cc: v1cc(0x0) = CONST 
    0x1cf: REVERT v1cc(0x0), v1cc(0x0)

    Begin block 0x1d0
    prev=[0x1c4], succ=[0x3e3]
    =================================
    0x1d2: v1d2(0xb0a3) = CONST 
    0x1d5: v1d5(0x1) = CONST 
    0x1d7: v1d7(0xa0) = CONST 
    0x1d9: v1d9(0x2) = CONST 
    0x1db: v1db(0x10000000000000000000000000000000000000000) = EXP v1d9(0x2), v1d7(0xa0)
    0x1dc: v1dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1db(0x10000000000000000000000000000000000000000), v1d5(0x1)
    0x1dd: v1dd(0x4) = CONST 
    0x1df: v1df = CALLDATALOAD v1dd(0x4)
    0x1e0: v1e0 = AND v1df, v1dc(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e1: v1e1(0x24) = CONST 
    0x1e3: v1e3 = CALLDATALOAD v1e1(0x24)
    0x1e4: v1e4(0x3e3) = CONST 
    0x1e7: JUMP v1e4(0x3e3)

    Begin block 0x3e3
    prev=[0x1d0], succ=[0xb0a3]
    =================================
    0x3e4: v3e4 = CALLER 
    0x3e5: v3e5(0x0) = CONST 
    0x3e9: MSTORE v3e5(0x0), v3e4
    0x3ea: v3ea(0x4) = CONST 
    0x3ec: v3ec(0x20) = CONST 
    0x3f0: MSTORE v3ec(0x20), v3ea(0x4)
    0x3f1: v3f1(0x40) = CONST 
    0x3f5: v3f5 = SHA3 v3e5(0x0), v3f1(0x40)
    0x3f6: v3f6(0x1) = CONST 
    0x3f8: v3f8(0xa0) = CONST 
    0x3fa: v3fa(0x2) = CONST 
    0x3fc: v3fc(0x10000000000000000000000000000000000000000) = EXP v3fa(0x2), v3f8(0xa0)
    0x3fd: v3fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3fc(0x10000000000000000000000000000000000000000), v3f6(0x1)
    0x3ff: v3ff = AND v1e0, v3fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x402: MSTORE v3e5(0x0), v3ff
    0x405: MSTORE v3ec(0x20), v3f5
    0x408: v408 = SHA3 v3e5(0x0), v3f1(0x40)
    0x40b: SSTORE v408, v1e3
    0x40d: v40d = MLOAD v3f1(0x40)
    0x410: MSTORE v40d, v1e3
    0x412: v412 = MLOAD v3f1(0x40)
    0x419: v419(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x43d: v43d = SUB v40d, v412
    0x43e: v43e = ADD v43d, v3ec(0x20)
    0x440: LOG3 v412, v43e, v419(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v3e4, v3ff
    0x442: v442(0x1) = CONST 
    0x448: JUMP v1d2(0xb0a3)

    Begin block 0xb0a3
    prev=[0x3e3], succ=[]
    =================================
    0xb0a4: vb0a4(0x40) = CONST 
    0xb0a7: vb0a7 = MLOAD vb0a4(0x40)
    0xb0a9: vb0a9 = ISZERO v442(0x1)
    0xb0aa: vb0aa = ISZERO vb0a9
    0xb0ac: MSTORE vb0a7, vb0aa
    0xb0ad: vb0ad = MLOAD vb0a4(0x40)
    0xb0b1: vb0b1 = SUB vb0a7, vb0ad
    0xb0b2: vb0b2(0x20) = CONST 
    0xb0b4: vb0b4 = ADD vb0b2(0x20), vb0b1
    0xb0b6: RETURN vb0ad, vb0b4

}

function totalSupply()() public {
    Begin block 0x1fc
    prev=[], succ=[0x204, 0x208]
    =================================
    0x1fd: v1fd = CALLVALUE 
    0x1ff: v1ff = ISZERO v1fd
    0x200: v200(0x208) = CONST 
    0x203: JUMPI v200(0x208), v1ff

    Begin block 0x204
    prev=[0x1fc], succ=[]
    =================================
    0x204: v204(0x0) = CONST 
    0x207: REVERT v204(0x0), v204(0x0)

    Begin block 0x208
    prev=[0x1fc], succ=[0x449]
    =================================
    0x20a: v20a(0xb0d6) = CONST 
    0x20d: v20d(0x449) = CONST 
    0x210: JUMP v20d(0x449)

    Begin block 0x449
    prev=[0x208], succ=[0xb0d6]
    =================================
    0x44a: v44a(0x0) = CONST 
    0x44d: MSTORE v44a(0x0), v44a(0x0)
    0x44e: v44e(0x2) = CONST 
    0x450: v450(0x20) = CONST 
    0x452: MSTORE v450(0x20), v44e(0x2)
    0x453: v453(0xac33ff75c19e70fe83507db0d683fd3465c996598dc972688b7ace676c89077b) = CONST 
    0x474: v474 = SLOAD v453(0xac33ff75c19e70fe83507db0d683fd3465c996598dc972688b7ace676c89077b)
    0x475: v475(0x1) = CONST 
    0x477: v477 = SLOAD v475(0x1)
    0x478: v478 = SUB v477, v474
    0x47a: JUMP v20a(0xb0d6)

    Begin block 0xb0d6
    prev=[0x449], succ=[]
    =================================
    0xb0d7: vb0d7(0x40) = CONST 
    0xb0da: vb0da = MLOAD vb0d7(0x40)
    0xb0dd: MSTORE vb0da, v478
    0xb0de: vb0de = MLOAD vb0d7(0x40)
    0xb0e2: vb0e2 = SUB vb0da, vb0de
    0xb0e3: vb0e3(0x20) = CONST 
    0xb0e5: vb0e5 = ADD vb0e3(0x20), vb0e2
    0xb0e7: RETURN vb0de, vb0e5

}

function transferFrom(address,address,uint256)() public {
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
    prev=[0x223], succ=[0x47b]
    =================================
    0x231: v231(0xb107) = CONST 
    0x234: v234(0x1) = CONST 
    0x236: v236(0xa0) = CONST 
    0x238: v238(0x2) = CONST 
    0x23a: v23a(0x10000000000000000000000000000000000000000) = EXP v238(0x2), v236(0xa0)
    0x23b: v23b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23a(0x10000000000000000000000000000000000000000), v234(0x1)
    0x23c: v23c(0x4) = CONST 
    0x23e: v23e = CALLDATALOAD v23c(0x4)
    0x240: v240 = AND v23b(0xffffffffffffffffffffffffffffffffffffffff), v23e
    0x242: v242(0x24) = CONST 
    0x244: v244 = CALLDATALOAD v242(0x24)
    0x245: v245 = AND v244, v23b(0xffffffffffffffffffffffffffffffffffffffff)
    0x246: v246(0x44) = CONST 
    0x248: v248 = CALLDATALOAD v246(0x44)
    0x249: v249(0x47b) = CONST 
    0x24c: JUMP v249(0x47b)

    Begin block 0x47b
    prev=[0x22f], succ=[0x48e, 0x492]
    =================================
    0x47c: v47c(0x0) = CONST 
    0x47e: v47e(0x1) = CONST 
    0x480: v480(0xa0) = CONST 
    0x482: v482(0x2) = CONST 
    0x484: v484(0x10000000000000000000000000000000000000000) = EXP v482(0x2), v480(0xa0)
    0x485: v485(0xffffffffffffffffffffffffffffffffffffffff) = SUB v484(0x10000000000000000000000000000000000000000), v47e(0x1)
    0x487: v487 = AND v245, v485(0xffffffffffffffffffffffffffffffffffffffff)
    0x488: v488 = ISZERO v487
    0x489: v489 = ISZERO v488
    0x48a: v48a(0x492) = CONST 
    0x48d: JUMPI v48a(0x492), v489

    Begin block 0x48e
    prev=[0x47b], succ=[]
    =================================
    0x48e: v48e(0x0) = CONST 
    0x491: REVERT v48e(0x0), v48e(0x0)

    Begin block 0x492
    prev=[0x47b], succ=[0x4b3, 0x4b7]
    =================================
    0x493: v493(0x1) = CONST 
    0x495: v495(0xa0) = CONST 
    0x497: v497(0x2) = CONST 
    0x499: v499(0x10000000000000000000000000000000000000000) = EXP v497(0x2), v495(0xa0)
    0x49a: v49a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v499(0x10000000000000000000000000000000000000000), v493(0x1)
    0x49c: v49c = AND v240, v49a(0xffffffffffffffffffffffffffffffffffffffff)
    0x49d: v49d(0x0) = CONST 
    0x4a1: MSTORE v49d(0x0), v49c
    0x4a2: v4a2(0x2) = CONST 
    0x4a4: v4a4(0x20) = CONST 
    0x4a6: MSTORE v4a4(0x20), v4a2(0x2)
    0x4a7: v4a7(0x40) = CONST 
    0x4aa: v4aa = SHA3 v49d(0x0), v4a7(0x40)
    0x4ab: v4ab = SLOAD v4aa
    0x4ad: v4ad = GT v248, v4ab
    0x4ae: v4ae = ISZERO v4ad
    0x4af: v4af(0x4b7) = CONST 
    0x4b2: JUMPI v4af(0x4b7), v4ae

    Begin block 0x4b3
    prev=[0x492], succ=[]
    =================================
    0x4b3: v4b3(0x0) = CONST 
    0x4b6: REVERT v4b3(0x0), v4b3(0x0)

    Begin block 0x4b7
    prev=[0x492], succ=[0x4e3, 0x4e7]
    =================================
    0x4b8: v4b8(0x1) = CONST 
    0x4ba: v4ba(0xa0) = CONST 
    0x4bc: v4bc(0x2) = CONST 
    0x4be: v4be(0x10000000000000000000000000000000000000000) = EXP v4bc(0x2), v4ba(0xa0)
    0x4bf: v4bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4be(0x10000000000000000000000000000000000000000), v4b8(0x1)
    0x4c1: v4c1 = AND v240, v4bf(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c2: v4c2(0x0) = CONST 
    0x4c6: MSTORE v4c2(0x0), v4c1
    0x4c7: v4c7(0x4) = CONST 
    0x4c9: v4c9(0x20) = CONST 
    0x4cd: MSTORE v4c9(0x20), v4c7(0x4)
    0x4ce: v4ce(0x40) = CONST 
    0x4d2: v4d2 = SHA3 v4c2(0x0), v4ce(0x40)
    0x4d3: v4d3 = CALLER 
    0x4d5: MSTORE v4c2(0x0), v4d3
    0x4d8: MSTORE v4c9(0x20), v4d2
    0x4da: v4da = SHA3 v4c2(0x0), v4ce(0x40)
    0x4db: v4db = SLOAD v4da
    0x4dd: v4dd = GT v248, v4db
    0x4de: v4de = ISZERO v4dd
    0x4df: v4df(0x4e7) = CONST 
    0x4e2: JUMPI v4df(0x4e7), v4de

    Begin block 0x4e3
    prev=[0x4b7], succ=[]
    =================================
    0x4e3: v4e3(0x0) = CONST 
    0x4e6: REVERT v4e3(0x0), v4e3(0x0)

    Begin block 0x4e7
    prev=[0x4b7], succ=[0x510]
    =================================
    0x4e8: v4e8(0x1) = CONST 
    0x4ea: v4ea(0xa0) = CONST 
    0x4ec: v4ec(0x2) = CONST 
    0x4ee: v4ee(0x10000000000000000000000000000000000000000) = EXP v4ec(0x2), v4ea(0xa0)
    0x4ef: v4ef(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ee(0x10000000000000000000000000000000000000000), v4e8(0x1)
    0x4f1: v4f1 = AND v240, v4ef(0xffffffffffffffffffffffffffffffffffffffff)
    0x4f2: v4f2(0x0) = CONST 
    0x4f6: MSTORE v4f2(0x0), v4f1
    0x4f7: v4f7(0x2) = CONST 
    0x4f9: v4f9(0x20) = CONST 
    0x4fb: MSTORE v4f9(0x20), v4f7(0x2)
    0x4fc: v4fc(0x40) = CONST 
    0x4ff: v4ff = SHA3 v4f2(0x0), v4fc(0x40)
    0x500: v500 = SLOAD v4ff
    0x501: v501(0x510) = CONST 
    0x506: v506(0xffffffff) = CONST 
    0x50b: v50b(0x9a8) = CONST 
    0x50e: v50e(0x9a8) = AND v50b(0x9a8), v506(0xffffffff)
    0x50f: v50f_0 = CALLPRIVATE v50e(0x9a8), v248, v500, v501(0x510)

    Begin block 0x510
    prev=[0x4e7], succ=[0x545]
    =================================
    0x511: v511(0x1) = CONST 
    0x513: v513(0xa0) = CONST 
    0x515: v515(0x2) = CONST 
    0x517: v517(0x10000000000000000000000000000000000000000) = EXP v515(0x2), v513(0xa0)
    0x518: v518(0xffffffffffffffffffffffffffffffffffffffff) = SUB v517(0x10000000000000000000000000000000000000000), v511(0x1)
    0x51b: v51b = AND v240, v518(0xffffffffffffffffffffffffffffffffffffffff)
    0x51c: v51c(0x0) = CONST 
    0x520: MSTORE v51c(0x0), v51b
    0x521: v521(0x2) = CONST 
    0x523: v523(0x20) = CONST 
    0x525: MSTORE v523(0x20), v521(0x2)
    0x526: v526(0x40) = CONST 
    0x52a: v52a = SHA3 v51c(0x0), v526(0x40)
    0x52e: SSTORE v52a, v50f_0
    0x531: v531 = AND v245, v518(0xffffffffffffffffffffffffffffffffffffffff)
    0x533: MSTORE v51c(0x0), v531
    0x534: v534 = SHA3 v51c(0x0), v526(0x40)
    0x535: v535 = SLOAD v534
    0x536: v536(0x545) = CONST 
    0x53b: v53b(0xffffffff) = CONST 
    0x540: v540(0x9ba) = CONST 
    0x543: v543(0x9ba) = AND v540(0x9ba), v53b(0xffffffff)
    0x544: v544_0 = CALLPRIVATE v543(0x9ba), v248, v535, v536(0x545)

    Begin block 0x545
    prev=[0x510], succ=[0x589]
    =================================
    0x546: v546(0x1) = CONST 
    0x548: v548(0xa0) = CONST 
    0x54a: v54a(0x2) = CONST 
    0x54c: v54c(0x10000000000000000000000000000000000000000) = EXP v54a(0x2), v548(0xa0)
    0x54d: v54d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v54c(0x10000000000000000000000000000000000000000), v546(0x1)
    0x550: v550 = AND v245, v54d(0xffffffffffffffffffffffffffffffffffffffff)
    0x551: v551(0x0) = CONST 
    0x555: MSTORE v551(0x0), v550
    0x556: v556(0x2) = CONST 
    0x558: v558(0x20) = CONST 
    0x55c: MSTORE v558(0x20), v556(0x2)
    0x55d: v55d(0x40) = CONST 
    0x561: v561 = SHA3 v551(0x0), v55d(0x40)
    0x565: SSTORE v561, v544_0
    0x568: v568 = AND v240, v54d(0xffffffffffffffffffffffffffffffffffffffff)
    0x56a: MSTORE v551(0x0), v568
    0x56b: v56b(0x4) = CONST 
    0x56e: MSTORE v558(0x20), v56b(0x4)
    0x571: v571 = SHA3 v551(0x0), v55d(0x40)
    0x572: v572 = CALLER 
    0x574: MSTORE v551(0x0), v572
    0x577: MSTORE v558(0x20), v571
    0x578: v578 = SHA3 v551(0x0), v55d(0x40)
    0x579: v579 = SLOAD v578
    0x57a: v57a(0x589) = CONST 
    0x57f: v57f(0xffffffff) = CONST 
    0x584: v584(0x9a8) = CONST 
    0x587: v587(0x9a8) = AND v584(0x9a8), v57f(0xffffffff)
    0x588: v588_0 = CALLPRIVATE v587(0x9a8), v248, v579, v57a(0x589)

    Begin block 0x589
    prev=[0x545], succ=[0xb107]
    =================================
    0x58a: v58a(0x1) = CONST 
    0x58c: v58c(0xa0) = CONST 
    0x58e: v58e(0x2) = CONST 
    0x590: v590(0x10000000000000000000000000000000000000000) = EXP v58e(0x2), v58c(0xa0)
    0x591: v591(0xffffffffffffffffffffffffffffffffffffffff) = SUB v590(0x10000000000000000000000000000000000000000), v58a(0x1)
    0x594: v594 = AND v240, v591(0xffffffffffffffffffffffffffffffffffffffff)
    0x595: v595(0x0) = CONST 
    0x599: MSTORE v595(0x0), v594
    0x59a: v59a(0x4) = CONST 
    0x59c: v59c(0x20) = CONST 
    0x5a0: MSTORE v59c(0x20), v59a(0x4)
    0x5a1: v5a1(0x40) = CONST 
    0x5a5: v5a5 = SHA3 v595(0x0), v5a1(0x40)
    0x5a6: v5a6 = CALLER 
    0x5a8: MSTORE v595(0x0), v5a6
    0x5aa: MSTORE v59c(0x20), v5a5
    0x5ae: v5ae = SHA3 v595(0x0), v5a1(0x40)
    0x5b2: SSTORE v5ae, v588_0
    0x5b4: v5b4 = MLOAD v5a1(0x40)
    0x5b7: MSTORE v5b4, v248
    0x5b9: v5b9 = MLOAD v5a1(0x40)
    0x5bc: v5bc = AND v245, v591(0xffffffffffffffffffffffffffffffffffffffff)
    0x5c0: v5c0(0x0) = CONST 
    0x5c3: v5c3 = MLOAD v5c0(0x0)
    0x5c4: v5c4(0x20) = CONST 
    0x5c6: v5c6(0x9d1) = CONST 
    0x5ce: MSTORE v5c0(0x0), v5c3
    0x5d3: v5d3 = SUB v5b4, v5b9
    0x5d6: v5d6 = ADD v59c(0x20), v5d3
    0x5d8: LOG3 v5b9, v5d6, v2e9f8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v594, v5bc
    0x5da: v5da(0x1) = CONST 
    0x5e1: JUMP v231(0xb107)
    0x2e9f8: v2e9f8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xb107
    prev=[0x589], succ=[]
    =================================
    0xb108: vb108(0x40) = CONST 
    0xb10b: vb10b = MLOAD vb108(0x40)
    0xb10d: vb10d = ISZERO v5da(0x1)
    0xb10e: vb10e = ISZERO vb10d
    0xb110: MSTORE vb10b, vb10e
    0xb111: vb111 = MLOAD vb108(0x40)
    0xb115: vb115 = SUB vb10b, vb111
    0xb116: vb116(0x20) = CONST 
    0xb118: vb118 = ADD vb116(0x20), vb115
    0xb11a: RETURN vb111, vb118

}

function INITIAL_SUPPLY()() public {
    Begin block 0x24d
    prev=[], succ=[0x255, 0x259]
    =================================
    0x24e: v24e = CALLVALUE 
    0x250: v250 = ISZERO v24e
    0x251: v251(0x259) = CONST 
    0x254: JUMPI v251(0x259), v250

    Begin block 0x255
    prev=[0x24d], succ=[]
    =================================
    0x255: v255(0x0) = CONST 
    0x258: REVERT v255(0x0), v255(0x0)

    Begin block 0x259
    prev=[0x24d], succ=[0x5e2]
    =================================
    0x25b: v25b(0xb13a) = CONST 
    0x25e: v25e(0x5e2) = CONST 
    0x261: JUMP v25e(0x5e2)

    Begin block 0x5e2
    prev=[0x259], succ=[0xb13a]
    =================================
    0x5e3: v5e3(0xb2d05e00) = CONST 
    0x5e9: JUMP v25b(0xb13a)

    Begin block 0xb13a
    prev=[0x5e2], succ=[]
    =================================
    0xb13b: vb13b(0x40) = CONST 
    0xb13e: vb13e = MLOAD vb13b(0x40)
    0xb141: MSTORE vb13e, v5e3(0xb2d05e00)
    0xb142: vb142 = MLOAD vb13b(0x40)
    0xb146: vb146 = SUB vb13e, vb142
    0xb147: vb147(0x20) = CONST 
    0xb149: vb149 = ADD vb147(0x20), vb146
    0xb14b: RETURN vb142, vb149

}

function decimals()() public {
    Begin block 0x262
    prev=[], succ=[0x26a, 0x26e]
    =================================
    0x263: v263 = CALLVALUE 
    0x265: v265 = ISZERO v263
    0x266: v266(0x26e) = CONST 
    0x269: JUMPI v266(0x26e), v265

    Begin block 0x26a
    prev=[0x262], succ=[]
    =================================
    0x26a: v26a(0x0) = CONST 
    0x26d: REVERT v26a(0x0), v26a(0x0)

    Begin block 0x26e
    prev=[0x262], succ=[0x5ea]
    =================================
    0x270: v270(0xb16b) = CONST 
    0x273: v273(0x5ea) = CONST 
    0x276: JUMP v273(0x5ea)

    Begin block 0x5ea
    prev=[0x26e], succ=[0xb16b]
    =================================
    0x5eb: v5eb(0x0) = CONST 
    0x5ee: JUMP v270(0xb16b)

    Begin block 0xb16b
    prev=[0x5ea], succ=[]
    =================================
    0xb16c: vb16c(0x40) = CONST 
    0xb16f: vb16f = MLOAD vb16c(0x40)
    0xb172: MSTORE vb16f, v5eb(0x0)
    0xb173: vb173 = MLOAD vb16c(0x40)
    0xb177: vb177 = SUB vb16f, vb173
    0xb178: vb178(0x20) = CONST 
    0xb17a: vb17a = ADD vb178(0x20), vb177
    0xb17c: RETURN vb173, vb17a

}

function withdraw()() public {
    Begin block 0x277
    prev=[], succ=[0x27f, 0x283]
    =================================
    0x278: v278 = CALLVALUE 
    0x27a: v27a = ISZERO v278
    0x27b: v27b(0x283) = CONST 
    0x27e: JUMPI v27b(0x283), v27a

    Begin block 0x27f
    prev=[0x277], succ=[]
    =================================
    0x27f: v27f(0x0) = CONST 
    0x282: REVERT v27f(0x0), v27f(0x0)

    Begin block 0x283
    prev=[0x277], succ=[0xb19c]
    =================================
    0x285: v285(0xb19c) = CONST 
    0x288: v288(0x5ef) = CONST 
    0x28b: CALLPRIVATE v288(0x5ef), v285(0xb19c)

    Begin block 0xb19c
    prev=[0x283], succ=[]
    =================================
    0xb19d: STOP 

}

function pullBack(address,address,uint256)() public {
    Begin block 0x2af
    prev=[], succ=[0x2b7, 0x2bb]
    =================================
    0x2b0: v2b0 = CALLVALUE 
    0x2b2: v2b2 = ISZERO v2b0
    0x2b3: v2b3(0x2bb) = CONST 
    0x2b6: JUMPI v2b3(0x2bb), v2b2

    Begin block 0x2b7
    prev=[0x2af], succ=[]
    =================================
    0x2b7: v2b7(0x0) = CONST 
    0x2ba: REVERT v2b7(0x0), v2b7(0x0)

    Begin block 0x2bb
    prev=[0x2af], succ=[0x67a]
    =================================
    0x2bd: v2bd(0xb1ee) = CONST 
    0x2c0: v2c0(0x1) = CONST 
    0x2c2: v2c2(0xa0) = CONST 
    0x2c4: v2c4(0x2) = CONST 
    0x2c6: v2c6(0x10000000000000000000000000000000000000000) = EXP v2c4(0x2), v2c2(0xa0)
    0x2c7: v2c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c6(0x10000000000000000000000000000000000000000), v2c0(0x1)
    0x2c8: v2c8(0x4) = CONST 
    0x2ca: v2ca = CALLDATALOAD v2c8(0x4)
    0x2cc: v2cc = AND v2c7(0xffffffffffffffffffffffffffffffffffffffff), v2ca
    0x2ce: v2ce(0x24) = CONST 
    0x2d0: v2d0 = CALLDATALOAD v2ce(0x24)
    0x2d1: v2d1 = AND v2d0, v2c7(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d2: v2d2(0x44) = CONST 
    0x2d4: v2d4 = CALLDATALOAD v2d2(0x44)
    0x2d5: v2d5(0x67a) = CONST 
    0x2d8: JUMP v2d5(0x67a)

    Begin block 0x67a
    prev=[0x2bb], succ=[0x68d, 0x691]
    =================================
    0x67b: v67b(0x0) = CONST 
    0x67d: v67d = SLOAD v67b(0x0)
    0x67e: v67e(0x1) = CONST 
    0x680: v680(0xa0) = CONST 
    0x682: v682(0x2) = CONST 
    0x684: v684(0x10000000000000000000000000000000000000000) = EXP v682(0x2), v680(0xa0)
    0x685: v685(0xffffffffffffffffffffffffffffffffffffffff) = SUB v684(0x10000000000000000000000000000000000000000), v67e(0x1)
    0x686: v686 = AND v685(0xffffffffffffffffffffffffffffffffffffffff), v67d
    0x687: v687 = CALLER 
    0x688: v688 = EQ v687, v686
    0x689: v689(0x691) = CONST 
    0x68c: JUMPI v689(0x691), v688

    Begin block 0x68d
    prev=[0x67a], succ=[]
    =================================
    0x68d: v68d(0x0) = CONST 
    0x690: REVERT v68d(0x0), v68d(0x0)

    Begin block 0x691
    prev=[0x67a], succ=[0x6b2, 0x6b6]
    =================================
    0x692: v692(0x1) = CONST 
    0x694: v694(0xa0) = CONST 
    0x696: v696(0x2) = CONST 
    0x698: v698(0x10000000000000000000000000000000000000000) = EXP v696(0x2), v694(0xa0)
    0x699: v699(0xffffffffffffffffffffffffffffffffffffffff) = SUB v698(0x10000000000000000000000000000000000000000), v692(0x1)
    0x69b: v69b = AND v2d1, v699(0xffffffffffffffffffffffffffffffffffffffff)
    0x69c: v69c(0x0) = CONST 
    0x6a0: MSTORE v69c(0x0), v69b
    0x6a1: v6a1(0x2) = CONST 
    0x6a3: v6a3(0x20) = CONST 
    0x6a5: MSTORE v6a3(0x20), v6a1(0x2)
    0x6a6: v6a6(0x40) = CONST 
    0x6a9: v6a9 = SHA3 v69c(0x0), v6a6(0x40)
    0x6aa: v6aa = SLOAD v6a9
    0x6ac: v6ac = LT v2d4, v6aa
    0x6ad: v6ad = ISZERO v6ac
    0x6ae: v6ae(0x6b6) = CONST 
    0x6b1: JUMPI v6ae(0x6b6), v6ad

    Begin block 0x6b2
    prev=[0x691], succ=[]
    =================================
    0x6b2: v6b2(0x0) = CONST 
    0x6b5: REVERT v6b2(0x0), v6b2(0x0)

    Begin block 0x6b6
    prev=[0x691], succ=[0x6df]
    =================================
    0x6b7: v6b7(0x1) = CONST 
    0x6b9: v6b9(0xa0) = CONST 
    0x6bb: v6bb(0x2) = CONST 
    0x6bd: v6bd(0x10000000000000000000000000000000000000000) = EXP v6bb(0x2), v6b9(0xa0)
    0x6be: v6be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6bd(0x10000000000000000000000000000000000000000), v6b7(0x1)
    0x6c0: v6c0 = AND v2d1, v6be(0xffffffffffffffffffffffffffffffffffffffff)
    0x6c1: v6c1(0x0) = CONST 
    0x6c5: MSTORE v6c1(0x0), v6c0
    0x6c6: v6c6(0x2) = CONST 
    0x6c8: v6c8(0x20) = CONST 
    0x6ca: MSTORE v6c8(0x20), v6c6(0x2)
    0x6cb: v6cb(0x40) = CONST 
    0x6ce: v6ce = SHA3 v6c1(0x0), v6cb(0x40)
    0x6cf: v6cf = SLOAD v6ce
    0x6d0: v6d0(0x6df) = CONST 
    0x6d5: v6d5(0xffffffff) = CONST 
    0x6da: v6da(0x9ba) = CONST 
    0x6dd: v6dd(0x9ba) = AND v6da(0x9ba), v6d5(0xffffffff)
    0x6de: v6de_0 = CALLPRIVATE v6dd(0x9ba), v2d4, v6cf, v6d0(0x6df)

    Begin block 0x6df
    prev=[0x6b6], succ=[0x714]
    =================================
    0x6e0: v6e0(0x1) = CONST 
    0x6e2: v6e2(0xa0) = CONST 
    0x6e4: v6e4(0x2) = CONST 
    0x6e6: v6e6(0x10000000000000000000000000000000000000000) = EXP v6e4(0x2), v6e2(0xa0)
    0x6e7: v6e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6e6(0x10000000000000000000000000000000000000000), v6e0(0x1)
    0x6ea: v6ea = AND v2d1, v6e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x6eb: v6eb(0x0) = CONST 
    0x6ef: MSTORE v6eb(0x0), v6ea
    0x6f0: v6f0(0x2) = CONST 
    0x6f2: v6f2(0x20) = CONST 
    0x6f4: MSTORE v6f2(0x20), v6f0(0x2)
    0x6f5: v6f5(0x40) = CONST 
    0x6f9: v6f9 = SHA3 v6eb(0x0), v6f5(0x40)
    0x6fd: SSTORE v6f9, v6de_0
    0x700: v700 = AND v2cc, v6e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x702: MSTORE v6eb(0x0), v700
    0x703: v703 = SHA3 v6eb(0x0), v6f5(0x40)
    0x704: v704 = SLOAD v703
    0x705: v705(0x714) = CONST 
    0x70a: v70a(0xffffffff) = CONST 
    0x70f: v70f(0x9ba) = CONST 
    0x712: v712(0x9ba) = AND v70f(0x9ba), v70a(0xffffffff)
    0x713: v713_0 = CALLPRIVATE v712(0x9ba), v2d4, v704, v705(0x714)

    Begin block 0x714
    prev=[0x6df], succ=[0xb1ee]
    =================================
    0x715: v715(0x1) = CONST 
    0x717: v717(0xa0) = CONST 
    0x719: v719(0x2) = CONST 
    0x71b: v71b(0x10000000000000000000000000000000000000000) = EXP v719(0x2), v717(0xa0)
    0x71c: v71c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v71b(0x10000000000000000000000000000000000000000), v715(0x1)
    0x71f: v71f = AND v2cc, v71c(0xffffffffffffffffffffffffffffffffffffffff)
    0x720: v720(0x0) = CONST 
    0x724: MSTORE v720(0x0), v71f
    0x725: v725(0x2) = CONST 
    0x727: v727(0x20) = CONST 
    0x72b: MSTORE v727(0x20), v725(0x2)
    0x72c: v72c(0x40) = CONST 
    0x731: v731 = SHA3 v720(0x0), v72c(0x40)
    0x735: SSTORE v731, v713_0
    0x737: v737 = MLOAD v72c(0x40)
    0x73a: MSTORE v737, v2d4
    0x73c: v73c = MLOAD v72c(0x40)
    0x741: v741 = AND v2d1, v71c(0xffffffffffffffffffffffffffffffffffffffff)
    0x743: v743(0x0) = CONST 
    0x746: v746 = MLOAD v743(0x0)
    0x747: v747(0x20) = CONST 
    0x749: v749(0x9d1) = CONST 
    0x751: MSTORE v743(0x0), v746
    0x756: v756 = SUB v737, v73c
    0x757: v757 = ADD v756, v727(0x20)
    0x759: LOG3 v73c, v757, v2fdf8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v741, v71f
    0x75d: JUMP v2bd(0xb1ee)
    0x2fdf8: v2fdf8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xb1ee
    prev=[0x714], succ=[]
    =================================
    0xb1ef: STOP 

}

function owner()() public {
    Begin block 0x2d9
    prev=[], succ=[0x2e1, 0x2e5]
    =================================
    0x2da: v2da = CALLVALUE 
    0x2dc: v2dc = ISZERO v2da
    0x2dd: v2dd(0x2e5) = CONST 
    0x2e0: JUMPI v2dd(0x2e5), v2dc

    Begin block 0x2e1
    prev=[0x2d9], succ=[]
    =================================
    0x2e1: v2e1(0x0) = CONST 
    0x2e4: REVERT v2e1(0x0), v2e1(0x0)

    Begin block 0x2e5
    prev=[0x2d9], succ=[0x75e]
    =================================
    0x2e7: v2e7(0x2ee) = CONST 
    0x2ea: v2ea(0x75e) = CONST 
    0x2ed: JUMP v2ea(0x75e)

    Begin block 0x75e
    prev=[0x2e5], succ=[0x2ee]
    =================================
    0x75f: v75f(0x0) = CONST 
    0x761: v761 = SLOAD v75f(0x0)
    0x762: v762(0x1) = CONST 
    0x764: v764(0xa0) = CONST 
    0x766: v766(0x2) = CONST 
    0x768: v768(0x10000000000000000000000000000000000000000) = EXP v766(0x2), v764(0xa0)
    0x769: v769(0xffffffffffffffffffffffffffffffffffffffff) = SUB v768(0x10000000000000000000000000000000000000000), v762(0x1)
    0x76a: v76a = AND v769(0xffffffffffffffffffffffffffffffffffffffff), v761
    0x76c: JUMP v2e7(0x2ee)

    Begin block 0x2ee
    prev=[0x75e], succ=[]
    =================================
    0x2ef: v2ef(0x40) = CONST 
    0x2f2: v2f2 = MLOAD v2ef(0x40)
    0x2f3: v2f3(0x1) = CONST 
    0x2f5: v2f5(0xa0) = CONST 
    0x2f7: v2f7(0x2) = CONST 
    0x2f9: v2f9(0x10000000000000000000000000000000000000000) = EXP v2f7(0x2), v2f5(0xa0)
    0x2fa: v2fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f9(0x10000000000000000000000000000000000000000), v2f3(0x1)
    0x2fd: v2fd = AND v76a, v2fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ff: MSTORE v2f2, v2fd
    0x300: v300 = MLOAD v2ef(0x40)
    0x304: v304 = SUB v2f2, v300
    0x305: v305(0x20) = CONST 
    0x307: v307 = ADD v305(0x20), v304
    0x309: RETURN v300, v307

}

function symbol()() public {
    Begin block 0x30a
    prev=[], succ=[0x312, 0x316]
    =================================
    0x30b: v30b = CALLVALUE 
    0x30d: v30d = ISZERO v30b
    0x30e: v30e(0x316) = CONST 
    0x311: JUMPI v30e(0x316), v30d

    Begin block 0x312
    prev=[0x30a], succ=[]
    =================================
    0x312: v312(0x0) = CONST 
    0x315: REVERT v312(0x0), v312(0x0)

    Begin block 0x316
    prev=[0x30a], succ=[0x76d]
    =================================
    0x318: v318(0xb20f) = CONST 
    0x31b: v31b(0x76d) = CONST 
    0x31e: JUMP v31b(0x76d)

    Begin block 0x76d
    prev=[0x316], succ=[0xb20f]
    =================================
    0x76e: v76e(0x40) = CONST 
    0x771: v771 = MLOAD v76e(0x40)
    0x774: v774 = ADD v76e(0x40), v771
    0x777: MSTORE v76e(0x40), v774
    0x778: v778(0x3) = CONST 
    0x77b: MSTORE v771, v778(0x3)
    0x77c: v77c(0x4e534e0000000000000000000000000000000000000000000000000000000000) = CONST 
    0x79d: v79d(0x20) = CONST 
    0x7a0: v7a0 = ADD v771, v79d(0x20)
    0x7a1: MSTORE v7a0, v77c(0x4e534e0000000000000000000000000000000000000000000000000000000000)
    0x7a3: JUMP v318(0xb20f)

    Begin block 0xb20f
    prev=[0x76d], succ=[0x1710x30a]
    =================================
    0xb210: vb210(0x40) = CONST 
    0xb213: vb213 = MLOAD vb210(0x40)
    0xb214: vb214(0x20) = CONST 
    0xb218: MSTORE vb213, vb214(0x20)
    0xb21a: vb21a = MLOAD v771
    0xb21d: vb21d = ADD vb213, vb214(0x20)
    0xb21e: MSTORE vb21d, vb21a
    0xb220: vb220 = MLOAD v771
    0xb227: vb227 = ADD vb213, vb210(0x40)
    0xb22a: vb22a = ADD v771, vb214(0x20)
    0xb22f: vb22f(0x0) = CONST 
    0xc516: vc516(0x171) = CONST 
    0xc536: JUMP vc516(0x171)

    Begin block 0x1710x30a
    prev=[0xb20f, 0x17a0x30a], succ=[0x17a0x30a, 0x1890x30a]
    =================================
    0x1710x30a_0x0: v17130a_0 = PHI vb22f(0x0), v30a184
    0x1740x30a: v30a174 = LT v17130a_0, vb220
    0x1750x30a: v30a175 = ISZERO v30a174
    0x1760x30a: v30a176(0x189) = CONST 
    0x1790x30a: JUMPI v30a176(0x189), v30a175

    Begin block 0x17a0x30a
    prev=[0x1710x30a], succ=[0x1710x30a]
    =================================
    0x17a0x30a_0x0: v17a30a_0 = PHI vb22f(0x0), v30a184
    0x17c0x30a: v30a17c = ADD v17a30a_0, vb22a
    0x17d0x30a: v30a17d = MLOAD v30a17c
    0x1800x30a: v30a180 = ADD v17a30a_0, vb227
    0x1810x30a: MSTORE v30a180, v30a17d
    0x1820x30a: v30a182(0x20) = CONST 
    0x1840x30a: v30a184 = ADD v30a182(0x20), v17a30a_0
    0x1850x30a: v30a185(0x171) = CONST 
    0x1880x30a: JUMP v30a185(0x171)

    Begin block 0x1890x30a
    prev=[0x1710x30a], succ=[0x1b60x30a, 0x19d0x30a]
    =================================
    0x1920x30a: v30a192 = ADD vb220, vb227
    0x1940x30a: v30a194(0x1f) = CONST 
    0x1960x30a: v30a196 = AND v30a194(0x1f), vb220
    0x1980x30a: v30a198 = ISZERO v30a196
    0x1990x30a: v30a199(0x1b6) = CONST 
    0x19c0x30a: JUMPI v30a199(0x1b6), v30a198

    Begin block 0x1b60x30a
    prev=[0x19d0x30a, 0x1890x30a], succ=[]
    =================================
    0x1b60x30a_0x1: v1b630a_1 = PHI v30a1b3, v30a192
    0x1bc0x30a: v30a1bc(0x40) = CONST 
    0x1be0x30a: v30a1be = MLOAD v30a1bc(0x40)
    0x1c10x30a: v30a1c1 = SUB v1b630a_1, v30a1be
    0x1c30x30a: RETURN v30a1be, v30a1c1

    Begin block 0x19d0x30a
    prev=[0x1890x30a], succ=[0x1b60x30a]
    =================================
    0x19f0x30a: v30a19f = SUB v30a192, v30a196
    0x1a10x30a: v30a1a1 = MLOAD v30a19f
    0x1a20x30a: v30a1a2(0x1) = CONST 
    0x1a50x30a: v30a1a5(0x20) = CONST 
    0x1a70x30a: v30a1a7 = SUB v30a1a5(0x20), v30a196
    0x1a80x30a: v30a1a8(0x100) = CONST 
    0x1ab0x30a: v30a1ab = EXP v30a1a8(0x100), v30a1a7
    0x1ac0x30a: v30a1ac = SUB v30a1ab, v30a1a2(0x1)
    0x1ad0x30a: v30a1ad = NOT v30a1ac
    0x1ae0x30a: v30a1ae = AND v30a1ad, v30a1a1
    0x1b00x30a: MSTORE v30a19f, v30a1ae
    0x1b10x30a: v30a1b1(0x20) = CONST 
    0x1b30x30a: v30a1b3 = ADD v30a1b1(0x20), v30a19f
    0x1e560x30a: v30a1e56(0x1b6) = CONST 
    0x1e760x30a: JUMP v30a1e56(0x1b6)

}

function transfer(address,uint256)() public {
    Begin block 0x31f
    prev=[], succ=[0x327, 0x32b]
    =================================
    0x320: v320 = CALLVALUE 
    0x322: v322 = ISZERO v320
    0x323: v323(0x32b) = CONST 
    0x326: JUMPI v323(0x32b), v322

    Begin block 0x327
    prev=[0x31f], succ=[]
    =================================
    0x327: v327(0x0) = CONST 
    0x32a: REVERT v327(0x0), v327(0x0)

    Begin block 0x32b
    prev=[0x31f], succ=[0x7a4]
    =================================
    0x32d: v32d(0xc556) = CONST 
    0x330: v330(0x1) = CONST 
    0x332: v332(0xa0) = CONST 
    0x334: v334(0x2) = CONST 
    0x336: v336(0x10000000000000000000000000000000000000000) = EXP v334(0x2), v332(0xa0)
    0x337: v337(0xffffffffffffffffffffffffffffffffffffffff) = SUB v336(0x10000000000000000000000000000000000000000), v330(0x1)
    0x338: v338(0x4) = CONST 
    0x33a: v33a = CALLDATALOAD v338(0x4)
    0x33b: v33b = AND v33a, v337(0xffffffffffffffffffffffffffffffffffffffff)
    0x33c: v33c(0x24) = CONST 
    0x33e: v33e = CALLDATALOAD v33c(0x24)
    0x33f: v33f(0x7a4) = CONST 
    0x342: JUMP v33f(0x7a4)

    Begin block 0x7a4
    prev=[0x32b], succ=[0x7bc, 0x7c0]
    =================================
    0x7a5: v7a5 = CALLER 
    0x7a6: v7a6(0x0) = CONST 
    0x7aa: MSTORE v7a6(0x0), v7a5
    0x7ab: v7ab(0x2) = CONST 
    0x7ad: v7ad(0x20) = CONST 
    0x7af: MSTORE v7ad(0x20), v7ab(0x2)
    0x7b0: v7b0(0x40) = CONST 
    0x7b3: v7b3 = SHA3 v7a6(0x0), v7b0(0x40)
    0x7b4: v7b4 = SLOAD v7b3
    0x7b6: v7b6 = GT v33e, v7b4
    0x7b7: v7b7 = ISZERO v7b6
    0x7b8: v7b8(0x7c0) = CONST 
    0x7bb: JUMPI v7b8(0x7c0), v7b7

    Begin block 0x7bc
    prev=[0x7a4], succ=[]
    =================================
    0x7bc: v7bc(0x0) = CONST 
    0x7bf: REVERT v7bc(0x0), v7bc(0x0)

    Begin block 0x7c0
    prev=[0x7a4], succ=[0x7e0]
    =================================
    0x7c1: v7c1 = CALLER 
    0x7c2: v7c2(0x0) = CONST 
    0x7c6: MSTORE v7c2(0x0), v7c1
    0x7c7: v7c7(0x2) = CONST 
    0x7c9: v7c9(0x20) = CONST 
    0x7cb: MSTORE v7c9(0x20), v7c7(0x2)
    0x7cc: v7cc(0x40) = CONST 
    0x7cf: v7cf = SHA3 v7c2(0x0), v7cc(0x40)
    0x7d0: v7d0 = SLOAD v7cf
    0x7d1: v7d1(0x7e0) = CONST 
    0x7d6: v7d6(0xffffffff) = CONST 
    0x7db: v7db(0x9a8) = CONST 
    0x7de: v7de(0x9a8) = AND v7db(0x9a8), v7d6(0xffffffff)
    0x7df: v7df_0 = CALLPRIVATE v7de(0x9a8), v33e, v7d0, v7d1(0x7e0)

    Begin block 0x7e0
    prev=[0x7c0], succ=[0x812]
    =================================
    0x7e1: v7e1 = CALLER 
    0x7e2: v7e2(0x0) = CONST 
    0x7e6: MSTORE v7e2(0x0), v7e1
    0x7e7: v7e7(0x2) = CONST 
    0x7e9: v7e9(0x20) = CONST 
    0x7eb: MSTORE v7e9(0x20), v7e7(0x2)
    0x7ec: v7ec(0x40) = CONST 
    0x7f0: v7f0 = SHA3 v7e2(0x0), v7ec(0x40)
    0x7f4: SSTORE v7f0, v7df_0
    0x7f5: v7f5(0x1) = CONST 
    0x7f7: v7f7(0xa0) = CONST 
    0x7f9: v7f9(0x2) = CONST 
    0x7fb: v7fb(0x10000000000000000000000000000000000000000) = EXP v7f9(0x2), v7f7(0xa0)
    0x7fc: v7fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7fb(0x10000000000000000000000000000000000000000), v7f5(0x1)
    0x7fe: v7fe = AND v33b, v7fc(0xffffffffffffffffffffffffffffffffffffffff)
    0x800: MSTORE v7e2(0x0), v7fe
    0x801: v801 = SHA3 v7e2(0x0), v7ec(0x40)
    0x802: v802 = SLOAD v801
    0x803: v803(0x812) = CONST 
    0x808: v808(0xffffffff) = CONST 
    0x80d: v80d(0x9ba) = CONST 
    0x810: v810(0x9ba) = AND v80d(0x9ba), v808(0xffffffff)
    0x811: v811_0 = CALLPRIVATE v810(0x9ba), v33e, v802, v803(0x812)

    Begin block 0x812
    prev=[0x7e0], succ=[0xc556]
    =================================
    0x813: v813(0x1) = CONST 
    0x815: v815(0xa0) = CONST 
    0x817: v817(0x2) = CONST 
    0x819: v819(0x10000000000000000000000000000000000000000) = EXP v817(0x2), v815(0xa0)
    0x81a: v81a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v819(0x10000000000000000000000000000000000000000), v813(0x1)
    0x81c: v81c = AND v33b, v81a(0xffffffffffffffffffffffffffffffffffffffff)
    0x81d: v81d(0x0) = CONST 
    0x821: MSTORE v81d(0x0), v81c
    0x822: v822(0x2) = CONST 
    0x824: v824(0x20) = CONST 
    0x828: MSTORE v824(0x20), v822(0x2)
    0x829: v829(0x40) = CONST 
    0x82e: v82e = SHA3 v81d(0x0), v829(0x40)
    0x832: SSTORE v82e, v811_0
    0x834: v834 = MLOAD v829(0x40)
    0x837: MSTORE v834, v33e
    0x839: v839 = MLOAD v829(0x40)
    0x83c: v83c = CALLER 
    0x83e: v83e(0x0) = CONST 
    0x841: v841 = MLOAD v83e(0x0)
    0x842: v842(0x20) = CONST 
    0x844: v844(0x9d1) = CONST 
    0x84c: MSTORE v83e(0x0), v841
    0x850: v850 = SUB v834, v839
    0x853: v853 = ADD v824(0x20), v850
    0x855: LOG3 v839, v853, v311f8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v83c, v81c
    0x857: v857(0x1) = CONST 
    0x85d: JUMP v32d(0xc556)
    0x311f8: v311f8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xc556
    prev=[0x812], succ=[]
    =================================
    0xc557: vc557(0x40) = CONST 
    0xc55a: vc55a = MLOAD vc557(0x40)
    0xc55c: vc55c = ISZERO v857(0x1)
    0xc55d: vc55d = ISZERO vc55c
    0xc55f: MSTORE vc55a, vc55d
    0xc560: vc560 = MLOAD vc557(0x40)
    0xc564: vc564 = SUB vc55a, vc560
    0xc565: vc565(0x20) = CONST 
    0xc567: vc567 = ADD vc565(0x20), vc564
    0xc569: RETURN vc560, vc567

}

function allowance(address,address)() public {
    Begin block 0x343
    prev=[], succ=[0x34b, 0x34f]
    =================================
    0x344: v344 = CALLVALUE 
    0x346: v346 = ISZERO v344
    0x347: v347(0x34f) = CONST 
    0x34a: JUMPI v347(0x34f), v346

    Begin block 0x34b
    prev=[0x343], succ=[]
    =================================
    0x34b: v34b(0x0) = CONST 
    0x34e: REVERT v34b(0x0), v34b(0x0)

    Begin block 0x34f
    prev=[0x343], succ=[0x85e]
    =================================
    0x351: v351(0xc589) = CONST 
    0x354: v354(0x1) = CONST 
    0x356: v356(0xa0) = CONST 
    0x358: v358(0x2) = CONST 
    0x35a: v35a(0x10000000000000000000000000000000000000000) = EXP v358(0x2), v356(0xa0)
    0x35b: v35b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v35a(0x10000000000000000000000000000000000000000), v354(0x1)
    0x35c: v35c(0x4) = CONST 
    0x35e: v35e = CALLDATALOAD v35c(0x4)
    0x360: v360 = AND v35b(0xffffffffffffffffffffffffffffffffffffffff), v35e
    0x362: v362(0x24) = CONST 
    0x364: v364 = CALLDATALOAD v362(0x24)
    0x365: v365 = AND v364, v35b(0xffffffffffffffffffffffffffffffffffffffff)
    0x366: v366(0x85e) = CONST 
    0x369: JUMP v366(0x85e)

    Begin block 0x85e
    prev=[0x34f], succ=[0xc589]
    =================================
    0x85f: v85f(0x1) = CONST 
    0x861: v861(0xa0) = CONST 
    0x863: v863(0x2) = CONST 
    0x865: v865(0x10000000000000000000000000000000000000000) = EXP v863(0x2), v861(0xa0)
    0x866: v866(0xffffffffffffffffffffffffffffffffffffffff) = SUB v865(0x10000000000000000000000000000000000000000), v85f(0x1)
    0x869: v869 = AND v866(0xffffffffffffffffffffffffffffffffffffffff), v360
    0x86a: v86a(0x0) = CONST 
    0x86e: MSTORE v86a(0x0), v869
    0x86f: v86f(0x4) = CONST 
    0x871: v871(0x20) = CONST 
    0x875: MSTORE v871(0x20), v86f(0x4)
    0x876: v876(0x40) = CONST 
    0x87a: v87a = SHA3 v86a(0x0), v876(0x40)
    0x87e: v87e = AND v866(0xffffffffffffffffffffffffffffffffffffffff), v365
    0x880: MSTORE v86a(0x0), v87e
    0x884: MSTORE v871(0x20), v87a
    0x885: v885 = SHA3 v86a(0x0), v876(0x40)
    0x886: v886 = SLOAD v885
    0x888: JUMP v351(0xc589)

    Begin block 0xc589
    prev=[0x85e], succ=[]
    =================================
    0xc58a: vc58a(0x40) = CONST 
    0xc58d: vc58d = MLOAD vc58a(0x40)
    0xc590: MSTORE vc58d, v886
    0xc591: vc591 = MLOAD vc58a(0x40)
    0xc595: vc595 = SUB vc58d, vc591
    0xc596: vc596(0x20) = CONST 
    0xc598: vc598 = ADD vc596(0x20), vc595
    0xc59a: RETURN vc591, vc598

}

function NSN(address)() public {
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
    prev=[0x36a], succ=[0x889]
    =================================
    0x378: v378(0xc5ba) = CONST 
    0x37b: v37b(0x1) = CONST 
    0x37d: v37d(0xa0) = CONST 
    0x37f: v37f(0x2) = CONST 
    0x381: v381(0x10000000000000000000000000000000000000000) = EXP v37f(0x2), v37d(0xa0)
    0x382: v382(0xffffffffffffffffffffffffffffffffffffffff) = SUB v381(0x10000000000000000000000000000000000000000), v37b(0x1)
    0x383: v383(0x4) = CONST 
    0x385: v385 = CALLDATALOAD v383(0x4)
    0x386: v386 = AND v385, v382(0xffffffffffffffffffffffffffffffffffffffff)
    0x387: v387(0x889) = CONST 
    0x38a: JUMP v387(0x889)

    Begin block 0x889
    prev=[0x376], succ=[0x89c, 0x8a0]
    =================================
    0x88a: v88a(0x0) = CONST 
    0x88c: v88c = SLOAD v88a(0x0)
    0x88d: v88d(0x1) = CONST 
    0x88f: v88f(0xa0) = CONST 
    0x891: v891(0x2) = CONST 
    0x893: v893(0x10000000000000000000000000000000000000000) = EXP v891(0x2), v88f(0xa0)
    0x894: v894(0xffffffffffffffffffffffffffffffffffffffff) = SUB v893(0x10000000000000000000000000000000000000000), v88d(0x1)
    0x895: v895 = AND v894(0xffffffffffffffffffffffffffffffffffffffff), v88c
    0x896: v896 = CALLER 
    0x897: v897 = EQ v896, v895
    0x898: v898(0x8a0) = CONST 
    0x89b: JUMPI v898(0x8a0), v897

    Begin block 0x89c
    prev=[0x889], succ=[]
    =================================
    0x89c: v89c(0x0) = CONST 
    0x89f: REVERT v89c(0x0), v89c(0x0)

    Begin block 0x8a0
    prev=[0x889], succ=[0x8b3, 0x8b7]
    =================================
    0x8a1: v8a1(0x0) = CONST 
    0x8a3: v8a3 = SLOAD v8a1(0x0)
    0x8a4: v8a4(0x1) = CONST 
    0x8a6: v8a6(0xa0) = CONST 
    0x8a8: v8a8(0x2) = CONST 
    0x8aa: v8aa(0x10000000000000000000000000000000000000000) = EXP v8a8(0x2), v8a6(0xa0)
    0x8ab: v8ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8aa(0x10000000000000000000000000000000000000000), v8a4(0x1)
    0x8ac: v8ac = AND v8ab(0xffffffffffffffffffffffffffffffffffffffff), v8a3
    0x8ad: v8ad = CALLER 
    0x8ae: v8ae = EQ v8ad, v8ac
    0x8af: v8af(0x8b7) = CONST 
    0x8b2: JUMPI v8af(0x8b7), v8ae

    Begin block 0x8b3
    prev=[0x8a0], succ=[]
    =================================
    0x8b3: v8b3(0x0) = CONST 
    0x8b6: REVERT v8b3(0x0), v8b3(0x0)

    Begin block 0x8b7
    prev=[0x8a0], succ=[0xc5ba]
    =================================
    0x8b8: v8b8(0x3) = CONST 
    0x8bb: v8bb = SLOAD v8b8(0x3)
    0x8bc: v8bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d1: v8d1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v8bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x8d2: v8d2 = AND v8d1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v8bb
    0x8d3: v8d3(0x1) = CONST 
    0x8d5: v8d5(0xa0) = CONST 
    0x8d7: v8d7(0x2) = CONST 
    0x8d9: v8d9(0x10000000000000000000000000000000000000000) = EXP v8d7(0x2), v8d5(0xa0)
    0x8da: v8da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8d9(0x10000000000000000000000000000000000000000), v8d3(0x1)
    0x8de: v8de = AND v8da(0xffffffffffffffffffffffffffffffffffffffff), v386
    0x8e1: v8e1 = OR v8de, v8d2
    0x8e3: SSTORE v8b8(0x3), v8e1
    0x8e4: v8e4(0xb2d05e00) = CONST 
    0x8e9: v8e9(0x1) = CONST 
    0x8ed: SSTORE v8e9(0x1), v8e4(0xb2d05e00)
    0x8ee: v8ee(0x0) = CONST 
    0x8f2: MSTORE v8ee(0x0), v8de
    0x8f3: v8f3(0x2) = CONST 
    0x8f5: v8f5(0x20) = CONST 
    0x8f7: MSTORE v8f5(0x20), v8f3(0x2)
    0x8f8: v8f8(0x40) = CONST 
    0x8fc: v8fc = SHA3 v8ee(0x0), v8f8(0x40)
    0x8fd: SSTORE v8fc, v8e4(0xb2d05e00)
    0x8fe: JUMP v378(0xc5ba)

    Begin block 0xc5ba
    prev=[0x8b7], succ=[]
    =================================
    0xc5bb: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x38b
    prev=[], succ=[0x393, 0x397]
    =================================
    0x38c: v38c = CALLVALUE 
    0x38e: v38e = ISZERO v38c
    0x38f: v38f(0x397) = CONST 
    0x392: JUMPI v38f(0x397), v38e

    Begin block 0x393
    prev=[0x38b], succ=[]
    =================================
    0x393: v393(0x0) = CONST 
    0x396: REVERT v393(0x0), v393(0x0)

    Begin block 0x397
    prev=[0x38b], succ=[0x8ff]
    =================================
    0x399: v399(0xc5db) = CONST 
    0x39c: v39c(0x1) = CONST 
    0x39e: v39e(0xa0) = CONST 
    0x3a0: v3a0(0x2) = CONST 
    0x3a2: v3a2(0x10000000000000000000000000000000000000000) = EXP v3a0(0x2), v39e(0xa0)
    0x3a3: v3a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a2(0x10000000000000000000000000000000000000000), v39c(0x1)
    0x3a4: v3a4(0x4) = CONST 
    0x3a6: v3a6 = CALLDATALOAD v3a4(0x4)
    0x3a7: v3a7 = AND v3a6, v3a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a8: v3a8(0x8ff) = CONST 
    0x3ab: JUMP v3a8(0x8ff)

    Begin block 0x8ff
    prev=[0x397], succ=[0x912, 0x916]
    =================================
    0x900: v900(0x0) = CONST 
    0x902: v902 = SLOAD v900(0x0)
    0x903: v903(0x1) = CONST 
    0x905: v905(0xa0) = CONST 
    0x907: v907(0x2) = CONST 
    0x909: v909(0x10000000000000000000000000000000000000000) = EXP v907(0x2), v905(0xa0)
    0x90a: v90a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v909(0x10000000000000000000000000000000000000000), v903(0x1)
    0x90b: v90b = AND v90a(0xffffffffffffffffffffffffffffffffffffffff), v902
    0x90c: v90c = CALLER 
    0x90d: v90d = EQ v90c, v90b
    0x90e: v90e(0x916) = CONST 
    0x911: JUMPI v90e(0x916), v90d

    Begin block 0x912
    prev=[0x8ff], succ=[]
    =================================
    0x912: v912(0x0) = CONST 
    0x915: REVERT v912(0x0), v912(0x0)

    Begin block 0x916
    prev=[0x8ff], succ=[0x929, 0x92d]
    =================================
    0x917: v917(0x0) = CONST 
    0x919: v919 = SLOAD v917(0x0)
    0x91a: v91a(0x1) = CONST 
    0x91c: v91c(0xa0) = CONST 
    0x91e: v91e(0x2) = CONST 
    0x920: v920(0x10000000000000000000000000000000000000000) = EXP v91e(0x2), v91c(0xa0)
    0x921: v921(0xffffffffffffffffffffffffffffffffffffffff) = SUB v920(0x10000000000000000000000000000000000000000), v91a(0x1)
    0x922: v922 = AND v921(0xffffffffffffffffffffffffffffffffffffffff), v919
    0x923: v923 = CALLER 
    0x924: v924 = EQ v923, v922
    0x925: v925(0x92d) = CONST 
    0x928: JUMPI v925(0x92d), v924

    Begin block 0x929
    prev=[0x916], succ=[]
    =================================
    0x929: v929(0x0) = CONST 
    0x92c: REVERT v929(0x0), v929(0x0)

    Begin block 0x92d
    prev=[0x916], succ=[0x93e, 0x942]
    =================================
    0x92e: v92e(0x1) = CONST 
    0x930: v930(0xa0) = CONST 
    0x932: v932(0x2) = CONST 
    0x934: v934(0x10000000000000000000000000000000000000000) = EXP v932(0x2), v930(0xa0)
    0x935: v935(0xffffffffffffffffffffffffffffffffffffffff) = SUB v934(0x10000000000000000000000000000000000000000), v92e(0x1)
    0x937: v937 = AND v3a7, v935(0xffffffffffffffffffffffffffffffffffffffff)
    0x938: v938 = ISZERO v937
    0x939: v939 = ISZERO v938
    0x93a: v93a(0x942) = CONST 
    0x93d: JUMPI v93a(0x942), v939

    Begin block 0x93e
    prev=[0x92d], succ=[]
    =================================
    0x93e: v93e(0x0) = CONST 
    0x941: REVERT v93e(0x0), v93e(0x0)

    Begin block 0x942
    prev=[0x92d], succ=[0xc5db]
    =================================
    0x943: v943(0x0) = CONST 
    0x946: v946 = SLOAD v943(0x0)
    0x947: v947(0x40) = CONST 
    0x949: v949 = MLOAD v947(0x40)
    0x94a: v94a(0x1) = CONST 
    0x94c: v94c(0xa0) = CONST 
    0x94e: v94e(0x2) = CONST 
    0x950: v950(0x10000000000000000000000000000000000000000) = EXP v94e(0x2), v94c(0xa0)
    0x951: v951(0xffffffffffffffffffffffffffffffffffffffff) = SUB v950(0x10000000000000000000000000000000000000000), v94a(0x1)
    0x954: v954 = AND v3a7, v951(0xffffffffffffffffffffffffffffffffffffffff)
    0x957: v957 = AND v946, v951(0xffffffffffffffffffffffffffffffffffffffff)
    0x959: v959(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x97b: LOG3 v949, v943(0x0), v959(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v957, v954
    0x97c: v97c(0x0) = CONST 
    0x97f: v97f = SLOAD v97c(0x0)
    0x980: v980(0x1) = CONST 
    0x982: v982(0xa0) = CONST 
    0x984: v984(0x2) = CONST 
    0x986: v986(0x10000000000000000000000000000000000000000) = EXP v984(0x2), v982(0xa0)
    0x987: v987(0xffffffffffffffffffffffffffffffffffffffff) = SUB v986(0x10000000000000000000000000000000000000000), v980(0x1)
    0x989: v989 = AND v3a7, v987(0xffffffffffffffffffffffffffffffffffffffff)
    0x98a: v98a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x99f: v99f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v98a(0xffffffffffffffffffffffffffffffffffffffff)
    0x9a2: v9a2 = AND v97f, v99f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x9a3: v9a3 = OR v9a2, v989
    0x9a5: SSTORE v97c(0x0), v9a3
    0x9a7: JUMP v399(0xc5db)

    Begin block 0xc5db
    prev=[0x942], succ=[]
    =================================
    0xc5dc: STOP 

}

function balanceOf(address)() public {
    Begin block 0x514c
    prev=[], succ=[0x28960x514c]
    =================================
    0x7714: v7714(0x2896) = CONST 
    0x7734: JUMP v7714(0x2896)

    Begin block 0x28960x514c
    prev=[0x514c], succ=[0x29a0x514c, 0x2960x514c]
    =================================
    0x28f0x514c: v514c28f = CALLVALUE 
    0x2910x514c: v514c291 = ISZERO v514c28f
    0x2920x514c: v514c292(0x29a) = CONST 
    0x2950x514c: JUMPI v514c292(0x29a), v514c291

    Begin block 0x29a0x514c
    prev=[0x28960x514c], succ=[0x65f0x514c]
    =================================
    0x29c0x514c: v514c29c(0xb1bd) = CONST 
    0x29f0x514c: v514c29f(0x1) = CONST 
    0x2a10x514c: v514c2a1(0xa0) = CONST 
    0x2a30x514c: v514c2a3(0x2) = CONST 
    0x2a50x514c: v514c2a5(0x10000000000000000000000000000000000000000) = EXP v514c2a3(0x2), v514c2a1(0xa0)
    0x2a60x514c: v514c2a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v514c2a5(0x10000000000000000000000000000000000000000), v514c29f(0x1)
    0x2a70x514c: v514c2a7(0x4) = CONST 
    0x2a90x514c: v514c2a9 = CALLDATALOAD v514c2a7(0x4)
    0x2aa0x514c: v514c2aa = AND v514c2a9, v514c2a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ab0x514c: v514c2ab(0x65f) = CONST 
    0x2ae0x514c: JUMP v514c2ab(0x65f)

    Begin block 0x65f0x514c
    prev=[0x29a0x514c], succ=[0xb1bd0x514c]
    =================================
    0x6600x514c: v514c660(0x1) = CONST 
    0x6620x514c: v514c662(0xa0) = CONST 
    0x6640x514c: v514c664(0x2) = CONST 
    0x6660x514c: v514c666(0x10000000000000000000000000000000000000000) = EXP v514c664(0x2), v514c662(0xa0)
    0x6670x514c: v514c667(0xffffffffffffffffffffffffffffffffffffffff) = SUB v514c666(0x10000000000000000000000000000000000000000), v514c660(0x1)
    0x6680x514c: v514c668 = AND v514c667(0xffffffffffffffffffffffffffffffffffffffff), v514c2aa
    0x6690x514c: v514c669(0x0) = CONST 
    0x66d0x514c: MSTORE v514c669(0x0), v514c668
    0x66e0x514c: v514c66e(0x2) = CONST 
    0x6700x514c: v514c670(0x20) = CONST 
    0x6720x514c: MSTORE v514c670(0x20), v514c66e(0x2)
    0x6730x514c: v514c673(0x40) = CONST 
    0x6760x514c: v514c676 = SHA3 v514c669(0x0), v514c673(0x40)
    0x6770x514c: v514c677 = SLOAD v514c676
    0x6790x514c: JUMP v514c29c(0xb1bd)

    Begin block 0xb1bd0x514c
    prev=[0x65f0x514c], succ=[]
    =================================
    0xb1be0x514c: v514cb1be(0x40) = CONST 
    0xb1c10x514c: v514cb1c1 = MLOAD v514cb1be(0x40)
    0xb1c40x514c: MSTORE v514cb1c1, v514c677
    0xb1c50x514c: v514cb1c5 = MLOAD v514cb1be(0x40)
    0xb1c90x514c: v514cb1c9 = SUB v514cb1c1, v514cb1c5
    0xb1ca0x514c: v514cb1ca(0x20) = CONST 
    0xb1cc0x514c: v514cb1cc = ADD v514cb1ca(0x20), v514cb1c9
    0xb1ce0x514c: RETURN v514cb1c5, v514cb1cc

    Begin block 0x2960x514c
    prev=[0x28960x514c], succ=[]
    =================================
    0x2960x514c: v514c296(0x0) = CONST 
    0x2990x514c: REVERT v514c296(0x0), v514c296(0x0)

}

function 0x5ef(v5efarg0) private {
    Begin block 0x5ef
    prev=[], succ=[0x603, 0x607]
    =================================
    0x5f0: v5f0(0x0) = CONST 
    0x5f3: v5f3 = SLOAD v5f0(0x0)
    0x5f4: v5f4(0x1) = CONST 
    0x5f6: v5f6(0xa0) = CONST 
    0x5f8: v5f8(0x2) = CONST 
    0x5fa: v5fa(0x10000000000000000000000000000000000000000) = EXP v5f8(0x2), v5f6(0xa0)
    0x5fb: v5fb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5fa(0x10000000000000000000000000000000000000000), v5f4(0x1)
    0x5fc: v5fc = AND v5fb(0xffffffffffffffffffffffffffffffffffffffff), v5f3
    0x5fd: v5fd = CALLER 
    0x5fe: v5fe = EQ v5fd, v5fc
    0x5ff: v5ff(0x607) = CONST 
    0x602: JUMPI v5ff(0x607), v5fe

    Begin block 0x603
    prev=[0x5ef], succ=[]
    =================================
    0x603: v603(0x0) = CONST 
    0x606: REVERT v603(0x0), v603(0x0)

    Begin block 0x607
    prev=[0x5ef], succ=[0x61a, 0x61e]
    =================================
    0x608: v608(0x0) = CONST 
    0x60a: v60a = SLOAD v608(0x0)
    0x60b: v60b(0x1) = CONST 
    0x60d: v60d(0xa0) = CONST 
    0x60f: v60f(0x2) = CONST 
    0x611: v611(0x10000000000000000000000000000000000000000) = EXP v60f(0x2), v60d(0xa0)
    0x612: v612(0xffffffffffffffffffffffffffffffffffffffff) = SUB v611(0x10000000000000000000000000000000000000000), v60b(0x1)
    0x613: v613 = AND v612(0xffffffffffffffffffffffffffffffffffffffff), v60a
    0x614: v614 = CALLER 
    0x615: v615 = EQ v614, v613
    0x616: v616(0x61e) = CONST 
    0x619: JUMPI v616(0x61e), v615

    Begin block 0x61a
    prev=[0x607], succ=[]
    =================================
    0x61a: v61a(0x0) = CONST 
    0x61d: REVERT v61a(0x0), v61a(0x0)

    Begin block 0x61e
    prev=[0x607], succ=[0x652, 0x65b]
    =================================
    0x620: v620(0x0) = CONST 
    0x623: v623 = SLOAD v620(0x0)
    0x624: v624(0x40) = CONST 
    0x626: v626 = MLOAD v624(0x40)
    0x627: v627 = ADDRESS 
    0x628: v628 = BALANCE v627
    0x62a: v62a(0x1) = CONST 
    0x62c: v62c(0xa0) = CONST 
    0x62e: v62e(0x2) = CONST 
    0x630: v630(0x10000000000000000000000000000000000000000) = EXP v62e(0x2), v62c(0xa0)
    0x631: v631(0xffffffffffffffffffffffffffffffffffffffff) = SUB v630(0x10000000000000000000000000000000000000000), v62a(0x1)
    0x634: v634 = AND v623, v631(0xffffffffffffffffffffffffffffffffffffffff)
    0x636: v636(0x8fc) = CONST 
    0x63a: v63a = ISZERO v628
    0x63b: v63b = MUL v63a, v636(0x8fc)
    0x645: v645 = CALL v63b, v634, v628, v626, v620(0x0), v626, v620(0x0)
    0x64b: v64b = ISZERO v645
    0x64d: v64d = ISZERO v64b
    0x64e: v64e(0x65b) = CONST 
    0x651: JUMPI v64e(0x65b), v64d

    Begin block 0x652
    prev=[0x61e], succ=[]
    =================================
    0x652: v652 = RETURNDATASIZE 
    0x653: v653(0x0) = CONST 
    0x656: RETURNDATACOPY v653(0x0), v653(0x0), v652
    0x657: v657 = RETURNDATASIZE 
    0x658: v658(0x0) = CONST 
    0x65a: REVERT v658(0x0), v657

    Begin block 0x65b
    prev=[0x61e], succ=[]
    =================================
    0x65e: RETURNPRIVATE v5efarg0

}

function showMyTokenBalance(address)() public {
    Begin block 0x7754
    prev=[], succ=[0x28960x7754]
    =================================
    0x9d1c: v9d1c(0x2896) = CONST 
    0x9d3c: JUMP v9d1c(0x2896)

    Begin block 0x28960x7754
    prev=[0x7754], succ=[0x2960x7754, 0x29a0x7754]
    =================================
    0x28f0x7754: v775428f = CALLVALUE 
    0x2910x7754: v7754291 = ISZERO v775428f
    0x2920x7754: v7754292(0x29a) = CONST 
    0x2950x7754: JUMPI v7754292(0x29a), v7754291

    Begin block 0x2960x7754
    prev=[0x28960x7754], succ=[]
    =================================
    0x2960x7754: v7754296(0x0) = CONST 
    0x2990x7754: REVERT v7754296(0x0), v7754296(0x0)

    Begin block 0x29a0x7754
    prev=[0x28960x7754], succ=[0x65f0x7754]
    =================================
    0x29c0x7754: v775429c(0xb1bd) = CONST 
    0x29f0x7754: v775429f(0x1) = CONST 
    0x2a10x7754: v77542a1(0xa0) = CONST 
    0x2a30x7754: v77542a3(0x2) = CONST 
    0x2a50x7754: v77542a5(0x10000000000000000000000000000000000000000) = EXP v77542a3(0x2), v77542a1(0xa0)
    0x2a60x7754: v77542a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v77542a5(0x10000000000000000000000000000000000000000), v775429f(0x1)
    0x2a70x7754: v77542a7(0x4) = CONST 
    0x2a90x7754: v77542a9 = CALLDATALOAD v77542a7(0x4)
    0x2aa0x7754: v77542aa = AND v77542a9, v77542a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ab0x7754: v77542ab(0x65f) = CONST 
    0x2ae0x7754: JUMP v77542ab(0x65f)

    Begin block 0x65f0x7754
    prev=[0x29a0x7754], succ=[0xb1bd0x7754]
    =================================
    0x6600x7754: v7754660(0x1) = CONST 
    0x6620x7754: v7754662(0xa0) = CONST 
    0x6640x7754: v7754664(0x2) = CONST 
    0x6660x7754: v7754666(0x10000000000000000000000000000000000000000) = EXP v7754664(0x2), v7754662(0xa0)
    0x6670x7754: v7754667(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7754666(0x10000000000000000000000000000000000000000), v7754660(0x1)
    0x6680x7754: v7754668 = AND v7754667(0xffffffffffffffffffffffffffffffffffffffff), v77542aa
    0x6690x7754: v7754669(0x0) = CONST 
    0x66d0x7754: MSTORE v7754669(0x0), v7754668
    0x66e0x7754: v775466e(0x2) = CONST 
    0x6700x7754: v7754670(0x20) = CONST 
    0x6720x7754: MSTORE v7754670(0x20), v775466e(0x2)
    0x6730x7754: v7754673(0x40) = CONST 
    0x6760x7754: v7754676 = SHA3 v7754669(0x0), v7754673(0x40)
    0x6770x7754: v7754677 = SLOAD v7754676
    0x6790x7754: JUMP v775429c(0xb1bd)

    Begin block 0xb1bd0x7754
    prev=[0x65f0x7754], succ=[]
    =================================
    0xb1be0x7754: v7754b1be(0x40) = CONST 
    0xb1c10x7754: v7754b1c1 = MLOAD v7754b1be(0x40)
    0xb1c40x7754: MSTORE v7754b1c1, v7754677
    0xb1c50x7754: v7754b1c5 = MLOAD v7754b1be(0x40)
    0xb1c90x7754: v7754b1c9 = SUB v7754b1c1, v7754b1c5
    0xb1ca0x7754: v7754b1ca(0x20) = CONST 
    0xb1cc0x7754: v7754b1cc = ADD v7754b1ca(0x20), v7754b1c9
    0xb1ce0x7754: RETURN v7754b1c5, v7754b1cc

}

function 0x9a8(v9a8arg0, v9a8arg1, v9a8arg2) private {
    Begin block 0x9a8
    prev=[], succ=[0x9b3, 0x9b4]
    =================================
    0x9a9: v9a9(0x0) = CONST 
    0x9ad: v9ad = GT v9a8arg0, v9a8arg1
    0x9ae: v9ae = ISZERO v9ad
    0x9af: v9af(0x9b4) = CONST 
    0x9b2: JUMPI v9af(0x9b4), v9ae

    Begin block 0x9b3
    prev=[0x9a8], succ=[]
    =================================
    0x9b3: THROW 

    Begin block 0x9b4
    prev=[0x9a8], succ=[]
    =================================
    0x9b7: v9b7 = SUB v9a8arg1, v9a8arg0
    0x9b9: RETURNPRIVATE v9a8arg2, v9b7

}

function 0x9ba(v9baarg0, v9baarg1, v9baarg2) private {
    Begin block 0x9ba
    prev=[], succ=[0x9c8, 0x9c9]
    =================================
    0x9bb: v9bb(0x0) = CONST 
    0x9bf: v9bf = ADD v9baarg0, v9baarg1
    0x9c2: v9c2 = LT v9bf, v9baarg1
    0x9c3: v9c3 = ISZERO v9c2
    0x9c4: v9c4(0x9c9) = CONST 
    0x9c7: JUMPI v9c4(0x9c9), v9c3

    Begin block 0x9c8
    prev=[0x9ba], succ=[]
    =================================
    0x9c8: THROW 

    Begin block 0x9c9
    prev=[0x9ba], succ=[]
    =================================
    0x9cf: RETURNPRIVATE v9baarg2, v9bf

}

function fallback()() public {
    Begin block 0xe5
    prev=[], succ=[0xf3, 0xf4]
    =================================
    0xe6: ve6(0x0) = CONST 
    0xe8: ve8(0x5) = CONST 
    0xea: vea = SLOAD ve8(0x5)
    0xeb: veb = CALLVALUE 
    0xed: ved = ISZERO vea
    0xee: vee = ISZERO ved
    0xef: vef(0xf4) = CONST 
    0xf2: JUMPI vef(0xf4), vee

    Begin block 0xf3
    prev=[0xe5], succ=[]
    =================================
    0xf3: THROW 

    Begin block 0xf4
    prev=[0xe5], succ=[]
    =================================
    0xf5: vf5 = CALLER 
    0xf6: vf6(0x0) = CONST 
    0xfa: MSTORE vf6(0x0), vf5
    0xfb: vfb(0x2) = CONST 
    0xfd: vfd(0x20) = CONST 
    0x101: MSTORE vfd(0x20), vfb(0x2)
    0x102: v102(0x40) = CONST 
    0x106: v106 = SHA3 vf6(0x0), v102(0x40)
    0x108: v108 = SLOAD v106
    0x10c: v10c = DIV veb, vea
    0x10f: v10f = ADD v10c, v108
    0x112: SSTORE v106, v10f
    0x114: v114 = MLOAD v102(0x40)
    0x117: MSTORE v114, v10c
    0x119: v119 = MLOAD v102(0x40)
    0x121: v121(0x0) = CONST 
    0x124: v124 = MLOAD v121(0x0)
    0x125: v125(0x20) = CONST 
    0x127: v127(0x9d1) = CONST 
    0x12f: MSTORE v121(0x0), v124
    0x134: v134 = SUB v114, v119
    0x135: v135 = ADD v134, vfd(0x20)
    0x137: LOG3 v119, v135, v249f8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vf6(0x0), vf5
    0x139: STOP 
    0x249f8: v249f8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

}

