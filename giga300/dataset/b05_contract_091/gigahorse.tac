// ---- Gigahorse recovered facts ----
// Contract: b05_contract_091
// Public functions (15):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   icoEndtime()  [0xd211fe86]
//   icoHolder()  [0xa2ebb20b]
//   icoRatio()  [0xb3b8c620]
//   icoSender()  [0xde28fc1d]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdraw()  [0x3ccfd60b]
// Storage (10 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
// Access-guarded functions (1):
//   transferFrom(address,address,uint256) guarded by 0x5
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1da84]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x14484: v14484(0x1da84) = CONST 
    0x144a4: JUMPI v14484(0x1da84), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x1e484]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x14e84: v14e84(0x1e484) = CONST 
    0x14ea4: JUMPI v14e84(0x1e484), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x1ee84]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x15884: v15884(0x1ee84) = CONST 
    0x158a4: JUMPI v15884(0x1ee84), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x1f884]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x16284: v16284(0x1f884) = CONST 
    0x162a4: JUMPI v16284(0x1f884), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x20284]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x16c84: v16c84(0x20284) = CONST 
    0x16ca4: JUMPI v16c84(0x20284), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x20c84]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x17684: v17684(0x20c84) = CONST 
    0x176a4: JUMPI v17684(0x20c84), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x21684]
    =================================
    0x6d: v6d(0x3ccfd60b) = CONST 
    0x72: v72 = EQ v6d(0x3ccfd60b), v34
    0x18084: v18084(0x21684) = CONST 
    0x180a4: JUMPI v18084(0x21684), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x22084]
    =================================
    0x78: v78(0x70a08231) = CONST 
    0x7d: v7d = EQ v78(0x70a08231), v34
    0x18a84: v18a84(0x22084) = CONST 
    0x18aa4: JUMPI v18a84(0x22084), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x22a84]
    =================================
    0x83: v83(0x95d89b41) = CONST 
    0x88: v88 = EQ v83(0x95d89b41), v34
    0x19484: v19484(0x22a84) = CONST 
    0x194a4: JUMPI v19484(0x22a84), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x23484]
    =================================
    0x8e: v8e(0xa2ebb20b) = CONST 
    0x93: v93 = EQ v8e(0xa2ebb20b), v34
    0x19e84: v19e84(0x23484) = CONST 
    0x19ea4: JUMPI v19e84(0x23484), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x23e84]
    =================================
    0x99: v99(0xa9059cbb) = CONST 
    0x9e: v9e = EQ v99(0xa9059cbb), v34
    0x1a884: v1a884(0x23e84) = CONST 
    0x1a8a4: JUMPI v1a884(0x23e84), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x24884]
    =================================
    0xa4: va4(0xb3b8c620) = CONST 
    0xa9: va9 = EQ va4(0xb3b8c620), v34
    0x1b284: v1b284(0x24884) = CONST 
    0x1b2a4: JUMPI v1b284(0x24884), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x25284]
    =================================
    0xaf: vaf(0xd211fe86) = CONST 
    0xb4: vb4 = EQ vaf(0xd211fe86), v34
    0x1bc84: v1bc84(0x25284) = CONST 
    0x1bca4: JUMPI v1bc84(0x25284), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x25c84]
    =================================
    0xba: vba(0xdd62ed3e) = CONST 
    0xbf: vbf = EQ vba(0xdd62ed3e), v34
    0x1c684: v1c684(0x25c84) = CONST 
    0x1c6a4: JUMPI v1c684(0x25c84), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0x1da84, 0x26684]
    =================================
    0xc5: vc5(0xde28fc1d) = CONST 
    0xca: vca = EQ vc5(0xde28fc1d), v34
    0x1d084: v1d084(0x26684) = CONST 
    0x1d0a4: JUMPI v1d084(0x26684), vca

    Begin block 0x1da84
    prev=[0x0, 0xc4], succ=[]
    =================================
    0x1daa4: v1daa4(0xcf) = CONST 
    0x1dac4: CALLPRIVATE v1daa4(0xcf)

    Begin block 0x26684
    prev=[0xc4], succ=[]
    =================================
    0x266a4: v266a4(0x3a0) = CONST 
    0x266c4: CALLPRIVATE v266a4(0x3a0)

    Begin block 0x25c84
    prev=[0xb9], succ=[]
    =================================
    0x25ca4: v25ca4(0x37b) = CONST 
    0x25cc4: CALLPRIVATE v25ca4(0x37b)

    Begin block 0x25284
    prev=[0xae], succ=[]
    =================================
    0x252a4: v252a4(0x368) = CONST 
    0x252c4: CALLPRIVATE v252a4(0x368)

    Begin block 0x24884
    prev=[0xa3], succ=[]
    =================================
    0x248a4: v248a4(0x355) = CONST 
    0x248c4: CALLPRIVATE v248a4(0x355)

    Begin block 0x23e84
    prev=[0x98], succ=[]
    =================================
    0x23ea4: v23ea4(0x333) = CONST 
    0x23ec4: CALLPRIVATE v23ea4(0x333)

    Begin block 0x23484
    prev=[0x8d], succ=[]
    =================================
    0x234a4: v234a4(0x304) = CONST 
    0x234c4: CALLPRIVATE v234a4(0x304)

    Begin block 0x22a84
    prev=[0x82], succ=[]
    =================================
    0x22aa4: v22aa4(0x2f1) = CONST 
    0x22ac4: CALLPRIVATE v22aa4(0x2f1)

    Begin block 0x22084
    prev=[0x77], succ=[]
    =================================
    0x220a4: v220a4(0x2d2) = CONST 
    0x220c4: CALLPRIVATE v220a4(0x2d2)

    Begin block 0x21684
    prev=[0x6c], succ=[]
    =================================
    0x216a4: v216a4(0x2bd) = CONST 
    0x216c4: CALLPRIVATE v216a4(0x2bd)

    Begin block 0x20c84
    prev=[0x61], succ=[]
    =================================
    0x20ca4: v20ca4(0x294) = CONST 
    0x20cc4: CALLPRIVATE v20ca4(0x294)

    Begin block 0x20284
    prev=[0x56], succ=[]
    =================================
    0x202a4: v202a4(0x26c) = CONST 
    0x202c4: CALLPRIVATE v202a4(0x26c)

    Begin block 0x1f884
    prev=[0x4b], succ=[]
    =================================
    0x1f8a4: v1f8a4(0x247) = CONST 
    0x1f8c4: CALLPRIVATE v1f8a4(0x247)

    Begin block 0x1ee84
    prev=[0x40], succ=[]
    =================================
    0x1eea4: v1eea4(0x211) = CONST 
    0x1eec4: CALLPRIVATE v1eea4(0x211)

    Begin block 0x1e484
    prev=[0xd], succ=[]
    =================================
    0x1e4a4: v1e4a4(0x187) = CONST 
    0x1e4c4: CALLPRIVATE v1e4a4(0x187)

}

function name()() public {
    Begin block 0x187
    prev=[], succ=[0x18e, 0x192]
    =================================
    0x188: v188 = CALLVALUE 
    0x189: v189 = ISZERO v188
    0x18a: v18a(0x192) = CONST 
    0x18d: JUMPI v18a(0x192), v189

    Begin block 0x18e
    prev=[0x187], succ=[]
    =================================
    0x18e: v18e(0x0) = CONST 
    0x191: REVERT v18e(0x0), v18e(0x0)

    Begin block 0x192
    prev=[0x187], succ=[0x6f48]
    =================================
    0x193: v193(0x6f48) = CONST 
    0x196: v196(0x4a4) = CONST 
    0x199: v199_0, v199_1 = CALLPRIVATE v196(0x4a4), v193(0x6f48)

    Begin block 0x6f48
    prev=[0x192], succ=[0x1be0x187]
    =================================
    0x6f49: v6f49(0x40) = CONST 
    0x6f4b: v6f4b = MLOAD v6f49(0x40)
    0x6f4c: v6f4c(0x20) = CONST 
    0x6f50: MSTORE v6f4b, v6f4c(0x20)
    0x6f54: v6f54 = ADD v6f4b, v6f4c(0x20)
    0x6f58: v6f58 = MLOAD v199_0
    0x6f5a: MSTORE v6f54, v6f58
    0x6f5b: v6f5b(0x20) = CONST 
    0x6f5d: v6f5d = ADD v6f5b(0x20), v6f54
    0x6f61: v6f61 = MLOAD v199_0
    0x6f63: v6f63(0x20) = CONST 
    0x6f65: v6f65 = ADD v6f63(0x20), v199_0
    0x6f6a: v6f6a(0x0) = CONST 
    0x8722: v8722(0x1be) = CONST 
    0x8742: JUMP v8722(0x1be)

    Begin block 0x1be0x187
    prev=[0x1c70x187, 0x6f48], succ=[0x1c70x187, 0x1d60x187]
    =================================
    0x1be0x187_0x0: v1be187_0 = PHI v6f6a(0x0), v1871d1
    0x1c10x187: v1871c1 = LT v1be187_0, v6f61
    0x1c20x187: v1871c2 = ISZERO v1871c1
    0x1c30x187: v1871c3(0x1d6) = CONST 
    0x1c60x187: JUMPI v1871c3(0x1d6), v1871c2

    Begin block 0x1c70x187
    prev=[0x1be0x187], succ=[0x1be0x187]
    =================================
    0x1c70x187_0x0: v1c7187_0 = PHI v6f6a(0x0), v1871d1
    0x1c90x187: v1871c9 = ADD v6f65, v1c7187_0
    0x1ca0x187: v1871ca = MLOAD v1871c9
    0x1cd0x187: v1871cd = ADD v1c7187_0, v6f5d
    0x1ce0x187: MSTORE v1871cd, v1871ca
    0x1cf0x187: v1871cf(0x20) = CONST 
    0x1d10x187: v1871d1 = ADD v1871cf(0x20), v1c7187_0
    0x1d20x187: v1871d2(0x1be) = CONST 
    0x1d50x187: JUMP v1871d2(0x1be)

    Begin block 0x1d60x187
    prev=[0x1be0x187], succ=[0x1ea0x187, 0x2030x187]
    =================================
    0x1df0x187: v1871df = ADD v6f61, v6f5d
    0x1e10x187: v1871e1(0x1f) = CONST 
    0x1e30x187: v1871e3 = AND v1871e1(0x1f), v6f61
    0x1e50x187: v1871e5 = ISZERO v1871e3
    0x1e60x187: v1871e6(0x203) = CONST 
    0x1e90x187: JUMPI v1871e6(0x203), v1871e5

    Begin block 0x1ea0x187
    prev=[0x1d60x187], succ=[0x2030x187]
    =================================
    0x1ec0x187: v1871ec = SUB v1871df, v1871e3
    0x1ee0x187: v1871ee = MLOAD v1871ec
    0x1ef0x187: v1871ef(0x1) = CONST 
    0x1f20x187: v1871f2(0x20) = CONST 
    0x1f40x187: v1871f4 = SUB v1871f2(0x20), v1871e3
    0x1f50x187: v1871f5(0x100) = CONST 
    0x1f80x187: v1871f8 = EXP v1871f5(0x100), v1871f4
    0x1f90x187: v1871f9 = SUB v1871f8, v1871ef(0x1)
    0x1fa0x187: v1871fa = NOT v1871f9
    0x1fb0x187: v1871fb = AND v1871fa, v1871ee
    0x1fd0x187: MSTORE v1871ec, v1871fb
    0x1fe0x187: v1871fe(0x20) = CONST 
    0x2000x187: v187200 = ADD v1871fe(0x20), v1871ec
    0x23740x187: v1872374(0x203) = CONST 
    0x23940x187: JUMP v1872374(0x203)

    Begin block 0x2030x187
    prev=[0x1d60x187, 0x1ea0x187], succ=[]
    =================================
    0x2030x187_0x1: v203187_1 = PHI v187200, v1871df
    0x2090x187: v187209(0x40) = CONST 
    0x20b0x187: v18720b = MLOAD v187209(0x40)
    0x20e0x187: v18720e = SUB v203187_1, v18720b
    0x2100x187: RETURN v18720b, v18720e

}

function approve(address,uint256)() public {
    Begin block 0x211
    prev=[], succ=[0x218, 0x21c]
    =================================
    0x212: v212 = CALLVALUE 
    0x213: v213 = ISZERO v212
    0x214: v214(0x21c) = CONST 
    0x217: JUMPI v214(0x21c), v213

    Begin block 0x218
    prev=[0x211], succ=[]
    =================================
    0x218: v218(0x0) = CONST 
    0x21b: REVERT v218(0x0), v218(0x0)

    Begin block 0x21c
    prev=[0x211], succ=[0x542]
    =================================
    0x21d: v21d(0x8762) = CONST 
    0x220: v220(0x1) = CONST 
    0x222: v222(0xa0) = CONST 
    0x224: v224(0x2) = CONST 
    0x226: v226(0x10000000000000000000000000000000000000000) = EXP v224(0x2), v222(0xa0)
    0x227: v227(0xffffffffffffffffffffffffffffffffffffffff) = SUB v226(0x10000000000000000000000000000000000000000), v220(0x1)
    0x228: v228(0x4) = CONST 
    0x22a: v22a = CALLDATALOAD v228(0x4)
    0x22b: v22b = AND v22a, v227(0xffffffffffffffffffffffffffffffffffffffff)
    0x22c: v22c(0x24) = CONST 
    0x22e: v22e = CALLDATALOAD v22c(0x24)
    0x22f: v22f(0x542) = CONST 
    0x232: JUMP v22f(0x542)

    Begin block 0x542
    prev=[0x21c], succ=[0x8762]
    =================================
    0x543: v543(0x1) = CONST 
    0x545: v545(0xa0) = CONST 
    0x547: v547(0x2) = CONST 
    0x549: v549(0x10000000000000000000000000000000000000000) = EXP v547(0x2), v545(0xa0)
    0x54a: v54a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v549(0x10000000000000000000000000000000000000000), v543(0x1)
    0x54b: v54b = CALLER 
    0x54d: v54d = AND v54a(0xffffffffffffffffffffffffffffffffffffffff), v54b
    0x54e: v54e(0x0) = CONST 
    0x552: MSTORE v54e(0x0), v54d
    0x553: v553(0x5) = CONST 
    0x555: v555(0x20) = CONST 
    0x559: MSTORE v555(0x20), v553(0x5)
    0x55a: v55a(0x40) = CONST 
    0x55e: v55e = SHA3 v54e(0x0), v55a(0x40)
    0x561: v561 = AND v22b, v54a(0xffffffffffffffffffffffffffffffffffffffff)
    0x564: MSTORE v54e(0x0), v561
    0x568: MSTORE v555(0x20), v55e
    0x56b: v56b = SHA3 v54e(0x0), v55a(0x40)
    0x56e: SSTORE v56b, v22e
    0x573: v573(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x597: v597 = MLOAD v55a(0x40)
    0x59a: MSTORE v597, v22e
    0x59b: v59b(0x20) = CONST 
    0x59d: v59d = ADD v59b(0x20), v597
    0x59e: v59e(0x40) = CONST 
    0x5a0: v5a0 = MLOAD v59e(0x40)
    0x5a3: v5a3 = SUB v59d, v5a0
    0x5a5: LOG3 v5a0, v5a3, v573(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v54d, v561
    0x5a7: v5a7(0x1) = CONST 
    0x5ad: JUMP v21d(0x8762)

    Begin block 0x8762
    prev=[0x542], succ=[]
    =================================
    0x8763: v8763(0x40) = CONST 
    0x8765: v8765 = MLOAD v8763(0x40)
    0x8767: v8767 = ISZERO v5a7(0x1)
    0x8768: v8768 = ISZERO v8767
    0x876a: MSTORE v8765, v8768
    0x876b: v876b(0x20) = CONST 
    0x876d: v876d = ADD v876b(0x20), v8765
    0x876e: v876e(0x40) = CONST 
    0x8770: v8770 = MLOAD v876e(0x40)
    0x8773: v8773 = SUB v876d, v8770
    0x8775: RETURN v8770, v8773

}

function totalSupply()() public {
    Begin block 0x247
    prev=[], succ=[0x24e, 0x252]
    =================================
    0x248: v248 = CALLVALUE 
    0x249: v249 = ISZERO v248
    0x24a: v24a(0x252) = CONST 
    0x24d: JUMPI v24a(0x252), v249

    Begin block 0x24e
    prev=[0x247], succ=[]
    =================================
    0x24e: v24e(0x0) = CONST 
    0x251: REVERT v24e(0x0), v24e(0x0)

    Begin block 0x252
    prev=[0x247], succ=[0x5ae]
    =================================
    0x253: v253(0x8795) = CONST 
    0x256: v256(0x5ae) = CONST 
    0x259: JUMP v256(0x5ae)

    Begin block 0x5ae
    prev=[0x252], succ=[0x8795]
    =================================
    0x5af: v5af(0x3) = CONST 
    0x5b1: v5b1 = SLOAD v5af(0x3)
    0x5b3: JUMP v253(0x8795)

    Begin block 0x8795
    prev=[0x5ae], succ=[]
    =================================
    0x8796: v8796(0x40) = CONST 
    0x8798: v8798 = MLOAD v8796(0x40)
    0x879b: MSTORE v8798, v5b1
    0x879c: v879c(0x20) = CONST 
    0x879e: v879e = ADD v879c(0x20), v8798
    0x879f: v879f(0x40) = CONST 
    0x87a1: v87a1 = MLOAD v879f(0x40)
    0x87a4: v87a4 = SUB v879e, v87a1
    0x87a6: RETURN v87a1, v87a4

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x26c
    prev=[], succ=[0x273, 0x277]
    =================================
    0x26d: v26d = CALLVALUE 
    0x26e: v26e = ISZERO v26d
    0x26f: v26f(0x277) = CONST 
    0x272: JUMPI v26f(0x277), v26e

    Begin block 0x273
    prev=[0x26c], succ=[]
    =================================
    0x273: v273(0x0) = CONST 
    0x276: REVERT v273(0x0), v273(0x0)

    Begin block 0x277
    prev=[0x26c], succ=[0x5b4]
    =================================
    0x278: v278(0x87c6) = CONST 
    0x27b: v27b(0x1) = CONST 
    0x27d: v27d(0xa0) = CONST 
    0x27f: v27f(0x2) = CONST 
    0x281: v281(0x10000000000000000000000000000000000000000) = EXP v27f(0x2), v27d(0xa0)
    0x282: v282(0xffffffffffffffffffffffffffffffffffffffff) = SUB v281(0x10000000000000000000000000000000000000000), v27b(0x1)
    0x283: v283(0x4) = CONST 
    0x285: v285 = CALLDATALOAD v283(0x4)
    0x287: v287 = AND v282(0xffffffffffffffffffffffffffffffffffffffff), v285
    0x289: v289(0x24) = CONST 
    0x28b: v28b = CALLDATALOAD v289(0x24)
    0x28c: v28c = AND v28b, v282(0xffffffffffffffffffffffffffffffffffffffff)
    0x28d: v28d(0x44) = CONST 
    0x28f: v28f = CALLDATALOAD v28d(0x44)
    0x290: v290(0x5b4) = CONST 
    0x293: JUMP v290(0x5b4)

    Begin block 0x5b4
    prev=[0x277], succ=[0x5e5, 0x5e9]
    =================================
    0x5b5: v5b5(0x1) = CONST 
    0x5b7: v5b7(0xa0) = CONST 
    0x5b9: v5b9(0x2) = CONST 
    0x5bb: v5bb(0x10000000000000000000000000000000000000000) = EXP v5b9(0x2), v5b7(0xa0)
    0x5bc: v5bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5bb(0x10000000000000000000000000000000000000000), v5b5(0x1)
    0x5bf: v5bf = AND v287, v5bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x5c0: v5c0(0x0) = CONST 
    0x5c4: MSTORE v5c0(0x0), v5bf
    0x5c5: v5c5(0x5) = CONST 
    0x5c7: v5c7(0x20) = CONST 
    0x5cb: MSTORE v5c7(0x20), v5c5(0x5)
    0x5cc: v5cc(0x40) = CONST 
    0x5d0: v5d0 = SHA3 v5c0(0x0), v5cc(0x40)
    0x5d1: v5d1 = CALLER 
    0x5d4: v5d4 = AND v5bc(0xffffffffffffffffffffffffffffffffffffffff), v5d1
    0x5d6: MSTORE v5c0(0x0), v5d4
    0x5d9: MSTORE v5c7(0x20), v5d0
    0x5dc: v5dc = SHA3 v5c0(0x0), v5cc(0x40)
    0x5dd: v5dd = SLOAD v5dc
    0x5df: v5df = GT v28f, v5dd
    0x5e0: v5e0 = ISZERO v5df
    0x5e1: v5e1(0x5e9) = CONST 
    0x5e4: JUMPI v5e1(0x5e9), v5e0

    Begin block 0x5e5
    prev=[0x5b4], succ=[]
    =================================
    0x5e5: v5e5(0x0) = CONST 
    0x5e8: REVERT v5e5(0x0), v5e5(0x0)

    Begin block 0x5e9
    prev=[0x5b4], succ=[0x621]
    =================================
    0x5ea: v5ea(0x1) = CONST 
    0x5ec: v5ec(0xa0) = CONST 
    0x5ee: v5ee(0x2) = CONST 
    0x5f0: v5f0(0x10000000000000000000000000000000000000000) = EXP v5ee(0x2), v5ec(0xa0)
    0x5f1: v5f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f0(0x10000000000000000000000000000000000000000), v5ea(0x1)
    0x5f4: v5f4 = AND v287, v5f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f5: v5f5(0x0) = CONST 
    0x5f9: MSTORE v5f5(0x0), v5f4
    0x5fa: v5fa(0x5) = CONST 
    0x5fc: v5fc(0x20) = CONST 
    0x600: MSTORE v5fc(0x20), v5fa(0x5)
    0x601: v601(0x40) = CONST 
    0x605: v605 = SHA3 v5f5(0x0), v601(0x40)
    0x606: v606 = CALLER 
    0x609: v609 = AND v5f1(0xffffffffffffffffffffffffffffffffffffffff), v606
    0x60b: MSTORE v5f5(0x0), v609
    0x60e: MSTORE v5fc(0x20), v605
    0x60f: v60f = SHA3 v5f5(0x0), v601(0x40)
    0x611: v611 = SLOAD v60f
    0x614: v614 = SUB v611, v28f
    0x616: SSTORE v60f, v614
    0x617: v617(0x621) = CONST 
    0x61d: v61d(0x3b3) = CONST 
    0x620: CALLPRIVATE v61d(0x3b3), v28f, v28c, v287, v617(0x621)

    Begin block 0x621
    prev=[0x5e9], succ=[0x87c6]
    =================================
    0x623: v623(0x1) = CONST 
    0x62a: JUMP v278(0x87c6)

    Begin block 0x87c6
    prev=[0x621], succ=[]
    =================================
    0x87c7: v87c7(0x40) = CONST 
    0x87c9: v87c9 = MLOAD v87c7(0x40)
    0x87cb: v87cb = ISZERO v623(0x1)
    0x87cc: v87cc = ISZERO v87cb
    0x87ce: MSTORE v87c9, v87cc
    0x87cf: v87cf(0x20) = CONST 
    0x87d1: v87d1 = ADD v87cf(0x20), v87c9
    0x87d2: v87d2(0x40) = CONST 
    0x87d4: v87d4 = MLOAD v87d2(0x40)
    0x87d7: v87d7 = SUB v87d1, v87d4
    0x87d9: RETURN v87d4, v87d7

}

function decimals()() public {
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
    prev=[0x294], succ=[0x62b]
    =================================
    0x2a0: v2a0(0x2a7) = CONST 
    0x2a3: v2a3(0x62b) = CONST 
    0x2a6: JUMP v2a3(0x62b)

    Begin block 0x62b
    prev=[0x29f], succ=[0x2a7]
    =================================
    0x62c: v62c(0x2) = CONST 
    0x62e: v62e = SLOAD v62c(0x2)
    0x62f: v62f(0xff) = CONST 
    0x631: v631 = AND v62f(0xff), v62e
    0x633: JUMP v2a0(0x2a7)

    Begin block 0x2a7
    prev=[0x62b], succ=[]
    =================================
    0x2a8: v2a8(0x40) = CONST 
    0x2aa: v2aa = MLOAD v2a8(0x40)
    0x2ab: v2ab(0xff) = CONST 
    0x2af: v2af = AND v631, v2ab(0xff)
    0x2b1: MSTORE v2aa, v2af
    0x2b2: v2b2(0x20) = CONST 
    0x2b4: v2b4 = ADD v2b2(0x20), v2aa
    0x2b5: v2b5(0x40) = CONST 
    0x2b7: v2b7 = MLOAD v2b5(0x40)
    0x2ba: v2ba = SUB v2b4, v2b7
    0x2bc: RETURN v2b7, v2ba

}

function withdraw()() public {
    Begin block 0x2bd
    prev=[], succ=[0x2c4, 0x2c8]
    =================================
    0x2be: v2be = CALLVALUE 
    0x2bf: v2bf = ISZERO v2be
    0x2c0: v2c0(0x2c8) = CONST 
    0x2c3: JUMPI v2c0(0x2c8), v2bf

    Begin block 0x2c4
    prev=[0x2bd], succ=[]
    =================================
    0x2c4: v2c4(0x0) = CONST 
    0x2c7: REVERT v2c4(0x0), v2c4(0x0)

    Begin block 0x2c8
    prev=[0x2bd], succ=[0x634]
    =================================
    0x2c9: v2c9(0x87f9) = CONST 
    0x2cc: v2cc(0x634) = CONST 
    0x2cf: JUMP v2cc(0x634)

    Begin block 0x634
    prev=[0x2c8], succ=[0x668, 0x66c]
    =================================
    0x635: v635(0x9) = CONST 
    0x637: v637 = SLOAD v635(0x9)
    0x638: v638(0x1) = CONST 
    0x63a: v63a(0xa0) = CONST 
    0x63c: v63c(0x2) = CONST 
    0x63e: v63e(0x10000000000000000000000000000000000000000) = EXP v63c(0x2), v63a(0xa0)
    0x63f: v63f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63e(0x10000000000000000000000000000000000000000), v638(0x1)
    0x640: v640 = ADDRESS 
    0x642: v642 = AND v63f(0xffffffffffffffffffffffffffffffffffffffff), v640
    0x643: v643 = BALANCE v642
    0x645: v645 = AND v637, v63f(0xffffffffffffffffffffffffffffffffffffffff)
    0x647: v647 = ISZERO v643
    0x648: v648(0x8fc) = CONST 
    0x64b: v64b = MUL v648(0x8fc), v647
    0x64d: v64d(0x40) = CONST 
    0x64f: v64f = MLOAD v64d(0x40)
    0x650: v650(0x0) = CONST 
    0x652: v652(0x40) = CONST 
    0x654: v654 = MLOAD v652(0x40)
    0x657: v657 = SUB v64f, v654
    0x65c: v65c = CALL v64b, v645, v643, v654, v657, v654, v650(0x0)
    0x662: v662 = ISZERO v65c
    0x663: v663 = ISZERO v662
    0x664: v664(0x66c) = CONST 
    0x667: JUMPI v664(0x66c), v663

    Begin block 0x668
    prev=[0x634], succ=[]
    =================================
    0x668: v668(0x0) = CONST 
    0x66b: REVERT v668(0x0), v668(0x0)

    Begin block 0x66c
    prev=[0x634], succ=[0x87f9]
    =================================
    0x66d: v66d(0x9) = CONST 
    0x66f: v66f = SLOAD v66d(0x9)
    0x670: v670(0x1) = CONST 
    0x672: v672(0xa0) = CONST 
    0x674: v674(0x2) = CONST 
    0x676: v676(0x10000000000000000000000000000000000000000) = EXP v674(0x2), v672(0xa0)
    0x677: v677(0xffffffffffffffffffffffffffffffffffffffff) = SUB v676(0x10000000000000000000000000000000000000000), v670(0x1)
    0x67a: v67a = AND v677(0xffffffffffffffffffffffffffffffffffffffff), v66f
    0x67c: v67c = CALLER 
    0x67d: v67d = AND v67c, v677(0xffffffffffffffffffffffffffffffffffffffff)
    0x67e: v67e(0x9b1bfa7fa9ee420a16e124f794c35ac9f90472acc99140eb2f6447c714cad8eb) = CONST 
    0x6a0: v6a0(0x40) = CONST 
    0x6a2: v6a2 = MLOAD v6a0(0x40)
    0x6a5: MSTORE v6a2, v643
    0x6a6: v6a6(0x20) = CONST 
    0x6a8: v6a8 = ADD v6a6(0x20), v6a2
    0x6a9: v6a9(0x40) = CONST 
    0x6ab: v6ab = MLOAD v6a9(0x40)
    0x6ae: v6ae = SUB v6a8, v6ab
    0x6b0: LOG3 v6ab, v6ae, v67e(0x9b1bfa7fa9ee420a16e124f794c35ac9f90472acc99140eb2f6447c714cad8eb), v67d, v67a
    0x6b2: JUMP v2c9(0x87f9)

    Begin block 0x87f9
    prev=[0x66c], succ=[]
    =================================
    0x87fa: STOP 

}

function balanceOf(address)() public {
    Begin block 0x2d2
    prev=[], succ=[0x2d9, 0x2dd]
    =================================
    0x2d3: v2d3 = CALLVALUE 
    0x2d4: v2d4 = ISZERO v2d3
    0x2d5: v2d5(0x2dd) = CONST 
    0x2d8: JUMPI v2d5(0x2dd), v2d4

    Begin block 0x2d9
    prev=[0x2d2], succ=[]
    =================================
    0x2d9: v2d9(0x0) = CONST 
    0x2dc: REVERT v2d9(0x0), v2d9(0x0)

    Begin block 0x2dd
    prev=[0x2d2], succ=[0x6b3]
    =================================
    0x2de: v2de(0x881a) = CONST 
    0x2e1: v2e1(0x1) = CONST 
    0x2e3: v2e3(0xa0) = CONST 
    0x2e5: v2e5(0x2) = CONST 
    0x2e7: v2e7(0x10000000000000000000000000000000000000000) = EXP v2e5(0x2), v2e3(0xa0)
    0x2e8: v2e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e7(0x10000000000000000000000000000000000000000), v2e1(0x1)
    0x2e9: v2e9(0x4) = CONST 
    0x2eb: v2eb = CALLDATALOAD v2e9(0x4)
    0x2ec: v2ec = AND v2eb, v2e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ed: v2ed(0x6b3) = CONST 
    0x2f0: JUMP v2ed(0x6b3)

    Begin block 0x6b3
    prev=[0x2dd], succ=[0x881a]
    =================================
    0x6b4: v6b4(0x4) = CONST 
    0x6b6: v6b6(0x20) = CONST 
    0x6b8: MSTORE v6b6(0x20), v6b4(0x4)
    0x6b9: v6b9(0x0) = CONST 
    0x6bd: MSTORE v6b9(0x0), v2ec
    0x6be: v6be(0x40) = CONST 
    0x6c1: v6c1 = SHA3 v6b9(0x0), v6be(0x40)
    0x6c2: v6c2 = SLOAD v6c1
    0x6c4: JUMP v2de(0x881a)

    Begin block 0x881a
    prev=[0x6b3], succ=[]
    =================================
    0x881b: v881b(0x40) = CONST 
    0x881d: v881d = MLOAD v881b(0x40)
    0x8820: MSTORE v881d, v6c2
    0x8821: v8821(0x20) = CONST 
    0x8823: v8823 = ADD v8821(0x20), v881d
    0x8824: v8824(0x40) = CONST 
    0x8826: v8826 = MLOAD v8824(0x40)
    0x8829: v8829 = SUB v8823, v8826
    0x882b: RETURN v8826, v8829

}

function symbol()() public {
    Begin block 0x2f1
    prev=[], succ=[0x2f8, 0x2fc]
    =================================
    0x2f2: v2f2 = CALLVALUE 
    0x2f3: v2f3 = ISZERO v2f2
    0x2f4: v2f4(0x2fc) = CONST 
    0x2f7: JUMPI v2f4(0x2fc), v2f3

    Begin block 0x2f8
    prev=[0x2f1], succ=[]
    =================================
    0x2f8: v2f8(0x0) = CONST 
    0x2fb: REVERT v2f8(0x0), v2f8(0x0)

    Begin block 0x2fc
    prev=[0x2f1], succ=[0x884b]
    =================================
    0x2fd: v2fd(0x884b) = CONST 
    0x300: v300(0x6c5) = CONST 
    0x303: v303_0, v303_1 = CALLPRIVATE v300(0x6c5), v2fd(0x884b)

    Begin block 0x884b
    prev=[0x2fc], succ=[0x1be0x2f1]
    =================================
    0x884c: v884c(0x40) = CONST 
    0x884e: v884e = MLOAD v884c(0x40)
    0x884f: v884f(0x20) = CONST 
    0x8853: MSTORE v884e, v884f(0x20)
    0x8857: v8857 = ADD v884e, v884f(0x20)
    0x885b: v885b = MLOAD v303_0
    0x885d: MSTORE v8857, v885b
    0x885e: v885e(0x20) = CONST 
    0x8860: v8860 = ADD v885e(0x20), v8857
    0x8864: v8864 = MLOAD v303_0
    0x8866: v8866(0x20) = CONST 
    0x8868: v8868 = ADD v8866(0x20), v303_0
    0x886d: v886d(0x0) = CONST 
    0xa025: va025(0x1be) = CONST 
    0xa045: JUMP va025(0x1be)

    Begin block 0x1be0x2f1
    prev=[0x884b, 0x1c70x2f1], succ=[0x1d60x2f1, 0x1c70x2f1]
    =================================
    0x1be0x2f1_0x0: v1be2f1_0 = PHI v886d(0x0), v2f11d1
    0x1c10x2f1: v2f11c1 = LT v1be2f1_0, v8864
    0x1c20x2f1: v2f11c2 = ISZERO v2f11c1
    0x1c30x2f1: v2f11c3(0x1d6) = CONST 
    0x1c60x2f1: JUMPI v2f11c3(0x1d6), v2f11c2

    Begin block 0x1d60x2f1
    prev=[0x1be0x2f1], succ=[0x1ea0x2f1, 0x2030x2f1]
    =================================
    0x1df0x2f1: v2f11df = ADD v8864, v8860
    0x1e10x2f1: v2f11e1(0x1f) = CONST 
    0x1e30x2f1: v2f11e3 = AND v2f11e1(0x1f), v8864
    0x1e50x2f1: v2f11e5 = ISZERO v2f11e3
    0x1e60x2f1: v2f11e6(0x203) = CONST 
    0x1e90x2f1: JUMPI v2f11e6(0x203), v2f11e5

    Begin block 0x1ea0x2f1
    prev=[0x1d60x2f1], succ=[0x2030x2f1]
    =================================
    0x1ec0x2f1: v2f11ec = SUB v2f11df, v2f11e3
    0x1ee0x2f1: v2f11ee = MLOAD v2f11ec
    0x1ef0x2f1: v2f11ef(0x1) = CONST 
    0x1f20x2f1: v2f11f2(0x20) = CONST 
    0x1f40x2f1: v2f11f4 = SUB v2f11f2(0x20), v2f11e3
    0x1f50x2f1: v2f11f5(0x100) = CONST 
    0x1f80x2f1: v2f11f8 = EXP v2f11f5(0x100), v2f11f4
    0x1f90x2f1: v2f11f9 = SUB v2f11f8, v2f11ef(0x1)
    0x1fa0x2f1: v2f11fa = NOT v2f11f9
    0x1fb0x2f1: v2f11fb = AND v2f11fa, v2f11ee
    0x1fd0x2f1: MSTORE v2f11ec, v2f11fb
    0x1fe0x2f1: v2f11fe(0x20) = CONST 
    0x2000x2f1: v2f1200 = ADD v2f11fe(0x20), v2f11ec
    0x23740x2f1: v2f12374(0x203) = CONST 
    0x23940x2f1: JUMP v2f12374(0x203)

    Begin block 0x2030x2f1
    prev=[0x1d60x2f1, 0x1ea0x2f1], succ=[]
    =================================
    0x2030x2f1_0x1: v2032f1_1 = PHI v2f1200, v2f11df
    0x2090x2f1: v2f1209(0x40) = CONST 
    0x20b0x2f1: v2f120b = MLOAD v2f1209(0x40)
    0x20e0x2f1: v2f120e = SUB v2032f1_1, v2f120b
    0x2100x2f1: RETURN v2f120b, v2f120e

    Begin block 0x1c70x2f1
    prev=[0x1be0x2f1], succ=[0x1be0x2f1]
    =================================
    0x1c70x2f1_0x0: v1c72f1_0 = PHI v886d(0x0), v2f11d1
    0x1c90x2f1: v2f11c9 = ADD v8868, v1c72f1_0
    0x1ca0x2f1: v2f11ca = MLOAD v2f11c9
    0x1cd0x2f1: v2f11cd = ADD v1c72f1_0, v8860
    0x1ce0x2f1: MSTORE v2f11cd, v2f11ca
    0x1cf0x2f1: v2f11cf(0x20) = CONST 
    0x1d10x2f1: v2f11d1 = ADD v2f11cf(0x20), v1c72f1_0
    0x1d20x2f1: v2f11d2(0x1be) = CONST 
    0x1d50x2f1: JUMP v2f11d2(0x1be)

}

function icoHolder()() public {
    Begin block 0x304
    prev=[], succ=[0x30b, 0x30f]
    =================================
    0x305: v305 = CALLVALUE 
    0x306: v306 = ISZERO v305
    0x307: v307(0x30f) = CONST 
    0x30a: JUMPI v307(0x30f), v306

    Begin block 0x30b
    prev=[0x304], succ=[]
    =================================
    0x30b: v30b(0x0) = CONST 
    0x30e: REVERT v30b(0x0), v30b(0x0)

    Begin block 0x30f
    prev=[0x304], succ=[0x730]
    =================================
    0x310: v310(0xa065) = CONST 
    0x313: v313(0x730) = CONST 
    0x316: JUMP v313(0x730)

    Begin block 0x730
    prev=[0x30f], succ=[0xa065]
    =================================
    0x731: v731(0x9) = CONST 
    0x733: v733 = SLOAD v731(0x9)
    0x734: v734(0x1) = CONST 
    0x736: v736(0xa0) = CONST 
    0x738: v738(0x2) = CONST 
    0x73a: v73a(0x10000000000000000000000000000000000000000) = EXP v738(0x2), v736(0xa0)
    0x73b: v73b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v73a(0x10000000000000000000000000000000000000000), v734(0x1)
    0x73c: v73c = AND v73b(0xffffffffffffffffffffffffffffffffffffffff), v733
    0x73e: JUMP v310(0xa065)

    Begin block 0xa065
    prev=[0x730], succ=[]
    =================================
    0xa066: va066(0x40) = CONST 
    0xa068: va068 = MLOAD va066(0x40)
    0xa069: va069(0x1) = CONST 
    0xa06b: va06b(0xa0) = CONST 
    0xa06d: va06d(0x2) = CONST 
    0xa06f: va06f(0x10000000000000000000000000000000000000000) = EXP va06d(0x2), va06b(0xa0)
    0xa070: va070(0xffffffffffffffffffffffffffffffffffffffff) = SUB va06f(0x10000000000000000000000000000000000000000), va069(0x1)
    0xa073: va073 = AND v73c, va070(0xffffffffffffffffffffffffffffffffffffffff)
    0xa075: MSTORE va068, va073
    0xa076: va076(0x20) = CONST 
    0xa078: va078 = ADD va076(0x20), va068
    0xa079: va079(0x40) = CONST 
    0xa07b: va07b = MLOAD va079(0x40)
    0xa07e: va07e = SUB va078, va07b
    0xa080: RETURN va07b, va07e

}

function transfer(address,uint256)() public {
    Begin block 0x333
    prev=[], succ=[0x33a, 0x33e]
    =================================
    0x334: v334 = CALLVALUE 
    0x335: v335 = ISZERO v334
    0x336: v336(0x33e) = CONST 
    0x339: JUMPI v336(0x33e), v335

    Begin block 0x33a
    prev=[0x333], succ=[]
    =================================
    0x33a: v33a(0x0) = CONST 
    0x33d: REVERT v33a(0x0), v33a(0x0)

    Begin block 0x33e
    prev=[0x333], succ=[0xa0a0]
    =================================
    0x33f: v33f(0xa0a0) = CONST 
    0x342: v342(0x1) = CONST 
    0x344: v344(0xa0) = CONST 
    0x346: v346(0x2) = CONST 
    0x348: v348(0x10000000000000000000000000000000000000000) = EXP v346(0x2), v344(0xa0)
    0x349: v349(0xffffffffffffffffffffffffffffffffffffffff) = SUB v348(0x10000000000000000000000000000000000000000), v342(0x1)
    0x34a: v34a(0x4) = CONST 
    0x34c: v34c = CALLDATALOAD v34a(0x4)
    0x34d: v34d = AND v34c, v349(0xffffffffffffffffffffffffffffffffffffffff)
    0x34e: v34e(0x24) = CONST 
    0x350: v350 = CALLDATALOAD v34e(0x24)
    0x351: v351(0x73f) = CONST 
    0x354: CALLPRIVATE v351(0x73f), v350, v34d, v33f(0xa0a0)

    Begin block 0xa0a0
    prev=[0x33e], succ=[]
    =================================
    0xa0a1: STOP 

}

function icoRatio()() public {
    Begin block 0x355
    prev=[], succ=[0x35c, 0x360]
    =================================
    0x356: v356 = CALLVALUE 
    0x357: v357 = ISZERO v356
    0x358: v358(0x360) = CONST 
    0x35b: JUMPI v358(0x360), v357

    Begin block 0x35c
    prev=[0x355], succ=[]
    =================================
    0x35c: v35c(0x0) = CONST 
    0x35f: REVERT v35c(0x0), v35c(0x0)

    Begin block 0x360
    prev=[0x355], succ=[0x74e]
    =================================
    0x361: v361(0xa0c1) = CONST 
    0x364: v364(0x74e) = CONST 
    0x367: JUMP v364(0x74e)

    Begin block 0x74e
    prev=[0x360], succ=[0xa0c1]
    =================================
    0x74f: v74f(0x6) = CONST 
    0x751: v751 = SLOAD v74f(0x6)
    0x753: JUMP v361(0xa0c1)

    Begin block 0xa0c1
    prev=[0x74e], succ=[]
    =================================
    0xa0c2: va0c2(0x40) = CONST 
    0xa0c4: va0c4 = MLOAD va0c2(0x40)
    0xa0c7: MSTORE va0c4, v751
    0xa0c8: va0c8(0x20) = CONST 
    0xa0ca: va0ca = ADD va0c8(0x20), va0c4
    0xa0cb: va0cb(0x40) = CONST 
    0xa0cd: va0cd = MLOAD va0cb(0x40)
    0xa0d0: va0d0 = SUB va0ca, va0cd
    0xa0d2: RETURN va0cd, va0d0

}

function icoEndtime()() public {
    Begin block 0x368
    prev=[], succ=[0x36f, 0x373]
    =================================
    0x369: v369 = CALLVALUE 
    0x36a: v36a = ISZERO v369
    0x36b: v36b(0x373) = CONST 
    0x36e: JUMPI v36b(0x373), v36a

    Begin block 0x36f
    prev=[0x368], succ=[]
    =================================
    0x36f: v36f(0x0) = CONST 
    0x372: REVERT v36f(0x0), v36f(0x0)

    Begin block 0x373
    prev=[0x368], succ=[0x754]
    =================================
    0x374: v374(0xa0f2) = CONST 
    0x377: v377(0x754) = CONST 
    0x37a: JUMP v377(0x754)

    Begin block 0x754
    prev=[0x373], succ=[0xa0f2]
    =================================
    0x755: v755(0x7) = CONST 
    0x757: v757 = SLOAD v755(0x7)
    0x759: JUMP v374(0xa0f2)

    Begin block 0xa0f2
    prev=[0x754], succ=[]
    =================================
    0xa0f3: va0f3(0x40) = CONST 
    0xa0f5: va0f5 = MLOAD va0f3(0x40)
    0xa0f8: MSTORE va0f5, v757
    0xa0f9: va0f9(0x20) = CONST 
    0xa0fb: va0fb = ADD va0f9(0x20), va0f5
    0xa0fc: va0fc(0x40) = CONST 
    0xa0fe: va0fe = MLOAD va0fc(0x40)
    0xa101: va101 = SUB va0fb, va0fe
    0xa103: RETURN va0fe, va101

}

function allowance(address,address)() public {
    Begin block 0x37b
    prev=[], succ=[0x382, 0x386]
    =================================
    0x37c: v37c = CALLVALUE 
    0x37d: v37d = ISZERO v37c
    0x37e: v37e(0x386) = CONST 
    0x381: JUMPI v37e(0x386), v37d

    Begin block 0x382
    prev=[0x37b], succ=[]
    =================================
    0x382: v382(0x0) = CONST 
    0x385: REVERT v382(0x0), v382(0x0)

    Begin block 0x386
    prev=[0x37b], succ=[0x75a]
    =================================
    0x387: v387(0xa123) = CONST 
    0x38a: v38a(0x1) = CONST 
    0x38c: v38c(0xa0) = CONST 
    0x38e: v38e(0x2) = CONST 
    0x390: v390(0x10000000000000000000000000000000000000000) = EXP v38e(0x2), v38c(0xa0)
    0x391: v391(0xffffffffffffffffffffffffffffffffffffffff) = SUB v390(0x10000000000000000000000000000000000000000), v38a(0x1)
    0x392: v392(0x4) = CONST 
    0x394: v394 = CALLDATALOAD v392(0x4)
    0x396: v396 = AND v391(0xffffffffffffffffffffffffffffffffffffffff), v394
    0x398: v398(0x24) = CONST 
    0x39a: v39a = CALLDATALOAD v398(0x24)
    0x39b: v39b = AND v39a, v391(0xffffffffffffffffffffffffffffffffffffffff)
    0x39c: v39c(0x75a) = CONST 
    0x39f: JUMP v39c(0x75a)

    Begin block 0x75a
    prev=[0x386], succ=[0xa123]
    =================================
    0x75b: v75b(0x5) = CONST 
    0x75d: v75d(0x20) = CONST 
    0x761: MSTORE v75d(0x20), v75b(0x5)
    0x762: v762(0x0) = CONST 
    0x766: MSTORE v762(0x0), v396
    0x767: v767(0x40) = CONST 
    0x76b: v76b = SHA3 v762(0x0), v767(0x40)
    0x76e: MSTORE v75d(0x20), v76b
    0x771: MSTORE v762(0x0), v39b
    0x773: v773 = SHA3 v762(0x0), v767(0x40)
    0x774: v774 = SLOAD v773
    0x776: JUMP v387(0xa123)

    Begin block 0xa123
    prev=[0x75a], succ=[]
    =================================
    0xa124: va124(0x40) = CONST 
    0xa126: va126 = MLOAD va124(0x40)
    0xa129: MSTORE va126, v774
    0xa12a: va12a(0x20) = CONST 
    0xa12c: va12c = ADD va12a(0x20), va126
    0xa12d: va12d(0x40) = CONST 
    0xa12f: va12f = MLOAD va12d(0x40)
    0xa132: va132 = SUB va12c, va12f
    0xa134: RETURN va12f, va132

}

function icoSender()() public {
    Begin block 0x3a0
    prev=[], succ=[0x3a7, 0x3ab]
    =================================
    0x3a1: v3a1 = CALLVALUE 
    0x3a2: v3a2 = ISZERO v3a1
    0x3a3: v3a3(0x3ab) = CONST 
    0x3a6: JUMPI v3a3(0x3ab), v3a2

    Begin block 0x3a7
    prev=[0x3a0], succ=[]
    =================================
    0x3a7: v3a7(0x0) = CONST 
    0x3aa: REVERT v3a7(0x0), v3a7(0x0)

    Begin block 0x3ab
    prev=[0x3a0], succ=[0x777]
    =================================
    0x3ac: v3ac(0xa154) = CONST 
    0x3af: v3af(0x777) = CONST 
    0x3b2: JUMP v3af(0x777)

    Begin block 0x777
    prev=[0x3ab], succ=[0xa154]
    =================================
    0x778: v778(0x8) = CONST 
    0x77a: v77a = SLOAD v778(0x8)
    0x77b: v77b(0x1) = CONST 
    0x77d: v77d(0xa0) = CONST 
    0x77f: v77f(0x2) = CONST 
    0x781: v781(0x10000000000000000000000000000000000000000) = EXP v77f(0x2), v77d(0xa0)
    0x782: v782(0xffffffffffffffffffffffffffffffffffffffff) = SUB v781(0x10000000000000000000000000000000000000000), v77b(0x1)
    0x783: v783 = AND v782(0xffffffffffffffffffffffffffffffffffffffff), v77a
    0x785: JUMP v3ac(0xa154)

    Begin block 0xa154
    prev=[0x777], succ=[]
    =================================
    0xa155: va155(0x40) = CONST 
    0xa157: va157 = MLOAD va155(0x40)
    0xa158: va158(0x1) = CONST 
    0xa15a: va15a(0xa0) = CONST 
    0xa15c: va15c(0x2) = CONST 
    0xa15e: va15e(0x10000000000000000000000000000000000000000) = EXP va15c(0x2), va15a(0xa0)
    0xa15f: va15f(0xffffffffffffffffffffffffffffffffffffffff) = SUB va15e(0x10000000000000000000000000000000000000000), va158(0x1)
    0xa162: va162 = AND v783, va15f(0xffffffffffffffffffffffffffffffffffffffff)
    0xa164: MSTORE va157, va162
    0xa165: va165(0x20) = CONST 
    0xa167: va167 = ADD va165(0x20), va157
    0xa168: va168(0x40) = CONST 
    0xa16a: va16a = MLOAD va168(0x40)
    0xa16d: va16d = SUB va167, va16a
    0xa16f: RETURN va16a, va16d

}

function 0x3b3(v3b3arg0, v3b3arg1, v3b3arg2, v3b3arg3) private {
    Begin block 0x3b3
    prev=[], succ=[0x3c6, 0x3ca]
    =================================
    0x3b4: v3b4(0x0) = CONST 
    0x3b6: v3b6(0x1) = CONST 
    0x3b8: v3b8(0xa0) = CONST 
    0x3ba: v3ba(0x2) = CONST 
    0x3bc: v3bc(0x10000000000000000000000000000000000000000) = EXP v3ba(0x2), v3b8(0xa0)
    0x3bd: v3bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3bc(0x10000000000000000000000000000000000000000), v3b6(0x1)
    0x3bf: v3bf = AND v3b3arg1, v3bd(0xffffffffffffffffffffffffffffffffffffffff)
    0x3c0: v3c0 = ISZERO v3bf
    0x3c1: v3c1 = ISZERO v3c0
    0x3c2: v3c2(0x3ca) = CONST 
    0x3c5: JUMPI v3c2(0x3ca), v3c1

    Begin block 0x3c6
    prev=[0x3b3], succ=[]
    =================================
    0x3c6: v3c6(0x0) = CONST 
    0x3c9: REVERT v3c6(0x0), v3c6(0x0)

    Begin block 0x3ca
    prev=[0x3b3], succ=[0x3ec, 0x3f0]
    =================================
    0x3cb: v3cb(0x1) = CONST 
    0x3cd: v3cd(0xa0) = CONST 
    0x3cf: v3cf(0x2) = CONST 
    0x3d1: v3d1(0x10000000000000000000000000000000000000000) = EXP v3cf(0x2), v3cd(0xa0)
    0x3d2: v3d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d1(0x10000000000000000000000000000000000000000), v3cb(0x1)
    0x3d4: v3d4 = AND v3b3arg2, v3d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d5: v3d5(0x0) = CONST 
    0x3d9: MSTORE v3d5(0x0), v3d4
    0x3da: v3da(0x4) = CONST 
    0x3dc: v3dc(0x20) = CONST 
    0x3de: MSTORE v3dc(0x20), v3da(0x4)
    0x3df: v3df(0x40) = CONST 
    0x3e2: v3e2 = SHA3 v3d5(0x0), v3df(0x40)
    0x3e3: v3e3 = SLOAD v3e2
    0x3e6: v3e6 = LT v3e3, v3b3arg0
    0x3e7: v3e7 = ISZERO v3e6
    0x3e8: v3e8(0x3f0) = CONST 
    0x3eb: JUMPI v3e8(0x3f0), v3e7

    Begin block 0x3ec
    prev=[0x3ca], succ=[]
    =================================
    0x3ec: v3ec(0x0) = CONST 
    0x3ef: REVERT v3ec(0x0), v3ec(0x0)

    Begin block 0x3f0
    prev=[0x3ca], succ=[0x412, 0x416]
    =================================
    0x3f1: v3f1(0x1) = CONST 
    0x3f3: v3f3(0xa0) = CONST 
    0x3f5: v3f5(0x2) = CONST 
    0x3f7: v3f7(0x10000000000000000000000000000000000000000) = EXP v3f5(0x2), v3f3(0xa0)
    0x3f8: v3f8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3f7(0x10000000000000000000000000000000000000000), v3f1(0x1)
    0x3fa: v3fa = AND v3b3arg1, v3f8(0xffffffffffffffffffffffffffffffffffffffff)
    0x3fb: v3fb(0x0) = CONST 
    0x3ff: MSTORE v3fb(0x0), v3fa
    0x400: v400(0x4) = CONST 
    0x402: v402(0x20) = CONST 
    0x404: MSTORE v402(0x20), v400(0x4)
    0x405: v405(0x40) = CONST 
    0x408: v408 = SHA3 v3fb(0x0), v405(0x40)
    0x409: v409 = SLOAD v408
    0x40c: v40c = ADD v409, v3b3arg0
    0x40d: v40d = GT v40c, v409
    0x40e: v40e(0x416) = CONST 
    0x411: JUMPI v40e(0x416), v40d

    Begin block 0x412
    prev=[0x3f0], succ=[]
    =================================
    0x412: v412(0x0) = CONST 
    0x415: REVERT v412(0x0), v412(0x0)

    Begin block 0x416
    prev=[0x3f0], succ=[0x456, 0x457]
    =================================
    0x418: v418(0x1) = CONST 
    0x41a: v41a(0xa0) = CONST 
    0x41c: v41c(0x2) = CONST 
    0x41e: v41e(0x10000000000000000000000000000000000000000) = EXP v41c(0x2), v41a(0xa0)
    0x41f: v41f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v41e(0x10000000000000000000000000000000000000000), v418(0x1)
    0x422: v422 = AND v41f(0xffffffffffffffffffffffffffffffffffffffff), v3b3arg1
    0x423: v423(0x0) = CONST 
    0x427: MSTORE v423(0x0), v422
    0x428: v428(0x4) = CONST 
    0x42a: v42a(0x20) = CONST 
    0x42c: MSTORE v42a(0x20), v428(0x4)
    0x42d: v42d(0x40) = CONST 
    0x431: v431 = SHA3 v423(0x0), v42d(0x40)
    0x433: v433 = SLOAD v431
    0x436: v436 = AND v3b3arg2, v41f(0xffffffffffffffffffffffffffffffffffffffff)
    0x438: MSTORE v423(0x0), v436
    0x43a: v43a = SHA3 v423(0x0), v42d(0x40)
    0x43c: v43c = SLOAD v43a
    0x43f: v43f = SUB v43c, v3b3arg0
    0x441: SSTORE v43a, v43f
    0x443: v443 = SLOAD v431
    0x445: v445 = ADD v3b3arg0, v443
    0x449: SSTORE v431, v445
    0x44b: v44b = SLOAD v43a
    0x44d: v44d = ADD v433, v43c
    0x44f: v44f = ADD v44b, v445
    0x451: v451 = EQ v44d, v44f
    0x452: v452(0x457) = CONST 
    0x455: JUMPI v452(0x457), v451

    Begin block 0x456
    prev=[0x416], succ=[]
    =================================
    0x456: THROW 

    Begin block 0x457
    prev=[0x416], succ=[]
    =================================
    0x459: v459(0x1) = CONST 
    0x45b: v45b(0xa0) = CONST 
    0x45d: v45d(0x2) = CONST 
    0x45f: v45f(0x10000000000000000000000000000000000000000) = EXP v45d(0x2), v45b(0xa0)
    0x460: v460(0xffffffffffffffffffffffffffffffffffffffff) = SUB v45f(0x10000000000000000000000000000000000000000), v459(0x1)
    0x461: v461 = AND v460(0xffffffffffffffffffffffffffffffffffffffff), v3b3arg1
    0x463: v463(0x1) = CONST 
    0x465: v465(0xa0) = CONST 
    0x467: v467(0x2) = CONST 
    0x469: v469(0x10000000000000000000000000000000000000000) = EXP v467(0x2), v465(0xa0)
    0x46a: v46a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v469(0x10000000000000000000000000000000000000000), v463(0x1)
    0x46b: v46b = AND v46a(0xffffffffffffffffffffffffffffffffffffffff), v3b3arg2
    0x46c: v46c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x48e: v48e(0x40) = CONST 
    0x490: v490 = MLOAD v48e(0x40)
    0x493: MSTORE v490, v3b3arg0
    0x494: v494(0x20) = CONST 
    0x496: v496 = ADD v494(0x20), v490
    0x497: v497(0x40) = CONST 
    0x499: v499 = MLOAD v497(0x40)
    0x49c: v49c = SUB v496, v499
    0x49e: LOG3 v499, v49c, v46c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v46b, v461
    0x4a3: RETURNPRIVATE v3b3arg3

}

function 0x4a4(v4a4arg0) private {
    Begin block 0x4a4
    prev=[], succ=[0x4f4, 0xa18f]
    =================================
    0x4a5: v4a5(0x0) = CONST 
    0x4a8: v4a8 = SLOAD v4a5(0x0)
    0x4a9: v4a9(0x1) = CONST 
    0x4ac: v4ac(0x1) = CONST 
    0x4ae: v4ae = AND v4ac(0x1), v4a8
    0x4af: v4af = ISZERO v4ae
    0x4b0: v4b0(0x100) = CONST 
    0x4b3: v4b3 = MUL v4b0(0x100), v4af
    0x4b4: v4b4 = SUB v4b3, v4a9(0x1)
    0x4b5: v4b5 = AND v4b4, v4a8
    0x4b6: v4b6(0x2) = CONST 
    0x4b9: v4b9 = DIV v4b5, v4b6(0x2)
    0x4bb: v4bb(0x1f) = CONST 
    0x4bd: v4bd = ADD v4bb(0x1f), v4b9
    0x4be: v4be(0x20) = CONST 
    0x4c2: v4c2 = DIV v4bd, v4be(0x20)
    0x4c3: v4c3 = MUL v4c2, v4be(0x20)
    0x4c4: v4c4(0x20) = CONST 
    0x4c6: v4c6 = ADD v4c4(0x20), v4c3
    0x4c7: v4c7(0x40) = CONST 
    0x4c9: v4c9 = MLOAD v4c7(0x40)
    0x4cc: v4cc = ADD v4c9, v4c6
    0x4cd: v4cd(0x40) = CONST 
    0x4cf: MSTORE v4cd(0x40), v4cc
    0x4d6: MSTORE v4c9, v4b9
    0x4d7: v4d7(0x20) = CONST 
    0x4d9: v4d9 = ADD v4d7(0x20), v4c9
    0x4dc: v4dc = SLOAD v4a5(0x0)
    0x4dd: v4dd(0x1) = CONST 
    0x4e0: v4e0(0x1) = CONST 
    0x4e2: v4e2 = AND v4e0(0x1), v4dc
    0x4e3: v4e3 = ISZERO v4e2
    0x4e4: v4e4(0x100) = CONST 
    0x4e7: v4e7 = MUL v4e4(0x100), v4e3
    0x4e8: v4e8 = SUB v4e7, v4dd(0x1)
    0x4e9: v4e9 = AND v4e8, v4dc
    0x4ea: v4ea(0x2) = CONST 
    0x4ed: v4ed = DIV v4e9, v4ea(0x2)
    0x4ef: v4ef = ISZERO v4ed
    0x4f0: v4f0(0xa18f) = CONST 
    0x4f3: JUMPI v4f0(0xa18f), v4ef

    Begin block 0x4f4
    prev=[0x4a4], succ=[0x4fc, 0x50f0x4a4]
    =================================
    0x4f5: v4f5(0x1f) = CONST 
    0x4f7: v4f7 = LT v4f5(0x1f), v4ed
    0x4f8: v4f8(0x50f) = CONST 
    0x4fb: JUMPI v4f8(0x50f), v4f7

    Begin block 0x4fc
    prev=[0x4f4], succ=[0xa1b6]
    =================================
    0x4fc: v4fc(0x100) = CONST 
    0x501: v501 = SLOAD v4a5(0x0)
    0x502: v502 = DIV v501, v4fc(0x100)
    0x503: v503 = MUL v502, v4fc(0x100)
    0x505: MSTORE v4d9, v503
    0x507: v507(0x20) = CONST 
    0x509: v509 = ADD v507(0x20), v4d9
    0x50b: v50b(0xa1b6) = CONST 
    0x50e: JUMP v50b(0xa1b6)

    Begin block 0xa1b6
    prev=[0x4fc], succ=[]
    =================================
    0xa1bd: RETURNPRIVATE v4a4arg0, v4c9, v4a4arg0

    Begin block 0x50f0x4a4
    prev=[0x4f4], succ=[0x51d0x4a4]
    =================================
    0x5110x4a4: v4a4511 = ADD v4d9, v4ed
    0x5140x4a4: v4a4514(0x0) = CONST 
    0x5160x4a4: MSTORE v4a4514(0x0), v4a5(0x0)
    0x5170x4a4: v4a4517(0x20) = CONST 
    0x5190x4a4: v4a4519(0x0) = CONST 
    0x51b0x4a4: v4a451b = SHA3 v4a4519(0x0), v4a4517(0x20)
    0x2d740x4a4: v4a42d74(0x51d) = CONST 
    0x2d940x4a4: JUMP v4a42d74(0x51d)

    Begin block 0x51d0x4a4
    prev=[0x50f0x4a4, 0x51d0x4a4], succ=[0x51d0x4a4, 0x5310x4a4]
    =================================
    0x51d0x4a4_0x0: v51d4a4_0 = PHI v4d9, v4a4529
    0x51d0x4a4_0x1: v51d4a4_1 = PHI v4a4525, v4a451b
    0x51f0x4a4: v4a451f = SLOAD v51d4a4_1
    0x5210x4a4: MSTORE v51d4a4_0, v4a451f
    0x5230x4a4: v4a4523(0x1) = CONST 
    0x5250x4a4: v4a4525 = ADD v4a4523(0x1), v51d4a4_1
    0x5270x4a4: v4a4527(0x20) = CONST 
    0x5290x4a4: v4a4529 = ADD v4a4527(0x20), v51d4a4_0
    0x52c0x4a4: v4a452c = GT v4a4511, v4a4529
    0x52d0x4a4: v4a452d(0x51d) = CONST 
    0x5300x4a4: JUMPI v4a452d(0x51d), v4a452c

    Begin block 0x5310x4a4
    prev=[0x51d0x4a4], succ=[0xa22b0x4a4]
    =================================
    0x5330x4a4: v4a4533 = SUB v4a4529, v4a4511
    0x5340x4a4: v4a4534(0x1f) = CONST 
    0x5360x4a4: v4a4536 = AND v4a4534(0x1f), v4a4533
    0x5380x4a4: v4a4538 = ADD v4a4511, v4a4536
    0x37740x4a4: v4a43774(0xa22b) = CONST 
    0x37940x4a4: JUMP v4a43774(0xa22b)

    Begin block 0xa22b0x4a4
    prev=[0x5310x4a4], succ=[]
    =================================
    0xa2320x4a4: RETURNPRIVATE v4a4arg0, v4c9, v4a4arg0

    Begin block 0xa18f
    prev=[0x4a4], succ=[]
    =================================
    0xa196: RETURNPRIVATE v4a4arg0, v4c9, v4a4arg0

}

function 0x6c5(v6c5arg0) private {
    Begin block 0x6c5
    prev=[], succ=[0x715, 0xa1dd]
    =================================
    0x6c6: v6c6(0x1) = CONST 
    0x6c9: v6c9 = SLOAD v6c6(0x1)
    0x6ca: v6ca(0x1) = CONST 
    0x6cd: v6cd(0x1) = CONST 
    0x6cf: v6cf = AND v6cd(0x1), v6c9
    0x6d0: v6d0 = ISZERO v6cf
    0x6d1: v6d1(0x100) = CONST 
    0x6d4: v6d4 = MUL v6d1(0x100), v6d0
    0x6d5: v6d5 = SUB v6d4, v6ca(0x1)
    0x6d6: v6d6 = AND v6d5, v6c9
    0x6d7: v6d7(0x2) = CONST 
    0x6da: v6da = DIV v6d6, v6d7(0x2)
    0x6dc: v6dc(0x1f) = CONST 
    0x6de: v6de = ADD v6dc(0x1f), v6da
    0x6df: v6df(0x20) = CONST 
    0x6e3: v6e3 = DIV v6de, v6df(0x20)
    0x6e4: v6e4 = MUL v6e3, v6df(0x20)
    0x6e5: v6e5(0x20) = CONST 
    0x6e7: v6e7 = ADD v6e5(0x20), v6e4
    0x6e8: v6e8(0x40) = CONST 
    0x6ea: v6ea = MLOAD v6e8(0x40)
    0x6ed: v6ed = ADD v6ea, v6e7
    0x6ee: v6ee(0x40) = CONST 
    0x6f0: MSTORE v6ee(0x40), v6ed
    0x6f7: MSTORE v6ea, v6da
    0x6f8: v6f8(0x20) = CONST 
    0x6fa: v6fa = ADD v6f8(0x20), v6ea
    0x6fd: v6fd = SLOAD v6c6(0x1)
    0x6fe: v6fe(0x1) = CONST 
    0x701: v701(0x1) = CONST 
    0x703: v703 = AND v701(0x1), v6fd
    0x704: v704 = ISZERO v703
    0x705: v705(0x100) = CONST 
    0x708: v708 = MUL v705(0x100), v704
    0x709: v709 = SUB v708, v6fe(0x1)
    0x70a: v70a = AND v709, v6fd
    0x70b: v70b(0x2) = CONST 
    0x70e: v70e = DIV v70a, v70b(0x2)
    0x710: v710 = ISZERO v70e
    0x711: v711(0xa1dd) = CONST 
    0x714: JUMPI v711(0xa1dd), v710

    Begin block 0x715
    prev=[0x6c5], succ=[0x71d, 0x50f0x6c5]
    =================================
    0x716: v716(0x1f) = CONST 
    0x718: v718 = LT v716(0x1f), v70e
    0x719: v719(0x50f) = CONST 
    0x71c: JUMPI v719(0x50f), v718

    Begin block 0x71d
    prev=[0x715], succ=[0xa204]
    =================================
    0x71d: v71d(0x100) = CONST 
    0x722: v722 = SLOAD v6c6(0x1)
    0x723: v723 = DIV v722, v71d(0x100)
    0x724: v724 = MUL v723, v71d(0x100)
    0x726: MSTORE v6fa, v724
    0x728: v728(0x20) = CONST 
    0x72a: v72a = ADD v728(0x20), v6fa
    0x72c: v72c(0xa204) = CONST 
    0x72f: JUMP v72c(0xa204)

    Begin block 0xa204
    prev=[0x71d], succ=[]
    =================================
    0xa20b: RETURNPRIVATE v6c5arg0, v6ea, v6c5arg0

    Begin block 0x50f0x6c5
    prev=[0x715], succ=[0x51d0x6c5]
    =================================
    0x5110x6c5: v6c5511 = ADD v6fa, v70e
    0x5140x6c5: v6c5514(0x0) = CONST 
    0x5160x6c5: MSTORE v6c5514(0x0), v6c6(0x1)
    0x5170x6c5: v6c5517(0x20) = CONST 
    0x5190x6c5: v6c5519(0x0) = CONST 
    0x51b0x6c5: v6c551b = SHA3 v6c5519(0x0), v6c5517(0x20)
    0x2d740x6c5: v6c52d74(0x51d) = CONST 
    0x2d940x6c5: JUMP v6c52d74(0x51d)

    Begin block 0x51d0x6c5
    prev=[0x51d0x6c5, 0x50f0x6c5], succ=[0x5310x6c5, 0x51d0x6c5]
    =================================
    0x51d0x6c5_0x0: v51d6c5_0 = PHI v6fa, v6c5529
    0x51d0x6c5_0x1: v51d6c5_1 = PHI v6c5525, v6c551b
    0x51f0x6c5: v6c551f = SLOAD v51d6c5_1
    0x5210x6c5: MSTORE v51d6c5_0, v6c551f
    0x5230x6c5: v6c5523(0x1) = CONST 
    0x5250x6c5: v6c5525 = ADD v6c5523(0x1), v51d6c5_1
    0x5270x6c5: v6c5527(0x20) = CONST 
    0x5290x6c5: v6c5529 = ADD v6c5527(0x20), v51d6c5_0
    0x52c0x6c5: v6c552c = GT v6c5511, v6c5529
    0x52d0x6c5: v6c552d(0x51d) = CONST 
    0x5300x6c5: JUMPI v6c552d(0x51d), v6c552c

    Begin block 0x5310x6c5
    prev=[0x51d0x6c5], succ=[0xa22b0x6c5]
    =================================
    0x5330x6c5: v6c5533 = SUB v6c5529, v6c5511
    0x5340x6c5: v6c5534(0x1f) = CONST 
    0x5360x6c5: v6c5536 = AND v6c5534(0x1f), v6c5533
    0x5380x6c5: v6c5538 = ADD v6c5511, v6c5536
    0x37740x6c5: v6c53774(0xa22b) = CONST 
    0x37940x6c5: JUMP v6c53774(0xa22b)

    Begin block 0xa22b0x6c5
    prev=[0x5310x6c5], succ=[]
    =================================
    0xa2320x6c5: RETURNPRIVATE v6c5arg0, v6ea, v6c5arg0

    Begin block 0xa1dd
    prev=[0x6c5], succ=[]
    =================================
    0xa1e4: RETURNPRIVATE v6c5arg0, v6ea, v6c5arg0

}

function 0x73f(v73farg0, v73farg1, v73farg2) private {
    Begin block 0x73f
    prev=[], succ=[0x74a]
    =================================
    0x740: v740(0x74a) = CONST 
    0x743: v743 = CALLER 
    0x746: v746(0x3b3) = CONST 
    0x749: CALLPRIVATE v746(0x3b3), v73farg0, v73farg1, v743, v740(0x74a)

    Begin block 0x74a
    prev=[0x73f], succ=[]
    =================================
    0x74d: RETURNPRIVATE v73farg2

}

function fallback()() public {
    Begin block 0xcf
    prev=[], succ=[0xe0, 0xdc]
    =================================
    0xd0: vd0(0x0) = CONST 
    0xd2: vd2(0x7) = CONST 
    0xd4: vd4 = SLOAD vd2(0x7)
    0xd5: vd5 = TIMESTAMP 
    0xd6: vd6 = GT vd5, vd4
    0xd7: vd7 = ISZERO vd6
    0xd8: vd8(0xe0) = CONST 
    0xdb: JUMPI vd8(0xe0), vd7

    Begin block 0xe0
    prev=[0xcf], succ=[0x106, 0x125]
    =================================
    0xe1: ve1(0x2) = CONST 
    0xe3: ve3 = SLOAD ve1(0x2)
    0xe4: ve4(0x6) = CONST 
    0xe6: ve6 = SLOAD ve4(0x6)
    0xe7: ve7(0xde0b6b3a7640000) = CONST 
    0xf1: vf1(0xff) = CONST 
    0xf3: vf3 = AND vf1(0xff), ve3
    0xf4: vf4(0xa) = CONST 
    0xf6: vf6 = EXP vf4(0xa), vf3
    0xf7: vf7 = CALLVALUE 
    0xfa: vfa = MUL ve6, vf7
    0xfb: vfb = MUL vfa, vf6
    0xfc: vfc = DIV vfb, ve7(0xde0b6b3a7640000)
    0x100: v100 = ISZERO vfc
    0x102: v102(0x125) = CONST 
    0x105: JUMPI v102(0x125), v100

    Begin block 0x106
    prev=[0xe0], succ=[0x125]
    =================================
    0x107: v107(0x8) = CONST 
    0x109: v109 = SLOAD v107(0x8)
    0x10a: v10a(0x1) = CONST 
    0x10c: v10c(0xa0) = CONST 
    0x10e: v10e(0x2) = CONST 
    0x110: v110(0x10000000000000000000000000000000000000000) = EXP v10e(0x2), v10c(0xa0)
    0x111: v111(0xffffffffffffffffffffffffffffffffffffffff) = SUB v110(0x10000000000000000000000000000000000000000), v10a(0x1)
    0x112: v112 = AND v111(0xffffffffffffffffffffffffffffffffffffffff), v109
    0x113: v113(0x0) = CONST 
    0x117: MSTORE v113(0x0), v112
    0x118: v118(0x4) = CONST 
    0x11a: v11a(0x20) = CONST 
    0x11c: MSTORE v11a(0x20), v118(0x4)
    0x11d: v11d(0x40) = CONST 
    0x120: v120 = SHA3 v113(0x0), v11d(0x40)
    0x121: v121 = SLOAD v120
    0x124: v124 = LT v121, vfc
    0xf74: vf74(0x125) = CONST 
    0xf94: JUMP vf74(0x125)

    Begin block 0x125
    prev=[0xe0, 0x106], succ=[0x12b, 0x12f]
    =================================
    0x125_0x0: v125_0 = PHI v100, v124
    0x126: v126 = ISZERO v125_0
    0x127: v127(0x12f) = CONST 
    0x12a: JUMPI v127(0x12f), v126

    Begin block 0x12b
    prev=[0x125], succ=[]
    =================================
    0x12b: v12b(0x0) = CONST 
    0x12e: REVERT v12b(0x0), v12b(0x0)

    Begin block 0x12f
    prev=[0x125], succ=[0x146]
    =================================
    0x130: v130(0x8) = CONST 
    0x132: v132 = SLOAD v130(0x8)
    0x133: v133(0x146) = CONST 
    0x137: v137(0x1) = CONST 
    0x139: v139(0xa0) = CONST 
    0x13b: v13b(0x2) = CONST 
    0x13d: v13d(0x10000000000000000000000000000000000000000) = EXP v13b(0x2), v139(0xa0)
    0x13e: v13e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13d(0x10000000000000000000000000000000000000000), v137(0x1)
    0x13f: v13f = AND v13e(0xffffffffffffffffffffffffffffffffffffffff), v132
    0x140: v140 = CALLER 
    0x142: v142(0x3b3) = CONST 
    0x145: CALLPRIVATE v142(0x3b3), vfc, v140, v13f, v133(0x146)

    Begin block 0x146
    prev=[0x12f], succ=[]
    =================================
    0x147: v147 = CALLVALUE 
    0x148: v148 = CALLER 
    0x149: v149(0x1) = CONST 
    0x14b: v14b(0xa0) = CONST 
    0x14d: v14d(0x2) = CONST 
    0x14f: v14f(0x10000000000000000000000000000000000000000) = EXP v14d(0x2), v14b(0xa0)
    0x150: v150(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14f(0x10000000000000000000000000000000000000000), v149(0x1)
    0x151: v151 = AND v150(0xffffffffffffffffffffffffffffffffffffffff), v148
    0x152: v152(0x4a987bc3d04b32db133ad9a3c7c0d8ecc441eb56f45a62b92c38384c095e7ac0) = CONST 
    0x174: v174(0x40) = CONST 
    0x176: v176 = MLOAD v174(0x40)
    0x179: MSTORE v176, vfc
    0x17a: v17a(0x20) = CONST 
    0x17c: v17c = ADD v17a(0x20), v176
    0x17d: v17d(0x40) = CONST 
    0x17f: v17f = MLOAD v17d(0x40)
    0x182: v182 = SUB v17c, v17f
    0x184: LOG3 v17f, v182, v152(0x4a987bc3d04b32db133ad9a3c7c0d8ecc441eb56f45a62b92c38384c095e7ac0), v151, v147
    0x186: STOP 

    Begin block 0xdc
    prev=[0xcf], succ=[]
    =================================
    0xdc: vdc(0x0) = CONST 
    0xdf: REVERT vdc(0x0), vdc(0x0)

}

