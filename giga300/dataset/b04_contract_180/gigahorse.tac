// ---- Gigahorse recovered facts ----
// Contract: b04_contract_180
// Public functions (16):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   tokenFallback(address,uint256,bytes)  [0xc0ee0b8a]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transfer(address,uint256,bytes)  [0xbe45fd62]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   transferToken(address,address,uint256)  [0xf5537ede]
//   withdraw()  [0x3ccfd60b]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (2):
//   transferFrom(address,address,uint256) guarded by 0x2
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x254d0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x11ed0: v11ed0(0x254d0) = CONST 
    0x11ef0: JUMPI v11ed0(0x254d0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x8a]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x8da5cb5b) = CONST 
    0x19: v19 = GT v14(0x8da5cb5b), v12
    0x1a: v1a(0x8a) = CONST 
    0x1d: JUMPI v1a(0x8a), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x59]
    =================================
    0x1f: v1f(0xc0ee0b8a) = CONST 
    0x24: v24 = GT v1f(0xc0ee0b8a), v12
    0x25: v25(0x59) = CONST 
    0x28: JUMPI v25(0x59), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x22cd0]
    =================================
    0x2a: v2a(0xc0ee0b8a) = CONST 
    0x2f: v2f = EQ v2a(0xc0ee0b8a), v12
    0x128d0: v128d0(0x22cd0) = CONST 
    0x128f0: JUMPI v128d0(0x22cd0), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x236d0]
    =================================
    0x35: v35(0xdd62ed3e) = CONST 
    0x3a: v3a = EQ v35(0xdd62ed3e), v12
    0x132d0: v132d0(0x236d0) = CONST 
    0x132f0: JUMPI v132d0(0x236d0), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x240d0]
    =================================
    0x40: v40(0xf2fde38b) = CONST 
    0x45: v45 = EQ v40(0xf2fde38b), v12
    0x13cd0: v13cd0(0x240d0) = CONST 
    0x13cf0: JUMPI v13cd0(0x240d0), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x24ad0]
    =================================
    0x4b: v4b(0xf5537ede) = CONST 
    0x50: v50 = EQ v4b(0xf5537ede), v12
    0x146d0: v146d0(0x24ad0) = CONST 
    0x146f0: JUMPI v146d0(0x24ad0), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x6535]
    =================================
    0x55: v55(0x6535) = CONST 
    0x58: JUMP v55(0x6535)

    Begin block 0x6535
    prev=[0x55], succ=[]
    =================================
    0x6536: STOP 

    Begin block 0x24ad0
    prev=[0x4a], succ=[]
    =================================
    0x24af0: v24af0(0x51b) = CONST 
    0x24b10: CALLPRIVATE v24af0(0x51b)

    Begin block 0x240d0
    prev=[0x3f], succ=[]
    =================================
    0x240f0: v240f0(0x4e8) = CONST 
    0x24110: CALLPRIVATE v240f0(0x4e8)

    Begin block 0x236d0
    prev=[0x34], succ=[]
    =================================
    0x236f0: v236f0(0x4ad) = CONST 
    0x23710: CALLPRIVATE v236f0(0x4ad)

    Begin block 0x22cd0
    prev=[0x29], succ=[]
    =================================
    0x22cf0: v22cf0(0x3e5) = CONST 
    0x22d10: CALLPRIVATE v22cf0(0x3e5)

    Begin block 0x59
    prev=[0x1e], succ=[0x65, 0x204d0]
    =================================
    0x5b: v5b(0x8da5cb5b) = CONST 
    0x60: v60 = EQ v5b(0x8da5cb5b), v12
    0x150d0: v150d0(0x204d0) = CONST 
    0x150f0: JUMPI v150d0(0x204d0), v60

    Begin block 0x65
    prev=[0x59], succ=[0x70, 0x20ed0]
    =================================
    0x66: v66(0x95d89b41) = CONST 
    0x6b: v6b = EQ v66(0x95d89b41), v12
    0x15ad0: v15ad0(0x20ed0) = CONST 
    0x15af0: JUMPI v15ad0(0x20ed0), v6b

    Begin block 0x70
    prev=[0x65], succ=[0x7b, 0x218d0]
    =================================
    0x71: v71(0xa9059cbb) = CONST 
    0x76: v76 = EQ v71(0xa9059cbb), v12
    0x164d0: v164d0(0x218d0) = CONST 
    0x164f0: JUMPI v164d0(0x218d0), v76

    Begin block 0x7b
    prev=[0x70], succ=[0x86, 0x222d0]
    =================================
    0x7c: v7c(0xbe45fd62) = CONST 
    0x81: v81 = EQ v7c(0xbe45fd62), v12
    0x16ed0: v16ed0(0x222d0) = CONST 
    0x16ef0: JUMPI v16ed0(0x222d0), v81

    Begin block 0x86
    prev=[0x7b], succ=[0x6556]
    =================================
    0x86: v86(0x6556) = CONST 
    0x89: JUMP v86(0x6556)

    Begin block 0x6556
    prev=[0x86], succ=[]
    =================================
    0x6557: STOP 

    Begin block 0x222d0
    prev=[0x7b], succ=[]
    =================================
    0x222f0: v222f0(0x31d) = CONST 
    0x22310: CALLPRIVATE v222f0(0x31d)

    Begin block 0x218d0
    prev=[0x70], succ=[]
    =================================
    0x218f0: v218f0(0x2e4) = CONST 
    0x21910: CALLPRIVATE v218f0(0x2e4)

    Begin block 0x20ed0
    prev=[0x65], succ=[]
    =================================
    0x20ef0: v20ef0(0x2cf) = CONST 
    0x20f10: CALLPRIVATE v20ef0(0x2cf)

    Begin block 0x204d0
    prev=[0x59], succ=[]
    =================================
    0x204f0: v204f0(0x29e) = CONST 
    0x20510: CALLPRIVATE v204f0(0x29e)

    Begin block 0x8a
    prev=[0xd], succ=[0x96, 0xc6]
    =================================
    0x8c: v8c(0x23b872dd) = CONST 
    0x91: v91 = GT v8c(0x23b872dd), v12
    0x92: v92(0xc6) = CONST 
    0x95: JUMPI v92(0xc6), v91

    Begin block 0x96
    prev=[0x8a], succ=[0xa1, 0x1dcd0]
    =================================
    0x97: v97(0x23b872dd) = CONST 
    0x9c: v9c = EQ v97(0x23b872dd), v12
    0x178d0: v178d0(0x1dcd0) = CONST 
    0x178f0: JUMPI v178d0(0x1dcd0), v9c

    Begin block 0xa1
    prev=[0x96], succ=[0xac, 0x1e6d0]
    =================================
    0xa2: va2(0x313ce567) = CONST 
    0xa7: va7 = EQ va2(0x313ce567), v12
    0x182d0: v182d0(0x1e6d0) = CONST 
    0x182f0: JUMPI v182d0(0x1e6d0), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x1f0d0]
    =================================
    0xad: vad(0x3ccfd60b) = CONST 
    0xb2: vb2 = EQ vad(0x3ccfd60b), v12
    0x18cd0: v18cd0(0x1f0d0) = CONST 
    0x18cf0: JUMPI v18cd0(0x1f0d0), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x1fad0]
    =================================
    0xb8: vb8(0x70a08231) = CONST 
    0xbd: vbd = EQ vb8(0x70a08231), v12
    0x196d0: v196d0(0x1fad0) = CONST 
    0x196f0: JUMPI v196d0(0x1fad0), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[0x6577]
    =================================
    0xc2: vc2(0x6577) = CONST 
    0xc5: JUMP vc2(0x6577)

    Begin block 0x6577
    prev=[0xc2], succ=[]
    =================================
    0x6578: STOP 

    Begin block 0x1fad0
    prev=[0xb7], succ=[]
    =================================
    0x1faf0: v1faf0(0x26b) = CONST 
    0x1fb10: CALLPRIVATE v1faf0(0x26b)

    Begin block 0x1f0d0
    prev=[0xac], succ=[]
    =================================
    0x1f0f0: v1f0f0(0x256) = CONST 
    0x1f110: CALLPRIVATE v1f0f0(0x256)

    Begin block 0x1e6d0
    prev=[0xa1], succ=[]
    =================================
    0x1e6f0: v1e6f0(0x22b) = CONST 
    0x1e710: CALLPRIVATE v1e6f0(0x22b)

    Begin block 0x1dcd0
    prev=[0x96], succ=[]
    =================================
    0x1dcf0: v1dcf0(0x1e8) = CONST 
    0x1dd10: CALLPRIVATE v1dcf0(0x1e8)

    Begin block 0xc6
    prev=[0x8a], succ=[0xd2, 0x1bed0]
    =================================
    0xc8: vc8(0x6fdde03) = CONST 
    0xcd: vcd = EQ vc8(0x6fdde03), v12
    0x1a0d0: v1a0d0(0x1bed0) = CONST 
    0x1a0f0: JUMPI v1a0d0(0x1bed0), vcd

    Begin block 0xd2
    prev=[0xc6], succ=[0xdd, 0x1c8d0]
    =================================
    0xd3: vd3(0x95ea7b3) = CONST 
    0xd8: vd8 = EQ vd3(0x95ea7b3), v12
    0x1aad0: v1aad0(0x1c8d0) = CONST 
    0x1aaf0: JUMPI v1aad0(0x1c8d0), vd8

    Begin block 0xdd
    prev=[0xd2], succ=[0xe8, 0x1d2d0]
    =================================
    0xde: vde(0x18160ddd) = CONST 
    0xe3: ve3 = EQ vde(0x18160ddd), v12
    0x1b4d0: v1b4d0(0x1d2d0) = CONST 
    0x1b4f0: JUMPI v1b4d0(0x1d2d0), ve3

    Begin block 0xe8
    prev=[0xdd], succ=[]
    =================================
    0xe9: STOP 

    Begin block 0x1d2d0
    prev=[0xdd], succ=[]
    =================================
    0x1d2f0: v1d2f0(0x1c1) = CONST 
    0x1d310: CALLPRIVATE v1d2f0(0x1c1)

    Begin block 0x1c8d0
    prev=[0xd2], succ=[]
    =================================
    0x1c8f0: v1c8f0(0x174) = CONST 
    0x1c910: CALLPRIVATE v1c8f0(0x174)

    Begin block 0x1bed0
    prev=[0xc6], succ=[]
    =================================
    0x1bef0: v1bef0(0xea) = CONST 
    0x1bf10: CALLPRIVATE v1bef0(0xea)

    Begin block 0x254d0
    prev=[0x0], succ=[]
    =================================
    0x254f0: v254f0(0x6514) = CONST 
    0x25510: CALLPRIVATE v254f0(0x6514)

}

function approve(address,uint256)() public {
    Begin block 0x174
    prev=[], succ=[0x17c, 0x180]
    =================================
    0x175: v175 = CALLVALUE 
    0x177: v177 = ISZERO v175
    0x178: v178(0x180) = CONST 
    0x17b: JUMPI v178(0x180), v177

    Begin block 0x17c
    prev=[0x174], succ=[]
    =================================
    0x17c: v17c(0x0) = CONST 
    0x17f: REVERT v17c(0x0), v17c(0x0)

    Begin block 0x180
    prev=[0x174], succ=[0x193, 0x197]
    =================================
    0x182: v182(0x7933) = CONST 
    0x185: v185(0x4) = CONST 
    0x188: v188 = CALLDATASIZE 
    0x189: v189 = SUB v188, v185(0x4)
    0x18a: v18a(0x40) = CONST 
    0x18d: v18d = LT v189, v18a(0x40)
    0x18e: v18e = ISZERO v18d
    0x18f: v18f(0x197) = CONST 
    0x192: JUMPI v18f(0x197), v18e

    Begin block 0x193
    prev=[0x180], succ=[]
    =================================
    0x193: v193(0x0) = CONST 
    0x196: REVERT v193(0x0), v193(0x0)

    Begin block 0x197
    prev=[0x180], succ=[0x57a]
    =================================
    0x199: v199(0x1) = CONST 
    0x19b: v19b(0x1) = CONST 
    0x19d: v19d(0xa0) = CONST 
    0x19f: v19f(0x10000000000000000000000000000000000000000) = SHL v19d(0xa0), v19b(0x1)
    0x1a0: v1a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19f(0x10000000000000000000000000000000000000000), v199(0x1)
    0x1a2: v1a2 = CALLDATALOAD v185(0x4)
    0x1a3: v1a3 = AND v1a2, v1a0(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a5: v1a5(0x20) = CONST 
    0x1a7: v1a7 = ADD v1a5(0x20), v185(0x4)
    0x1a8: v1a8 = CALLDATALOAD v1a7
    0x1a9: v1a9(0x57a) = CONST 
    0x1ac: JUMP v1a9(0x57a)

    Begin block 0x57a
    prev=[0x197], succ=[0x7933]
    =================================
    0x57b: v57b = CALLER 
    0x57c: v57c(0x0) = CONST 
    0x580: MSTORE v57c(0x0), v57b
    0x581: v581(0x2) = CONST 
    0x583: v583(0x20) = CONST 
    0x587: MSTORE v583(0x20), v581(0x2)
    0x588: v588(0x40) = CONST 
    0x58c: v58c = SHA3 v57c(0x0), v588(0x40)
    0x58d: v58d(0x1) = CONST 
    0x58f: v58f(0x1) = CONST 
    0x591: v591(0xa0) = CONST 
    0x593: v593(0x10000000000000000000000000000000000000000) = SHL v591(0xa0), v58f(0x1)
    0x594: v594(0xffffffffffffffffffffffffffffffffffffffff) = SUB v593(0x10000000000000000000000000000000000000000), v58d(0x1)
    0x596: v596 = AND v1a3, v594(0xffffffffffffffffffffffffffffffffffffffff)
    0x599: MSTORE v57c(0x0), v596
    0x59c: MSTORE v583(0x20), v58c
    0x59f: v59f = SHA3 v57c(0x0), v588(0x40)
    0x5a2: SSTORE v59f, v1a8
    0x5a4: v5a4 = MLOAD v588(0x40)
    0x5a7: MSTORE v5a4, v1a8
    0x5a9: v5a9 = MLOAD v588(0x40)
    0x5b0: v5b0(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x5d4: v5d4 = SUB v5a4, v5a9
    0x5d5: v5d5 = ADD v5d4, v583(0x20)
    0x5d7: LOG3 v5a9, v5d5, v5b0(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v57b, v596
    0x5d9: v5d9(0x1) = CONST 
    0x5df: JUMP v182(0x7933)

    Begin block 0x7933
    prev=[0x57a], succ=[]
    =================================
    0x7934: v7934(0x40) = CONST 
    0x7937: v7937 = MLOAD v7934(0x40)
    0x7939: v7939 = ISZERO v5d9(0x1)
    0x793a: v793a = ISZERO v7939
    0x793c: MSTORE v7937, v793a
    0x793d: v793d = MLOAD v7934(0x40)
    0x7941: v7941 = SUB v7937, v793d
    0x7942: v7942(0x20) = CONST 
    0x7944: v7944 = ADD v7942(0x20), v7941
    0x7946: RETURN v793d, v7944

}

function totalSupply()() public {
    Begin block 0x1c1
    prev=[], succ=[0x1c9, 0x1cd]
    =================================
    0x1c2: v1c2 = CALLVALUE 
    0x1c4: v1c4 = ISZERO v1c2
    0x1c5: v1c5(0x1cd) = CONST 
    0x1c8: JUMPI v1c5(0x1cd), v1c4

    Begin block 0x1c9
    prev=[0x1c1], succ=[]
    =================================
    0x1c9: v1c9(0x0) = CONST 
    0x1cc: REVERT v1c9(0x0), v1c9(0x0)

    Begin block 0x1cd
    prev=[0x1c1], succ=[0x5e0]
    =================================
    0x1cf: v1cf(0x7966) = CONST 
    0x1d2: v1d2(0x5e0) = CONST 
    0x1d5: JUMP v1d2(0x5e0)

    Begin block 0x5e0
    prev=[0x1cd], succ=[0x7966]
    =================================
    0x5e1: v5e1(0x409f9cbc7c4a04c220000000) = CONST 
    0x5ef: JUMP v1cf(0x7966)

    Begin block 0x7966
    prev=[0x5e0], succ=[]
    =================================
    0x7967: v7967(0x40) = CONST 
    0x796a: v796a = MLOAD v7967(0x40)
    0x796d: MSTORE v796a, v5e1(0x409f9cbc7c4a04c220000000)
    0x796e: v796e = MLOAD v7967(0x40)
    0x7972: v7972 = SUB v796a, v796e
    0x7973: v7973(0x20) = CONST 
    0x7975: v7975 = ADD v7973(0x20), v7972
    0x7977: RETURN v796e, v7975

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1e8
    prev=[], succ=[0x1f0, 0x1f4]
    =================================
    0x1e9: v1e9 = CALLVALUE 
    0x1eb: v1eb = ISZERO v1e9
    0x1ec: v1ec(0x1f4) = CONST 
    0x1ef: JUMPI v1ec(0x1f4), v1eb

    Begin block 0x1f0
    prev=[0x1e8], succ=[]
    =================================
    0x1f0: v1f0(0x0) = CONST 
    0x1f3: REVERT v1f0(0x0), v1f0(0x0)

    Begin block 0x1f4
    prev=[0x1e8], succ=[0x207, 0x20b]
    =================================
    0x1f6: v1f6(0x7997) = CONST 
    0x1f9: v1f9(0x4) = CONST 
    0x1fc: v1fc = CALLDATASIZE 
    0x1fd: v1fd = SUB v1fc, v1f9(0x4)
    0x1fe: v1fe(0x60) = CONST 
    0x201: v201 = LT v1fd, v1fe(0x60)
    0x202: v202 = ISZERO v201
    0x203: v203(0x20b) = CONST 
    0x206: JUMPI v203(0x20b), v202

    Begin block 0x207
    prev=[0x1f4], succ=[]
    =================================
    0x207: v207(0x0) = CONST 
    0x20a: REVERT v207(0x0), v207(0x0)

    Begin block 0x20b
    prev=[0x1f4], succ=[0x5f0]
    =================================
    0x20d: v20d(0x1) = CONST 
    0x20f: v20f(0x1) = CONST 
    0x211: v211(0xa0) = CONST 
    0x213: v213(0x10000000000000000000000000000000000000000) = SHL v211(0xa0), v20f(0x1)
    0x214: v214(0xffffffffffffffffffffffffffffffffffffffff) = SUB v213(0x10000000000000000000000000000000000000000), v20d(0x1)
    0x216: v216 = CALLDATALOAD v1f9(0x4)
    0x218: v218 = AND v214(0xffffffffffffffffffffffffffffffffffffffff), v216
    0x21a: v21a(0x20) = CONST 
    0x21d: v21d = ADD v1f9(0x4), v21a(0x20)
    0x21e: v21e = CALLDATALOAD v21d
    0x221: v221 = AND v214(0xffffffffffffffffffffffffffffffffffffffff), v21e
    0x223: v223(0x40) = CONST 
    0x225: v225 = ADD v223(0x40), v1f9(0x4)
    0x226: v226 = CALLDATALOAD v225
    0x227: v227(0x5f0) = CONST 
    0x22a: JUMP v227(0x5f0)

    Begin block 0x5f0
    prev=[0x20b], succ=[0x61c, 0x620]
    =================================
    0x5f1: v5f1(0x1) = CONST 
    0x5f3: v5f3(0x1) = CONST 
    0x5f5: v5f5(0xa0) = CONST 
    0x5f7: v5f7(0x10000000000000000000000000000000000000000) = SHL v5f5(0xa0), v5f3(0x1)
    0x5f8: v5f8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f7(0x10000000000000000000000000000000000000000), v5f1(0x1)
    0x5fa: v5fa = AND v218, v5f8(0xffffffffffffffffffffffffffffffffffffffff)
    0x5fb: v5fb(0x0) = CONST 
    0x5ff: MSTORE v5fb(0x0), v5fa
    0x600: v600(0x2) = CONST 
    0x602: v602(0x20) = CONST 
    0x606: MSTORE v602(0x20), v600(0x2)
    0x607: v607(0x40) = CONST 
    0x60b: v60b = SHA3 v5fb(0x0), v607(0x40)
    0x60c: v60c = CALLER 
    0x60e: MSTORE v5fb(0x0), v60c
    0x611: MSTORE v602(0x20), v60b
    0x613: v613 = SHA3 v5fb(0x0), v607(0x40)
    0x614: v614 = SLOAD v613
    0x616: v616 = GT v226, v614
    0x617: v617 = ISZERO v616
    0x618: v618(0x620) = CONST 
    0x61b: JUMPI v618(0x620), v617

    Begin block 0x61c
    prev=[0x5f0], succ=[]
    =================================
    0x61c: v61c(0x0) = CONST 
    0x61f: REVERT v61c(0x0), v61c(0x0)

    Begin block 0x620
    prev=[0x5f0], succ=[0x8eb1]
    =================================
    0x621: v621(0x1) = CONST 
    0x623: v623(0x1) = CONST 
    0x625: v625(0xa0) = CONST 
    0x627: v627(0x10000000000000000000000000000000000000000) = SHL v625(0xa0), v623(0x1)
    0x628: v628(0xffffffffffffffffffffffffffffffffffffffff) = SUB v627(0x10000000000000000000000000000000000000000), v621(0x1)
    0x62a: v62a = AND v218, v628(0xffffffffffffffffffffffffffffffffffffffff)
    0x62b: v62b(0x0) = CONST 
    0x62f: MSTORE v62b(0x0), v62a
    0x630: v630(0x2) = CONST 
    0x632: v632(0x20) = CONST 
    0x636: MSTORE v632(0x20), v630(0x2)
    0x637: v637(0x40) = CONST 
    0x63b: v63b = SHA3 v62b(0x0), v637(0x40)
    0x63c: v63c = CALLER 
    0x63e: MSTORE v62b(0x0), v63c
    0x641: MSTORE v632(0x20), v63b
    0x643: v643 = SHA3 v62b(0x0), v637(0x40)
    0x645: v645 = SLOAD v643
    0x648: v648 = SUB v645, v226
    0x64a: SSTORE v643, v648
    0x64b: v64b(0x8eb1) = CONST 
    0x651: v651(0x843) = CONST 
    0x654: CALLPRIVATE v651(0x843), v226, v221, v218, v64b(0x8eb1)

    Begin block 0x8eb1
    prev=[0x620], succ=[0x7997]
    =================================
    0x8eb3: v8eb3(0x1) = CONST 
    0x8eba: JUMP v1f6(0x7997)

    Begin block 0x7997
    prev=[0x8eb1], succ=[]
    =================================
    0x7998: v7998(0x40) = CONST 
    0x799b: v799b = MLOAD v7998(0x40)
    0x799d: v799d = ISZERO v8eb3(0x1)
    0x799e: v799e = ISZERO v799d
    0x79a0: MSTORE v799b, v799e
    0x79a1: v79a1 = MLOAD v7998(0x40)
    0x79a5: v79a5 = SUB v799b, v79a1
    0x79a6: v79a6(0x20) = CONST 
    0x79a8: v79a8 = ADD v79a6(0x20), v79a5
    0x79aa: RETURN v79a1, v79a8

}

function decimals()() public {
    Begin block 0x22b
    prev=[], succ=[0x233, 0x237]
    =================================
    0x22c: v22c = CALLVALUE 
    0x22e: v22e = ISZERO v22c
    0x22f: v22f(0x237) = CONST 
    0x232: JUMPI v22f(0x237), v22e

    Begin block 0x233
    prev=[0x22b], succ=[]
    =================================
    0x233: v233(0x0) = CONST 
    0x236: REVERT v233(0x0), v233(0x0)

    Begin block 0x237
    prev=[0x22b], succ=[0x65f]
    =================================
    0x239: v239(0x240) = CONST 
    0x23c: v23c(0x65f) = CONST 
    0x23f: JUMP v23c(0x65f)

    Begin block 0x65f
    prev=[0x237], succ=[0x240]
    =================================
    0x660: v660(0x12) = CONST 
    0x663: JUMP v239(0x240)

    Begin block 0x240
    prev=[0x65f], succ=[]
    =================================
    0x241: v241(0x40) = CONST 
    0x244: v244 = MLOAD v241(0x40)
    0x245: v245(0xff) = CONST 
    0x249: v249 = AND v660(0x12), v245(0xff)
    0x24b: MSTORE v244, v249
    0x24c: v24c = MLOAD v241(0x40)
    0x250: v250 = SUB v244, v24c
    0x251: v251(0x20) = CONST 
    0x253: v253 = ADD v251(0x20), v250
    0x255: RETURN v24c, v253

}

function withdraw()() public {
    Begin block 0x256
    prev=[], succ=[0x25e, 0x262]
    =================================
    0x257: v257 = CALLVALUE 
    0x259: v259 = ISZERO v257
    0x25a: v25a(0x262) = CONST 
    0x25d: JUMPI v25a(0x262), v259

    Begin block 0x25e
    prev=[0x256], succ=[]
    =================================
    0x25e: v25e(0x0) = CONST 
    0x261: REVERT v25e(0x0), v25e(0x0)

    Begin block 0x262
    prev=[0x256], succ=[0x79ca]
    =================================
    0x264: v264(0x79ca) = CONST 
    0x267: v267(0x664) = CONST 
    0x26a: CALLPRIVATE v267(0x664), v264(0x79ca)

    Begin block 0x79ca
    prev=[0x262], succ=[]
    =================================
    0x79cb: STOP 

}

function balanceOf(address)() public {
    Begin block 0x26b
    prev=[], succ=[0x273, 0x277]
    =================================
    0x26c: v26c = CALLVALUE 
    0x26e: v26e = ISZERO v26c
    0x26f: v26f(0x277) = CONST 
    0x272: JUMPI v26f(0x277), v26e

    Begin block 0x273
    prev=[0x26b], succ=[]
    =================================
    0x273: v273(0x0) = CONST 
    0x276: REVERT v273(0x0), v273(0x0)

    Begin block 0x277
    prev=[0x26b], succ=[0x28a, 0x28e]
    =================================
    0x279: v279(0x79eb) = CONST 
    0x27c: v27c(0x4) = CONST 
    0x27f: v27f = CALLDATASIZE 
    0x280: v280 = SUB v27f, v27c(0x4)
    0x281: v281(0x20) = CONST 
    0x284: v284 = LT v280, v281(0x20)
    0x285: v285 = ISZERO v284
    0x286: v286(0x28e) = CONST 
    0x289: JUMPI v286(0x28e), v285

    Begin block 0x28a
    prev=[0x277], succ=[]
    =================================
    0x28a: v28a(0x0) = CONST 
    0x28d: REVERT v28a(0x0), v28a(0x0)

    Begin block 0x28e
    prev=[0x277], succ=[0x6b9]
    =================================
    0x290: v290 = CALLDATALOAD v27c(0x4)
    0x291: v291(0x1) = CONST 
    0x293: v293(0x1) = CONST 
    0x295: v295(0xa0) = CONST 
    0x297: v297(0x10000000000000000000000000000000000000000) = SHL v295(0xa0), v293(0x1)
    0x298: v298(0xffffffffffffffffffffffffffffffffffffffff) = SUB v297(0x10000000000000000000000000000000000000000), v291(0x1)
    0x299: v299 = AND v298(0xffffffffffffffffffffffffffffffffffffffff), v290
    0x29a: v29a(0x6b9) = CONST 
    0x29d: JUMP v29a(0x6b9)

    Begin block 0x6b9
    prev=[0x28e], succ=[0x79eb]
    =================================
    0x6ba: v6ba(0x1) = CONST 
    0x6bc: v6bc(0x20) = CONST 
    0x6be: MSTORE v6bc(0x20), v6ba(0x1)
    0x6bf: v6bf(0x0) = CONST 
    0x6c3: MSTORE v6bf(0x0), v299
    0x6c4: v6c4(0x40) = CONST 
    0x6c7: v6c7 = SHA3 v6bf(0x0), v6c4(0x40)
    0x6c8: v6c8 = SLOAD v6c7
    0x6ca: JUMP v279(0x79eb)

    Begin block 0x79eb
    prev=[0x6b9], succ=[]
    =================================
    0x79ec: v79ec(0x40) = CONST 
    0x79ef: v79ef = MLOAD v79ec(0x40)
    0x79f2: MSTORE v79ef, v6c8
    0x79f3: v79f3 = MLOAD v79ec(0x40)
    0x79f7: v79f7 = SUB v79ef, v79f3
    0x79f8: v79f8(0x20) = CONST 
    0x79fa: v79fa = ADD v79f8(0x20), v79f7
    0x79fc: RETURN v79f3, v79fa

}

function owner()() public {
    Begin block 0x29e
    prev=[], succ=[0x2a6, 0x2aa]
    =================================
    0x29f: v29f = CALLVALUE 
    0x2a1: v2a1 = ISZERO v29f
    0x2a2: v2a2(0x2aa) = CONST 
    0x2a5: JUMPI v2a2(0x2aa), v2a1

    Begin block 0x2a6
    prev=[0x29e], succ=[]
    =================================
    0x2a6: v2a6(0x0) = CONST 
    0x2a9: REVERT v2a6(0x0), v2a6(0x0)

    Begin block 0x2aa
    prev=[0x29e], succ=[0x6cb]
    =================================
    0x2ac: v2ac(0x2b3) = CONST 
    0x2af: v2af(0x6cb) = CONST 
    0x2b2: JUMP v2af(0x6cb)

    Begin block 0x6cb
    prev=[0x2aa], succ=[0x2b3]
    =================================
    0x6cc: v6cc(0x0) = CONST 
    0x6ce: v6ce = SLOAD v6cc(0x0)
    0x6cf: v6cf(0x1) = CONST 
    0x6d1: v6d1(0x1) = CONST 
    0x6d3: v6d3(0xa0) = CONST 
    0x6d5: v6d5(0x10000000000000000000000000000000000000000) = SHL v6d3(0xa0), v6d1(0x1)
    0x6d6: v6d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d5(0x10000000000000000000000000000000000000000), v6cf(0x1)
    0x6d7: v6d7 = AND v6d6(0xffffffffffffffffffffffffffffffffffffffff), v6ce
    0x6d9: JUMP v2ac(0x2b3)

    Begin block 0x2b3
    prev=[0x6cb], succ=[]
    =================================
    0x2b4: v2b4(0x40) = CONST 
    0x2b7: v2b7 = MLOAD v2b4(0x40)
    0x2b8: v2b8(0x1) = CONST 
    0x2ba: v2ba(0x1) = CONST 
    0x2bc: v2bc(0xa0) = CONST 
    0x2be: v2be(0x10000000000000000000000000000000000000000) = SHL v2bc(0xa0), v2ba(0x1)
    0x2bf: v2bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2be(0x10000000000000000000000000000000000000000), v2b8(0x1)
    0x2c2: v2c2 = AND v6d7, v2bf(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c4: MSTORE v2b7, v2c2
    0x2c5: v2c5 = MLOAD v2b4(0x40)
    0x2c9: v2c9 = SUB v2b7, v2c5
    0x2ca: v2ca(0x20) = CONST 
    0x2cc: v2cc = ADD v2ca(0x20), v2c9
    0x2ce: RETURN v2c5, v2cc

}

function symbol()() public {
    Begin block 0x2cf
    prev=[], succ=[0x2d7, 0x2db]
    =================================
    0x2d0: v2d0 = CALLVALUE 
    0x2d2: v2d2 = ISZERO v2d0
    0x2d3: v2d3(0x2db) = CONST 
    0x2d6: JUMPI v2d3(0x2db), v2d2

    Begin block 0x2d7
    prev=[0x2cf], succ=[]
    =================================
    0x2d7: v2d7(0x0) = CONST 
    0x2da: REVERT v2d7(0x0), v2d7(0x0)

    Begin block 0x2db
    prev=[0x2cf], succ=[0x6da]
    =================================
    0x2dd: v2dd(0x7a1c) = CONST 
    0x2e0: v2e0(0x6da) = CONST 
    0x2e3: JUMP v2e0(0x6da)

    Begin block 0x6da
    prev=[0x2db], succ=[0x7a1c]
    =================================
    0x6db: v6db(0x40) = CONST 
    0x6dd: v6dd = MLOAD v6db(0x40)
    0x6df: v6df(0x40) = CONST 
    0x6e1: v6e1 = ADD v6df(0x40), v6dd
    0x6e2: v6e2(0x40) = CONST 
    0x6e4: MSTORE v6e2(0x40), v6e1
    0x6e6: v6e6(0x4) = CONST 
    0x6e9: MSTORE v6dd, v6e6(0x4)
    0x6ea: v6ea(0x20) = CONST 
    0x6ec: v6ec = ADD v6ea(0x20), v6dd
    0x6ed: v6ed(0x1) = CONST 
    0x6ef: v6ef(0xe2) = CONST 
    0x6f1: v6f1(0x400000000000000000000000000000000000000000000000000000000) = SHL v6ef(0xe2), v6ed(0x1)
    0x6f2: v6f2(0x14d05515) = CONST 
    0x6f7: v6f7(0x5341545400000000000000000000000000000000000000000000000000000000) = MUL v6f2(0x14d05515), v6f1(0x400000000000000000000000000000000000000000000000000000000)
    0x6f9: MSTORE v6ec, v6f7(0x5341545400000000000000000000000000000000000000000000000000000000)
    0x6fc: JUMP v2dd(0x7a1c)

    Begin block 0x7a1c
    prev=[0x6da], succ=[0x1210x2cf]
    =================================
    0x7a1d: v7a1d(0x40) = CONST 
    0x7a20: v7a20 = MLOAD v7a1d(0x40)
    0x7a21: v7a21(0x20) = CONST 
    0x7a25: MSTORE v7a20, v7a21(0x20)
    0x7a27: v7a27 = MLOAD v6dd
    0x7a2a: v7a2a = ADD v7a20, v7a21(0x20)
    0x7a2b: MSTORE v7a2a, v7a27
    0x7a2d: v7a2d = MLOAD v6dd
    0x7a34: v7a34 = ADD v7a20, v7a1d(0x40)
    0x7a37: v7a37 = ADD v6dd, v7a21(0x20)
    0x7a3c: v7a3c(0x0) = CONST 
    0x8d77: v8d77(0x121) = CONST 
    0x8d97: JUMP v8d77(0x121)

    Begin block 0x1210x2cf
    prev=[0x7a1c, 0x12a0x2cf], succ=[0x1390x2cf, 0x12a0x2cf]
    =================================
    0x1210x2cf_0x0: v1212cf_0 = PHI v7a3c(0x0), v2cf134
    0x1240x2cf: v2cf124 = LT v1212cf_0, v7a2d
    0x1250x2cf: v2cf125 = ISZERO v2cf124
    0x1260x2cf: v2cf126(0x139) = CONST 
    0x1290x2cf: JUMPI v2cf126(0x139), v2cf125

    Begin block 0x1390x2cf
    prev=[0x1210x2cf], succ=[0x1660x2cf, 0x14d0x2cf]
    =================================
    0x1420x2cf: v2cf142 = ADD v7a2d, v7a34
    0x1440x2cf: v2cf144(0x1f) = CONST 
    0x1460x2cf: v2cf146 = AND v2cf144(0x1f), v7a2d
    0x1480x2cf: v2cf148 = ISZERO v2cf146
    0x1490x2cf: v2cf149(0x166) = CONST 
    0x14c0x2cf: JUMPI v2cf149(0x166), v2cf148

    Begin block 0x1660x2cf
    prev=[0x1390x2cf, 0x14d0x2cf], succ=[]
    =================================
    0x1660x2cf_0x1: v1662cf_1 = PHI v2cf163, v2cf142
    0x16c0x2cf: v2cf16c(0x40) = CONST 
    0x16e0x2cf: v2cf16e = MLOAD v2cf16c(0x40)
    0x1710x2cf: v2cf171 = SUB v1662cf_1, v2cf16e
    0x1730x2cf: RETURN v2cf16e, v2cf171

    Begin block 0x14d0x2cf
    prev=[0x1390x2cf], succ=[0x1660x2cf]
    =================================
    0x14f0x2cf: v2cf14f = SUB v2cf142, v2cf146
    0x1510x2cf: v2cf151 = MLOAD v2cf14f
    0x1520x2cf: v2cf152(0x1) = CONST 
    0x1550x2cf: v2cf155(0x20) = CONST 
    0x1570x2cf: v2cf157 = SUB v2cf155(0x20), v2cf146
    0x1580x2cf: v2cf158(0x100) = CONST 
    0x15b0x2cf: v2cf15b = EXP v2cf158(0x100), v2cf157
    0x15c0x2cf: v2cf15c = SUB v2cf15b, v2cf152(0x1)
    0x15d0x2cf: v2cf15d = NOT v2cf15c
    0x15e0x2cf: v2cf15e = AND v2cf15d, v2cf151
    0x1600x2cf: MSTORE v2cf14f, v2cf15e
    0x1610x2cf: v2cf161(0x20) = CONST 
    0x1630x2cf: v2cf163 = ADD v2cf161(0x20), v2cf14f
    0x1e5a0x2cf: v2cf1e5a(0x166) = CONST 
    0x1e7a0x2cf: JUMP v2cf1e5a(0x166)

    Begin block 0x12a0x2cf
    prev=[0x1210x2cf], succ=[0x1210x2cf]
    =================================
    0x12a0x2cf_0x0: v12a2cf_0 = PHI v7a3c(0x0), v2cf134
    0x12c0x2cf: v2cf12c = ADD v12a2cf_0, v7a37
    0x12d0x2cf: v2cf12d = MLOAD v2cf12c
    0x1300x2cf: v2cf130 = ADD v12a2cf_0, v7a34
    0x1310x2cf: MSTORE v2cf130, v2cf12d
    0x1320x2cf: v2cf132(0x20) = CONST 
    0x1340x2cf: v2cf134 = ADD v2cf132(0x20), v12a2cf_0
    0x1350x2cf: v2cf135(0x121) = CONST 
    0x1380x2cf: JUMP v2cf135(0x121)

}

function transfer(address,uint256)() public {
    Begin block 0x2e4
    prev=[], succ=[0x2ec, 0x2f0]
    =================================
    0x2e5: v2e5 = CALLVALUE 
    0x2e7: v2e7 = ISZERO v2e5
    0x2e8: v2e8(0x2f0) = CONST 
    0x2eb: JUMPI v2e8(0x2f0), v2e7

    Begin block 0x2ec
    prev=[0x2e4], succ=[]
    =================================
    0x2ec: v2ec(0x0) = CONST 
    0x2ef: REVERT v2ec(0x0), v2ec(0x0)

    Begin block 0x2f0
    prev=[0x2e4], succ=[0x303, 0x307]
    =================================
    0x2f2: v2f2(0x8db7) = CONST 
    0x2f5: v2f5(0x4) = CONST 
    0x2f8: v2f8 = CALLDATASIZE 
    0x2f9: v2f9 = SUB v2f8, v2f5(0x4)
    0x2fa: v2fa(0x40) = CONST 
    0x2fd: v2fd = LT v2f9, v2fa(0x40)
    0x2fe: v2fe = ISZERO v2fd
    0x2ff: v2ff(0x307) = CONST 
    0x302: JUMPI v2ff(0x307), v2fe

    Begin block 0x303
    prev=[0x2f0], succ=[]
    =================================
    0x303: v303(0x0) = CONST 
    0x306: REVERT v303(0x0), v303(0x0)

    Begin block 0x307
    prev=[0x2f0], succ=[0x6fd]
    =================================
    0x309: v309(0x1) = CONST 
    0x30b: v30b(0x1) = CONST 
    0x30d: v30d(0xa0) = CONST 
    0x30f: v30f(0x10000000000000000000000000000000000000000) = SHL v30d(0xa0), v30b(0x1)
    0x310: v310(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30f(0x10000000000000000000000000000000000000000), v309(0x1)
    0x312: v312 = CALLDATALOAD v2f5(0x4)
    0x313: v313 = AND v312, v310(0xffffffffffffffffffffffffffffffffffffffff)
    0x315: v315(0x20) = CONST 
    0x317: v317 = ADD v315(0x20), v2f5(0x4)
    0x318: v318 = CALLDATALOAD v317
    0x319: v319(0x6fd) = CONST 
    0x31c: JUMP v319(0x6fd)

    Begin block 0x6fd
    prev=[0x307], succ=[0x70a]
    =================================
    0x6fe: v6fe(0x0) = CONST 
    0x700: v700(0x70a) = CONST 
    0x703: v703 = CALLER 
    0x706: v706(0x843) = CONST 
    0x709: CALLPRIVATE v706(0x843), v318, v313, v703, v700(0x70a)

    Begin block 0x70a
    prev=[0x6fd], succ=[0x8db7]
    =================================
    0x70c: v70c(0x1) = CONST 
    0x712: JUMP v2f2(0x8db7)

    Begin block 0x8db7
    prev=[0x70a], succ=[]
    =================================
    0x8db8: v8db8(0x40) = CONST 
    0x8dbb: v8dbb = MLOAD v8db8(0x40)
    0x8dbd: v8dbd = ISZERO v70c(0x1)
    0x8dbe: v8dbe = ISZERO v8dbd
    0x8dc0: MSTORE v8dbb, v8dbe
    0x8dc1: v8dc1 = MLOAD v8db8(0x40)
    0x8dc5: v8dc5 = SUB v8dbb, v8dc1
    0x8dc6: v8dc6(0x20) = CONST 
    0x8dc8: v8dc8 = ADD v8dc6(0x20), v8dc5
    0x8dca: RETURN v8dc1, v8dc8

}

function transfer(address,uint256,bytes)() public {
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
    prev=[0x31d], succ=[0x33c, 0x340]
    =================================
    0x32b: v32b(0x8dea) = CONST 
    0x32e: v32e(0x4) = CONST 
    0x331: v331 = CALLDATASIZE 
    0x332: v332 = SUB v331, v32e(0x4)
    0x333: v333(0x60) = CONST 
    0x336: v336 = LT v332, v333(0x60)
    0x337: v337 = ISZERO v336
    0x338: v338(0x340) = CONST 
    0x33b: JUMPI v338(0x340), v337

    Begin block 0x33c
    prev=[0x329], succ=[]
    =================================
    0x33c: v33c(0x0) = CONST 
    0x33f: REVERT v33c(0x0), v33c(0x0)

    Begin block 0x340
    prev=[0x329], succ=[0x36c, 0x370]
    =================================
    0x341: v341(0x1) = CONST 
    0x343: v343(0x1) = CONST 
    0x345: v345(0xa0) = CONST 
    0x347: v347(0x10000000000000000000000000000000000000000) = SHL v345(0xa0), v343(0x1)
    0x348: v348(0xffffffffffffffffffffffffffffffffffffffff) = SUB v347(0x10000000000000000000000000000000000000000), v341(0x1)
    0x34a: v34a = CALLDATALOAD v32e(0x4)
    0x34b: v34b = AND v34a, v348(0xffffffffffffffffffffffffffffffffffffffff)
    0x34d: v34d(0x20) = CONST 
    0x350: v350 = ADD v32e(0x4), v34d(0x20)
    0x351: v351 = CALLDATALOAD v350
    0x354: v354 = ADD v32e(0x4), v332
    0x356: v356(0x60) = CONST 
    0x359: v359 = ADD v32e(0x4), v356(0x60)
    0x35a: v35a(0x40) = CONST 
    0x35d: v35d = ADD v32e(0x4), v35a(0x40)
    0x35e: v35e = CALLDATALOAD v35d
    0x35f: v35f(0x100000000) = CONST 
    0x366: v366 = GT v35e, v35f(0x100000000)
    0x367: v367 = ISZERO v366
    0x368: v368(0x370) = CONST 
    0x36b: JUMPI v368(0x370), v367

    Begin block 0x36c
    prev=[0x340], succ=[]
    =================================
    0x36c: v36c(0x0) = CONST 
    0x36f: REVERT v36c(0x0), v36c(0x0)

    Begin block 0x370
    prev=[0x340], succ=[0x37e, 0x382]
    =================================
    0x372: v372 = ADD v32e(0x4), v35e
    0x374: v374(0x20) = CONST 
    0x377: v377 = ADD v372, v374(0x20)
    0x378: v378 = GT v377, v354
    0x379: v379 = ISZERO v378
    0x37a: v37a(0x382) = CONST 
    0x37d: JUMPI v37a(0x382), v379

    Begin block 0x37e
    prev=[0x370], succ=[]
    =================================
    0x37e: v37e(0x0) = CONST 
    0x381: REVERT v37e(0x0), v37e(0x0)

    Begin block 0x382
    prev=[0x370], succ=[0x3a0, 0x3a4]
    =================================
    0x384: v384 = CALLDATALOAD v372
    0x386: v386(0x20) = CONST 
    0x388: v388 = ADD v386(0x20), v372
    0x38b: v38b(0x1) = CONST 
    0x38e: v38e = MUL v384, v38b(0x1)
    0x390: v390 = ADD v388, v38e
    0x391: v391 = GT v390, v354
    0x392: v392(0x100000000) = CONST 
    0x399: v399 = GT v384, v392(0x100000000)
    0x39a: v39a = OR v399, v391
    0x39b: v39b = ISZERO v39a
    0x39c: v39c(0x3a4) = CONST 
    0x39f: JUMPI v39c(0x3a4), v39b

    Begin block 0x3a0
    prev=[0x382], succ=[]
    =================================
    0x3a0: v3a0(0x0) = CONST 
    0x3a3: REVERT v3a0(0x0), v3a0(0x0)

    Begin block 0x3a4
    prev=[0x382], succ=[0x713]
    =================================
    0x3a9: v3a9(0x1f) = CONST 
    0x3ab: v3ab = ADD v3a9(0x1f), v384
    0x3ac: v3ac(0x20) = CONST 
    0x3b0: v3b0 = DIV v3ab, v3ac(0x20)
    0x3b1: v3b1 = MUL v3b0, v3ac(0x20)
    0x3b2: v3b2(0x20) = CONST 
    0x3b4: v3b4 = ADD v3b2(0x20), v3b1
    0x3b5: v3b5(0x40) = CONST 
    0x3b7: v3b7 = MLOAD v3b5(0x40)
    0x3ba: v3ba = ADD v3b7, v3b4
    0x3bb: v3bb(0x40) = CONST 
    0x3bd: MSTORE v3bb(0x40), v3ba
    0x3c5: MSTORE v3b7, v384
    0x3c6: v3c6(0x20) = CONST 
    0x3c8: v3c8 = ADD v3c6(0x20), v3b7
    0x3ce: CALLDATACOPY v3c8, v388, v384
    0x3cf: v3cf(0x0) = CONST 
    0x3d2: v3d2 = ADD v3c8, v384
    0x3d6: MSTORE v3d2, v3cf(0x0)
    0x3db: v3db(0x713) = CONST 
    0x3e4: JUMP v3db(0x713)

    Begin block 0x713
    prev=[0x3a4], succ=[0x721, 0x722]
    =================================
    0x714: v714(0x0) = CONST 
    0x717: v717(0x0) = CONST 
    0x71a: v71a = MLOAD v3b7
    0x71c: v71c = LT v717(0x0), v71a
    0x71d: v71d(0x722) = CONST 
    0x720: JUMPI v71d(0x722), v71c

    Begin block 0x721
    prev=[0x713], succ=[]
    =================================
    0x721: THROW 

    Begin block 0x722
    prev=[0x713], succ=[0x73f, 0x8eda]
    =================================
    0x723: v723 = ADD v717(0x0), v3b7
    0x724: v724(0x20) = CONST 
    0x726: v726 = ADD v724(0x20), v723
    0x727: v727 = MLOAD v726
    0x728: v728(0x1) = CONST 
    0x72a: v72a(0x1) = CONST 
    0x72c: v72c(0xf8) = CONST 
    0x72e: v72e(0x100000000000000000000000000000000000000000000000000000000000000) = SHL v72c(0xf8), v72a(0x1)
    0x72f: v72f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v72e(0x100000000000000000000000000000000000000000000000000000000000000), v728(0x1)
    0x730: v730(0xff00000000000000000000000000000000000000000000000000000000000000) = NOT v72f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x731: v731(0xf8) = CONST 
    0x735: v735 = SHR v731(0xf8), v727
    0x738: v738 = SHL v731(0xf8), v735
    0x739: v739 = AND v738, v730(0xff00000000000000000000000000000000000000000000000000000000000000)
    0x73a: v73a = ISZERO v739
    0x73b: v73b(0x8eda) = CONST 
    0x73e: JUMPI v73b(0x8eda), v73a

    Begin block 0x73f
    prev=[0x722], succ=[0x8f03]
    =================================
    0x73f: v73f(0x8f03) = CONST 
    0x742: v742 = CALLER 
    0x745: v745(0x843) = CONST 
    0x748: CALLPRIVATE v745(0x843), v351, v34b, v742, v73f(0x8f03)

    Begin block 0x8f03
    prev=[0x73f], succ=[0x8dea]
    =================================
    0x8f05: v8f05(0x1) = CONST 
    0x8f0c: JUMP v32b(0x8dea)

    Begin block 0x8dea
    prev=[0x8f03, 0x8eda], succ=[]
    =================================
    0x8dea_0x0: v8dea_0 = PHI v8f05(0x1), v8edc(0x1)
    0x8deb: v8deb(0x40) = CONST 
    0x8dee: v8dee = MLOAD v8deb(0x40)
    0x8df0: v8df0 = ISZERO v8dea_0
    0x8df1: v8df1 = ISZERO v8df0
    0x8df3: MSTORE v8dee, v8df1
    0x8df4: v8df4 = MLOAD v8deb(0x40)
    0x8df8: v8df8 = SUB v8dee, v8df4
    0x8df9: v8df9(0x20) = CONST 
    0x8dfb: v8dfb = ADD v8df9(0x20), v8df8
    0x8dfd: RETURN v8df4, v8dfb

    Begin block 0x8eda
    prev=[0x722], succ=[0x8dea]
    =================================
    0x8edc: v8edc(0x1) = CONST 
    0x8ee3: JUMP v32b(0x8dea)

}

function tokenFallback(address,uint256,bytes)() public {
    Begin block 0x3e5
    prev=[], succ=[0x3ed, 0x3f1]
    =================================
    0x3e6: v3e6 = CALLVALUE 
    0x3e8: v3e8 = ISZERO v3e6
    0x3e9: v3e9(0x3f1) = CONST 
    0x3ec: JUMPI v3e9(0x3f1), v3e8

    Begin block 0x3ed
    prev=[0x3e5], succ=[]
    =================================
    0x3ed: v3ed(0x0) = CONST 
    0x3f0: REVERT v3ed(0x0), v3ed(0x0)

    Begin block 0x3f1
    prev=[0x3e5], succ=[0x404, 0x408]
    =================================
    0x3f3: v3f3(0x8e1d) = CONST 
    0x3f6: v3f6(0x4) = CONST 
    0x3f9: v3f9 = CALLDATASIZE 
    0x3fa: v3fa = SUB v3f9, v3f6(0x4)
    0x3fb: v3fb(0x60) = CONST 
    0x3fe: v3fe = LT v3fa, v3fb(0x60)
    0x3ff: v3ff = ISZERO v3fe
    0x400: v400(0x408) = CONST 
    0x403: JUMPI v400(0x408), v3ff

    Begin block 0x404
    prev=[0x3f1], succ=[]
    =================================
    0x404: v404(0x0) = CONST 
    0x407: REVERT v404(0x0), v404(0x0)

    Begin block 0x408
    prev=[0x3f1], succ=[0x434, 0x438]
    =================================
    0x409: v409(0x1) = CONST 
    0x40b: v40b(0x1) = CONST 
    0x40d: v40d(0xa0) = CONST 
    0x40f: v40f(0x10000000000000000000000000000000000000000) = SHL v40d(0xa0), v40b(0x1)
    0x410: v410(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40f(0x10000000000000000000000000000000000000000), v409(0x1)
    0x412: v412 = CALLDATALOAD v3f6(0x4)
    0x413: v413 = AND v412, v410(0xffffffffffffffffffffffffffffffffffffffff)
    0x415: v415(0x20) = CONST 
    0x418: v418 = ADD v3f6(0x4), v415(0x20)
    0x419: v419 = CALLDATALOAD v418
    0x41c: v41c = ADD v3f6(0x4), v3fa
    0x41e: v41e(0x60) = CONST 
    0x421: v421 = ADD v3f6(0x4), v41e(0x60)
    0x422: v422(0x40) = CONST 
    0x425: v425 = ADD v3f6(0x4), v422(0x40)
    0x426: v426 = CALLDATALOAD v425
    0x427: v427(0x100000000) = CONST 
    0x42e: v42e = GT v426, v427(0x100000000)
    0x42f: v42f = ISZERO v42e
    0x430: v430(0x438) = CONST 
    0x433: JUMPI v430(0x438), v42f

    Begin block 0x434
    prev=[0x408], succ=[]
    =================================
    0x434: v434(0x0) = CONST 
    0x437: REVERT v434(0x0), v434(0x0)

    Begin block 0x438
    prev=[0x408], succ=[0x446, 0x44a]
    =================================
    0x43a: v43a = ADD v3f6(0x4), v426
    0x43c: v43c(0x20) = CONST 
    0x43f: v43f = ADD v43a, v43c(0x20)
    0x440: v440 = GT v43f, v41c
    0x441: v441 = ISZERO v440
    0x442: v442(0x44a) = CONST 
    0x445: JUMPI v442(0x44a), v441

    Begin block 0x446
    prev=[0x438], succ=[]
    =================================
    0x446: v446(0x0) = CONST 
    0x449: REVERT v446(0x0), v446(0x0)

    Begin block 0x44a
    prev=[0x438], succ=[0x468, 0x46c]
    =================================
    0x44c: v44c = CALLDATALOAD v43a
    0x44e: v44e(0x20) = CONST 
    0x450: v450 = ADD v44e(0x20), v43a
    0x453: v453(0x1) = CONST 
    0x456: v456 = MUL v44c, v453(0x1)
    0x458: v458 = ADD v450, v456
    0x459: v459 = GT v458, v41c
    0x45a: v45a(0x100000000) = CONST 
    0x461: v461 = GT v44c, v45a(0x100000000)
    0x462: v462 = OR v461, v459
    0x463: v463 = ISZERO v462
    0x464: v464(0x46c) = CONST 
    0x467: JUMPI v464(0x46c), v463

    Begin block 0x468
    prev=[0x44a], succ=[]
    =================================
    0x468: v468(0x0) = CONST 
    0x46b: REVERT v468(0x0), v468(0x0)

    Begin block 0x46c
    prev=[0x44a], succ=[0x749]
    =================================
    0x471: v471(0x1f) = CONST 
    0x473: v473 = ADD v471(0x1f), v44c
    0x474: v474(0x20) = CONST 
    0x478: v478 = DIV v473, v474(0x20)
    0x479: v479 = MUL v478, v474(0x20)
    0x47a: v47a(0x20) = CONST 
    0x47c: v47c = ADD v47a(0x20), v479
    0x47d: v47d(0x40) = CONST 
    0x47f: v47f = MLOAD v47d(0x40)
    0x482: v482 = ADD v47f, v47c
    0x483: v483(0x40) = CONST 
    0x485: MSTORE v483(0x40), v482
    0x48d: MSTORE v47f, v44c
    0x48e: v48e(0x20) = CONST 
    0x490: v490 = ADD v48e(0x20), v47f
    0x496: CALLDATACOPY v490, v450, v44c
    0x497: v497(0x0) = CONST 
    0x49a: v49a = ADD v490, v44c
    0x49e: MSTORE v49a, v497(0x0)
    0x4a3: v4a3(0x749) = CONST 
    0x4ac: JUMP v4a3(0x749)

    Begin block 0x749
    prev=[0x46c], succ=[0x8e1d]
    =================================
    0x74d: JUMP v3f3(0x8e1d)

    Begin block 0x8e1d
    prev=[0x749], succ=[]
    =================================
    0x8e1e: STOP 

}

function allowance(address,address)() public {
    Begin block 0x4ad
    prev=[], succ=[0x4b5, 0x4b9]
    =================================
    0x4ae: v4ae = CALLVALUE 
    0x4b0: v4b0 = ISZERO v4ae
    0x4b1: v4b1(0x4b9) = CONST 
    0x4b4: JUMPI v4b1(0x4b9), v4b0

    Begin block 0x4b5
    prev=[0x4ad], succ=[]
    =================================
    0x4b5: v4b5(0x0) = CONST 
    0x4b8: REVERT v4b5(0x0), v4b5(0x0)

    Begin block 0x4b9
    prev=[0x4ad], succ=[0x4cc, 0x4d0]
    =================================
    0x4bb: v4bb(0x8e3e) = CONST 
    0x4be: v4be(0x4) = CONST 
    0x4c1: v4c1 = CALLDATASIZE 
    0x4c2: v4c2 = SUB v4c1, v4be(0x4)
    0x4c3: v4c3(0x40) = CONST 
    0x4c6: v4c6 = LT v4c2, v4c3(0x40)
    0x4c7: v4c7 = ISZERO v4c6
    0x4c8: v4c8(0x4d0) = CONST 
    0x4cb: JUMPI v4c8(0x4d0), v4c7

    Begin block 0x4cc
    prev=[0x4b9], succ=[]
    =================================
    0x4cc: v4cc(0x0) = CONST 
    0x4cf: REVERT v4cc(0x0), v4cc(0x0)

    Begin block 0x4d0
    prev=[0x4b9], succ=[0x74e]
    =================================
    0x4d2: v4d2(0x1) = CONST 
    0x4d4: v4d4(0x1) = CONST 
    0x4d6: v4d6(0xa0) = CONST 
    0x4d8: v4d8(0x10000000000000000000000000000000000000000) = SHL v4d6(0xa0), v4d4(0x1)
    0x4d9: v4d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d8(0x10000000000000000000000000000000000000000), v4d2(0x1)
    0x4db: v4db = CALLDATALOAD v4be(0x4)
    0x4dd: v4dd = AND v4d9(0xffffffffffffffffffffffffffffffffffffffff), v4db
    0x4df: v4df(0x20) = CONST 
    0x4e1: v4e1 = ADD v4df(0x20), v4be(0x4)
    0x4e2: v4e2 = CALLDATALOAD v4e1
    0x4e3: v4e3 = AND v4e2, v4d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e4: v4e4(0x74e) = CONST 
    0x4e7: JUMP v4e4(0x74e)

    Begin block 0x74e
    prev=[0x4d0], succ=[0x8e3e]
    =================================
    0x74f: v74f(0x2) = CONST 
    0x751: v751(0x20) = CONST 
    0x755: MSTORE v751(0x20), v74f(0x2)
    0x756: v756(0x0) = CONST 
    0x75a: MSTORE v756(0x0), v4dd
    0x75b: v75b(0x40) = CONST 
    0x75f: v75f = SHA3 v756(0x0), v75b(0x40)
    0x762: MSTORE v751(0x20), v75f
    0x765: MSTORE v756(0x0), v4e3
    0x767: v767 = SHA3 v756(0x0), v75b(0x40)
    0x768: v768 = SLOAD v767
    0x76a: JUMP v4bb(0x8e3e)

    Begin block 0x8e3e
    prev=[0x74e], succ=[]
    =================================
    0x8e3f: v8e3f(0x40) = CONST 
    0x8e42: v8e42 = MLOAD v8e3f(0x40)
    0x8e45: MSTORE v8e42, v768
    0x8e46: v8e46 = MLOAD v8e3f(0x40)
    0x8e4a: v8e4a = SUB v8e42, v8e46
    0x8e4b: v8e4b(0x20) = CONST 
    0x8e4d: v8e4d = ADD v8e4b(0x20), v8e4a
    0x8e4f: RETURN v8e46, v8e4d

}

function transferOwnership(address)() public {
    Begin block 0x4e8
    prev=[], succ=[0x4f0, 0x4f4]
    =================================
    0x4e9: v4e9 = CALLVALUE 
    0x4eb: v4eb = ISZERO v4e9
    0x4ec: v4ec(0x4f4) = CONST 
    0x4ef: JUMPI v4ec(0x4f4), v4eb

    Begin block 0x4f0
    prev=[0x4e8], succ=[]
    =================================
    0x4f0: v4f0(0x0) = CONST 
    0x4f3: REVERT v4f0(0x0), v4f0(0x0)

    Begin block 0x4f4
    prev=[0x4e8], succ=[0x507, 0x50b]
    =================================
    0x4f6: v4f6(0x8e6f) = CONST 
    0x4f9: v4f9(0x4) = CONST 
    0x4fc: v4fc = CALLDATASIZE 
    0x4fd: v4fd = SUB v4fc, v4f9(0x4)
    0x4fe: v4fe(0x20) = CONST 
    0x501: v501 = LT v4fd, v4fe(0x20)
    0x502: v502 = ISZERO v501
    0x503: v503(0x50b) = CONST 
    0x506: JUMPI v503(0x50b), v502

    Begin block 0x507
    prev=[0x4f4], succ=[]
    =================================
    0x507: v507(0x0) = CONST 
    0x50a: REVERT v507(0x0), v507(0x0)

    Begin block 0x50b
    prev=[0x4f4], succ=[0x76b]
    =================================
    0x50d: v50d = CALLDATALOAD v4f9(0x4)
    0x50e: v50e(0x1) = CONST 
    0x510: v510(0x1) = CONST 
    0x512: v512(0xa0) = CONST 
    0x514: v514(0x10000000000000000000000000000000000000000) = SHL v512(0xa0), v510(0x1)
    0x515: v515(0xffffffffffffffffffffffffffffffffffffffff) = SUB v514(0x10000000000000000000000000000000000000000), v50e(0x1)
    0x516: v516 = AND v515(0xffffffffffffffffffffffffffffffffffffffff), v50d
    0x517: v517(0x76b) = CONST 
    0x51a: JUMP v517(0x76b)

    Begin block 0x76b
    prev=[0x50b], succ=[0x77e, 0x782]
    =================================
    0x76c: v76c(0x0) = CONST 
    0x76e: v76e = SLOAD v76c(0x0)
    0x76f: v76f(0x1) = CONST 
    0x771: v771(0x1) = CONST 
    0x773: v773(0xa0) = CONST 
    0x775: v775(0x10000000000000000000000000000000000000000) = SHL v773(0xa0), v771(0x1)
    0x776: v776(0xffffffffffffffffffffffffffffffffffffffff) = SUB v775(0x10000000000000000000000000000000000000000), v76f(0x1)
    0x777: v777 = AND v776(0xffffffffffffffffffffffffffffffffffffffff), v76e
    0x778: v778 = CALLER 
    0x779: v779 = EQ v778, v777
    0x77a: v77a(0x782) = CONST 
    0x77d: JUMPI v77a(0x782), v779

    Begin block 0x77e
    prev=[0x76b], succ=[]
    =================================
    0x77e: v77e(0x0) = CONST 
    0x781: REVERT v77e(0x0), v77e(0x0)

    Begin block 0x782
    prev=[0x76b], succ=[0x8e6f]
    =================================
    0x783: v783(0x0) = CONST 
    0x786: v786 = SLOAD v783(0x0)
    0x787: v787(0x1) = CONST 
    0x789: v789(0x1) = CONST 
    0x78b: v78b(0xa0) = CONST 
    0x78d: v78d(0x10000000000000000000000000000000000000000) = SHL v78b(0xa0), v789(0x1)
    0x78e: v78e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78d(0x10000000000000000000000000000000000000000), v787(0x1)
    0x78f: v78f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v78e(0xffffffffffffffffffffffffffffffffffffffff)
    0x790: v790 = AND v78f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v786
    0x791: v791(0x1) = CONST 
    0x793: v793(0x1) = CONST 
    0x795: v795(0xa0) = CONST 
    0x797: v797(0x10000000000000000000000000000000000000000) = SHL v795(0xa0), v793(0x1)
    0x798: v798(0xffffffffffffffffffffffffffffffffffffffff) = SUB v797(0x10000000000000000000000000000000000000000), v791(0x1)
    0x79c: v79c = AND v798(0xffffffffffffffffffffffffffffffffffffffff), v516
    0x7a0: v7a0 = OR v79c, v790
    0x7a2: SSTORE v783(0x0), v7a0
    0x7a3: JUMP v4f6(0x8e6f)

    Begin block 0x8e6f
    prev=[0x782], succ=[]
    =================================
    0x8e70: STOP 

}

function transferToken(address,address,uint256)() public {
    Begin block 0x51b
    prev=[], succ=[0x523, 0x527]
    =================================
    0x51c: v51c = CALLVALUE 
    0x51e: v51e = ISZERO v51c
    0x51f: v51f(0x527) = CONST 
    0x522: JUMPI v51f(0x527), v51e

    Begin block 0x523
    prev=[0x51b], succ=[]
    =================================
    0x523: v523(0x0) = CONST 
    0x526: REVERT v523(0x0), v523(0x0)

    Begin block 0x527
    prev=[0x51b], succ=[0x53a, 0x53e]
    =================================
    0x529: v529(0x8e90) = CONST 
    0x52c: v52c(0x4) = CONST 
    0x52f: v52f = CALLDATASIZE 
    0x530: v530 = SUB v52f, v52c(0x4)
    0x531: v531(0x60) = CONST 
    0x534: v534 = LT v530, v531(0x60)
    0x535: v535 = ISZERO v534
    0x536: v536(0x53e) = CONST 
    0x539: JUMPI v536(0x53e), v535

    Begin block 0x53a
    prev=[0x527], succ=[]
    =================================
    0x53a: v53a(0x0) = CONST 
    0x53d: REVERT v53a(0x0), v53a(0x0)

    Begin block 0x53e
    prev=[0x527], succ=[0x8e90]
    =================================
    0x540: v540(0x1) = CONST 
    0x542: v542(0x1) = CONST 
    0x544: v544(0xa0) = CONST 
    0x546: v546(0x10000000000000000000000000000000000000000) = SHL v544(0xa0), v542(0x1)
    0x547: v547(0xffffffffffffffffffffffffffffffffffffffff) = SUB v546(0x10000000000000000000000000000000000000000), v540(0x1)
    0x549: v549 = CALLDATALOAD v52c(0x4)
    0x54b: v54b = AND v547(0xffffffffffffffffffffffffffffffffffffffff), v549
    0x54d: v54d(0x20) = CONST 
    0x550: v550 = ADD v52c(0x4), v54d(0x20)
    0x551: v551 = CALLDATALOAD v550
    0x554: v554 = AND v547(0xffffffffffffffffffffffffffffffffffffffff), v551
    0x556: v556(0x40) = CONST 
    0x558: v558 = ADD v556(0x40), v52c(0x4)
    0x559: v559 = CALLDATALOAD v558
    0x55a: v55a(0x7a4) = CONST 
    0x55d: CALLPRIVATE v55a(0x7a4), v559, v554, v54b, v529(0x8e90)

    Begin block 0x8e90
    prev=[0x53e], succ=[]
    =================================
    0x8e91: STOP 

}

function fallback()() public {
    Begin block 0x6514
    prev=[], succ=[]
    =================================
    0x6515: STOP 

}

function 0x664(v664arg0) private {
    Begin block 0x664
    prev=[], succ=[0x677, 0x67b]
    =================================
    0x665: v665(0x0) = CONST 
    0x667: v667 = SLOAD v665(0x0)
    0x668: v668(0x1) = CONST 
    0x66a: v66a(0x1) = CONST 
    0x66c: v66c(0xa0) = CONST 
    0x66e: v66e(0x10000000000000000000000000000000000000000) = SHL v66c(0xa0), v66a(0x1)
    0x66f: v66f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v66e(0x10000000000000000000000000000000000000000), v668(0x1)
    0x670: v670 = AND v66f(0xffffffffffffffffffffffffffffffffffffffff), v667
    0x671: v671 = CALLER 
    0x672: v672 = EQ v671, v670
    0x673: v673(0x67b) = CONST 
    0x676: JUMPI v673(0x67b), v672

    Begin block 0x677
    prev=[0x664], succ=[]
    =================================
    0x677: v677(0x0) = CONST 
    0x67a: REVERT v677(0x0), v677(0x0)

    Begin block 0x67b
    prev=[0x664], succ=[0x6ad, 0x6b6]
    =================================
    0x67c: v67c(0x0) = CONST 
    0x67f: v67f = SLOAD v67c(0x0)
    0x680: v680(0x40) = CONST 
    0x682: v682 = MLOAD v680(0x40)
    0x683: v683(0x1) = CONST 
    0x685: v685(0x1) = CONST 
    0x687: v687(0xa0) = CONST 
    0x689: v689(0x10000000000000000000000000000000000000000) = SHL v687(0xa0), v685(0x1)
    0x68a: v68a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v689(0x10000000000000000000000000000000000000000), v683(0x1)
    0x68d: v68d = AND v67f, v68a(0xffffffffffffffffffffffffffffffffffffffff)
    0x68f: v68f = ADDRESS 
    0x690: v690 = BALANCE v68f
    0x692: v692 = ISZERO v690
    0x693: v693(0x8fc) = CONST 
    0x696: v696 = MUL v693(0x8fc), v692
    0x6a0: v6a0 = CALL v696, v68d, v690, v682, v67c(0x0), v682, v67c(0x0)
    0x6a6: v6a6 = ISZERO v6a0
    0x6a8: v6a8 = ISZERO v6a6
    0x6a9: v6a9(0x6b6) = CONST 
    0x6ac: JUMPI v6a9(0x6b6), v6a8

    Begin block 0x6ad
    prev=[0x67b], succ=[]
    =================================
    0x6ad: v6ad = RETURNDATASIZE 
    0x6ae: v6ae(0x0) = CONST 
    0x6b1: RETURNDATACOPY v6ae(0x0), v6ae(0x0), v6ad
    0x6b2: v6b2 = RETURNDATASIZE 
    0x6b3: v6b3(0x0) = CONST 
    0x6b5: REVERT v6b3(0x0), v6b2

    Begin block 0x6b6
    prev=[0x67b], succ=[]
    =================================
    0x6b8: RETURNPRIVATE v664arg0

}

function 0x7a4(v7a4arg0, v7a4arg1, v7a4arg2, v7a4arg3) private {
    Begin block 0x7a4
    prev=[], succ=[0x7b7, 0x7bb]
    =================================
    0x7a5: v7a5(0x0) = CONST 
    0x7a7: v7a7 = SLOAD v7a5(0x0)
    0x7a8: v7a8(0x1) = CONST 
    0x7aa: v7aa(0x1) = CONST 
    0x7ac: v7ac(0xa0) = CONST 
    0x7ae: v7ae(0x10000000000000000000000000000000000000000) = SHL v7ac(0xa0), v7aa(0x1)
    0x7af: v7af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ae(0x10000000000000000000000000000000000000000), v7a8(0x1)
    0x7b0: v7b0 = AND v7af(0xffffffffffffffffffffffffffffffffffffffff), v7a7
    0x7b1: v7b1 = CALLER 
    0x7b2: v7b2 = EQ v7b1, v7b0
    0x7b3: v7b3(0x7bb) = CONST 
    0x7b6: JUMPI v7b3(0x7bb), v7b2

    Begin block 0x7b7
    prev=[0x7a4], succ=[]
    =================================
    0x7b7: v7b7(0x0) = CONST 
    0x7ba: REVERT v7b7(0x0), v7b7(0x0)

    Begin block 0x7bb
    prev=[0x7a4], succ=[0x80d, 0x811]
    =================================
    0x7bc: v7bc(0x40) = CONST 
    0x7bf: v7bf = MLOAD v7bc(0x40)
    0x7c0: v7c0(0x1) = CONST 
    0x7c2: v7c2(0xe0) = CONST 
    0x7c4: v7c4(0x100000000000000000000000000000000000000000000000000000000) = SHL v7c2(0xe0), v7c0(0x1)
    0x7c5: v7c5(0xa9059cbb) = CONST 
    0x7ca: v7ca(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v7c5(0xa9059cbb), v7c4(0x100000000000000000000000000000000000000000000000000000000)
    0x7cc: MSTORE v7bf, v7ca(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x7cd: v7cd(0x1) = CONST 
    0x7cf: v7cf(0x1) = CONST 
    0x7d1: v7d1(0xa0) = CONST 
    0x7d3: v7d3(0x10000000000000000000000000000000000000000) = SHL v7d1(0xa0), v7cf(0x1)
    0x7d4: v7d4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d3(0x10000000000000000000000000000000000000000), v7cd(0x1)
    0x7d7: v7d7 = AND v7d4(0xffffffffffffffffffffffffffffffffffffffff), v7a4arg1
    0x7d8: v7d8(0x4) = CONST 
    0x7db: v7db = ADD v7bf, v7d8(0x4)
    0x7dc: MSTORE v7db, v7d7
    0x7dd: v7dd(0x24) = CONST 
    0x7e0: v7e0 = ADD v7bf, v7dd(0x24)
    0x7e3: MSTORE v7e0, v7a4arg0
    0x7e5: v7e5 = MLOAD v7bc(0x40)
    0x7e9: v7e9 = AND v7a4arg2, v7d4(0xffffffffffffffffffffffffffffffffffffffff)
    0x7eb: v7eb(0xa9059cbb) = CONST 
    0x7f1: v7f1(0x44) = CONST 
    0x7f5: v7f5 = ADD v7bf, v7f1(0x44)
    0x7f7: v7f7(0x20) = CONST 
    0x7fe: v7fe = SUB v7bf, v7e5
    0x7ff: v7ff = ADD v7fe, v7f1(0x44)
    0x801: v801(0x0) = CONST 
    0x805: v805 = EXTCODESIZE v7e9
    0x806: v806 = ISZERO v805
    0x808: v808 = ISZERO v806
    0x809: v809(0x811) = CONST 
    0x80c: JUMPI v809(0x811), v808

    Begin block 0x80d
    prev=[0x7bb], succ=[]
    =================================
    0x80d: v80d(0x0) = CONST 
    0x810: REVERT v80d(0x0), v80d(0x0)

    Begin block 0x811
    prev=[0x7bb], succ=[0x81c, 0x825]
    =================================
    0x813: v813 = GAS 
    0x814: v814 = CALL v813, v7e9, v801(0x0), v7e5, v7ff, v7e5, v7f7(0x20)
    0x815: v815 = ISZERO v814
    0x817: v817 = ISZERO v815
    0x818: v818(0x825) = CONST 
    0x81b: JUMPI v818(0x825), v817

    Begin block 0x81c
    prev=[0x811], succ=[]
    =================================
    0x81c: v81c = RETURNDATASIZE 
    0x81d: v81d(0x0) = CONST 
    0x820: RETURNDATACOPY v81d(0x0), v81d(0x0), v81c
    0x821: v821 = RETURNDATASIZE 
    0x822: v822(0x0) = CONST 
    0x824: REVERT v822(0x0), v821

    Begin block 0x825
    prev=[0x811], succ=[0x837, 0x83b]
    =================================
    0x82a: v82a(0x40) = CONST 
    0x82c: v82c = MLOAD v82a(0x40)
    0x82d: v82d = RETURNDATASIZE 
    0x82e: v82e(0x20) = CONST 
    0x831: v831 = LT v82d, v82e(0x20)
    0x832: v832 = ISZERO v831
    0x833: v833(0x83b) = CONST 
    0x836: JUMPI v833(0x83b), v832

    Begin block 0x837
    prev=[0x825], succ=[]
    =================================
    0x837: v837(0x0) = CONST 
    0x83a: REVERT v837(0x0), v837(0x0)

    Begin block 0x83b
    prev=[0x825], succ=[]
    =================================
    0x842: RETURNPRIVATE v7a4arg3

}

function 0x843(v843arg0, v843arg1, v843arg2, v843arg3) private {
    Begin block 0x843
    prev=[], succ=[0x852, 0x856]
    =================================
    0x844: v844(0x1) = CONST 
    0x846: v846(0x1) = CONST 
    0x848: v848(0xa0) = CONST 
    0x84a: v84a(0x10000000000000000000000000000000000000000) = SHL v848(0xa0), v846(0x1)
    0x84b: v84b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v84a(0x10000000000000000000000000000000000000000), v844(0x1)
    0x84d: v84d = AND v843arg1, v84b(0xffffffffffffffffffffffffffffffffffffffff)
    0x84e: v84e(0x856) = CONST 
    0x851: JUMPI v84e(0x856), v84d

    Begin block 0x852
    prev=[0x843], succ=[]
    =================================
    0x852: v852(0x0) = CONST 
    0x855: REVERT v852(0x0), v852(0x0)

    Begin block 0x856
    prev=[0x843], succ=[0x877, 0x87b]
    =================================
    0x857: v857(0x1) = CONST 
    0x859: v859(0x1) = CONST 
    0x85b: v85b(0xa0) = CONST 
    0x85d: v85d(0x10000000000000000000000000000000000000000) = SHL v85b(0xa0), v859(0x1)
    0x85e: v85e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v85d(0x10000000000000000000000000000000000000000), v857(0x1)
    0x860: v860 = AND v843arg2, v85e(0xffffffffffffffffffffffffffffffffffffffff)
    0x861: v861(0x0) = CONST 
    0x865: MSTORE v861(0x0), v860
    0x866: v866(0x1) = CONST 
    0x868: v868(0x20) = CONST 
    0x86a: MSTORE v868(0x20), v866(0x1)
    0x86b: v86b(0x40) = CONST 
    0x86e: v86e = SHA3 v861(0x0), v86b(0x40)
    0x86f: v86f = SLOAD v86e
    0x871: v871 = GT v843arg0, v86f
    0x872: v872 = ISZERO v871
    0x873: v873(0x87b) = CONST 
    0x876: JUMPI v873(0x87b), v872

    Begin block 0x877
    prev=[0x856], succ=[]
    =================================
    0x877: v877(0x0) = CONST 
    0x87a: REVERT v877(0x0), v877(0x0)

    Begin block 0x87b
    prev=[0x856], succ=[0x89d, 0x8a1]
    =================================
    0x87c: v87c(0x1) = CONST 
    0x87e: v87e(0x1) = CONST 
    0x880: v880(0xa0) = CONST 
    0x882: v882(0x10000000000000000000000000000000000000000) = SHL v880(0xa0), v87e(0x1)
    0x883: v883(0xffffffffffffffffffffffffffffffffffffffff) = SUB v882(0x10000000000000000000000000000000000000000), v87c(0x1)
    0x885: v885 = AND v843arg1, v883(0xffffffffffffffffffffffffffffffffffffffff)
    0x886: v886(0x0) = CONST 
    0x88a: MSTORE v886(0x0), v885
    0x88b: v88b(0x1) = CONST 
    0x88d: v88d(0x20) = CONST 
    0x88f: MSTORE v88d(0x20), v88b(0x1)
    0x890: v890(0x40) = CONST 
    0x893: v893 = SHA3 v886(0x0), v890(0x40)
    0x894: v894 = SLOAD v893
    0x897: v897 = ADD v894, v843arg0
    0x898: v898 = GT v897, v894
    0x899: v899(0x8a1) = CONST 
    0x89c: JUMPI v899(0x8a1), v898

    Begin block 0x89d
    prev=[0x87b], succ=[]
    =================================
    0x89d: v89d(0x0) = CONST 
    0x8a0: REVERT v89d(0x0), v89d(0x0)

    Begin block 0x8a1
    prev=[0x87b], succ=[0x8d7]
    =================================
    0x8a2: v8a2(0x1) = CONST 
    0x8a4: v8a4(0x1) = CONST 
    0x8a6: v8a6(0xa0) = CONST 
    0x8a8: v8a8(0x10000000000000000000000000000000000000000) = SHL v8a6(0xa0), v8a4(0x1)
    0x8a9: v8a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8a8(0x10000000000000000000000000000000000000000), v8a2(0x1)
    0x8ac: v8ac = AND v843arg2, v8a9(0xffffffffffffffffffffffffffffffffffffffff)
    0x8ad: v8ad(0x0) = CONST 
    0x8b1: MSTORE v8ad(0x0), v8ac
    0x8b2: v8b2(0x1) = CONST 
    0x8b4: v8b4(0x20) = CONST 
    0x8b6: MSTORE v8b4(0x20), v8b2(0x1)
    0x8b7: v8b7(0x40) = CONST 
    0x8bb: v8bb = SHA3 v8ad(0x0), v8b7(0x40)
    0x8bd: v8bd = SLOAD v8bb
    0x8c0: v8c0 = SUB v8bd, v843arg0
    0x8c2: SSTORE v8bb, v8c0
    0x8c5: v8c5 = AND v843arg1, v8a9(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c7: MSTORE v8ad(0x0), v8c5
    0x8c8: v8c8 = SHA3 v8ad(0x0), v8b7(0x40)
    0x8ca: v8ca = SLOAD v8c8
    0x8cc: v8cc = ADD v843arg0, v8ca
    0x8ce: SSTORE v8c8, v8cc
    0x8cf: v8cf(0x8d7) = CONST 
    0x8d3: v8d3(0x99e) = CONST 
    0x8d6: v8d6_0 = CALLPRIVATE v8d3(0x99e), v843arg1, v8cf(0x8d7)

    Begin block 0x8d7
    prev=[0x8a1], succ=[0x8dd, 0x94e]
    =================================
    0x8d8: v8d8 = ISZERO v8d6_0
    0x8d9: v8d9(0x94e) = CONST 
    0x8dc: JUMPI v8d9(0x94e), v8d8

    Begin block 0x8dd
    prev=[0x8d7], succ=[0x930, 0x934]
    =================================
    0x8dd: v8dd(0x40) = CONST 
    0x8e0: v8e0 = MLOAD v8dd(0x40)
    0x8e1: v8e1(0x1) = CONST 
    0x8e3: v8e3(0xe2) = CONST 
    0x8e5: v8e5(0x400000000000000000000000000000000000000000000000000000000) = SHL v8e3(0xe2), v8e1(0x1)
    0x8e6: v8e6(0x20e5f325) = CONST 
    0x8eb: v8eb(0x8397cc9400000000000000000000000000000000000000000000000000000000) = MUL v8e6(0x20e5f325), v8e5(0x400000000000000000000000000000000000000000000000000000000)
    0x8ed: MSTORE v8e0, v8eb(0x8397cc9400000000000000000000000000000000000000000000000000000000)
    0x8ee: v8ee = CALLER 
    0x8ef: v8ef(0x4) = CONST 
    0x8f2: v8f2 = ADD v8e0, v8ef(0x4)
    0x8f3: MSTORE v8f2, v8ee
    0x8f4: v8f4(0x24) = CONST 
    0x8f7: v8f7 = ADD v8e0, v8f4(0x24)
    0x8fa: MSTORE v8f7, v843arg0
    0x8fb: v8fb(0x0) = CONST 
    0x8fd: v8fd(0x44) = CONST 
    0x900: v900 = ADD v8e0, v8fd(0x44)
    0x903: MSTORE v900, v8fb(0x0)
    0x905: v905 = MLOAD v8dd(0x40)
    0x908: v908(0x1) = CONST 
    0x90a: v90a(0x1) = CONST 
    0x90c: v90c(0xa0) = CONST 
    0x90e: v90e(0x10000000000000000000000000000000000000000) = SHL v90c(0xa0), v90a(0x1)
    0x90f: v90f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v90e(0x10000000000000000000000000000000000000000), v908(0x1)
    0x911: v911 = AND v843arg1, v90f(0xffffffffffffffffffffffffffffffffffffffff)
    0x913: v913(0x8397cc94) = CONST 
    0x919: v919(0x64) = CONST 
    0x91d: v91d = ADD v8e0, v919(0x64)
    0x922: v922 = SUB v8e0, v905
    0x923: v923 = ADD v922, v919(0x64)
    0x928: v928 = EXTCODESIZE v911
    0x929: v929 = ISZERO v928
    0x92b: v92b = ISZERO v929
    0x92c: v92c(0x934) = CONST 
    0x92f: JUMPI v92c(0x934), v92b

    Begin block 0x930
    prev=[0x8dd], succ=[]
    =================================
    0x930: v930(0x0) = CONST 
    0x933: REVERT v930(0x0), v930(0x0)

    Begin block 0x934
    prev=[0x8dd], succ=[0x93f, 0x948]
    =================================
    0x936: v936 = GAS 
    0x937: v937 = CALL v936, v911, v8fb(0x0), v905, v923, v905, v8fb(0x0)
    0x938: v938 = ISZERO v937
    0x93a: v93a = ISZERO v938
    0x93b: v93b(0x948) = CONST 
    0x93e: JUMPI v93b(0x948), v93a

    Begin block 0x93f
    prev=[0x934], succ=[]
    =================================
    0x93f: v93f = RETURNDATASIZE 
    0x940: v940(0x0) = CONST 
    0x943: RETURNDATACOPY v940(0x0), v940(0x0), v93f
    0x944: v944 = RETURNDATASIZE 
    0x945: v945(0x0) = CONST 
    0x947: REVERT v945(0x0), v944

    Begin block 0x948
    prev=[0x934], succ=[0x94e]
    =================================
    0x285a: v285a(0x94e) = CONST 
    0x287a: JUMP v285a(0x94e)

    Begin block 0x94e
    prev=[0x8d7, 0x948], succ=[]
    =================================
    0x950: v950(0x1) = CONST 
    0x952: v952(0x1) = CONST 
    0x954: v954(0xa0) = CONST 
    0x956: v956(0x10000000000000000000000000000000000000000) = SHL v954(0xa0), v952(0x1)
    0x957: v957(0xffffffffffffffffffffffffffffffffffffffff) = SUB v956(0x10000000000000000000000000000000000000000), v950(0x1)
    0x958: v958 = AND v957(0xffffffffffffffffffffffffffffffffffffffff), v843arg1
    0x95a: v95a(0x1) = CONST 
    0x95c: v95c(0x1) = CONST 
    0x95e: v95e(0xa0) = CONST 
    0x960: v960(0x10000000000000000000000000000000000000000) = SHL v95e(0xa0), v95c(0x1)
    0x961: v961(0xffffffffffffffffffffffffffffffffffffffff) = SUB v960(0x10000000000000000000000000000000000000000), v95a(0x1)
    0x962: v962 = AND v961(0xffffffffffffffffffffffffffffffffffffffff), v843arg2
    0x963: v963(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x985: v985(0x40) = CONST 
    0x987: v987 = MLOAD v985(0x40)
    0x98b: MSTORE v987, v843arg0
    0x98c: v98c(0x20) = CONST 
    0x98e: v98e = ADD v98c(0x20), v987
    0x992: v992(0x40) = CONST 
    0x994: v994 = MLOAD v992(0x40)
    0x997: v997 = SUB v98e, v994
    0x999: LOG3 v994, v997, v963(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v962, v958
    0x99d: RETURNPRIVATE v843arg3

}

function 0x99e(v99earg0, v99earg1) private {
    Begin block 0x99e
    prev=[], succ=[0x9cd, 0x8f2c]
    =================================
    0x99f: v99f(0x0) = CONST 
    0x9a2: v9a2 = EXTCODEHASH v99earg0
    0x9a3: v9a3(0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470) = CONST 
    0x9c5: v9c5 = EQ v9a2, v9a3(0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470)
    0x9c7: v9c7 = ISZERO v9c5
    0x9c9: v9c9(0x8f2c) = CONST 
    0x9cc: JUMPI v9c9(0x8f2c), v9c5

    Begin block 0x9cd
    prev=[0x99e], succ=[0x8f52]
    =================================
    0x9cf: v9cf = ISZERO v9a2
    0x9d0: v9d0 = ISZERO v9cf
    0x325a: v325a(0x8f52) = CONST 
    0x327a: JUMP v325a(0x8f52)

    Begin block 0x8f52
    prev=[0x9cd], succ=[]
    =================================
    0x8f58: RETURNPRIVATE v99earg1, v9d0

    Begin block 0x8f2c
    prev=[0x99e], succ=[]
    =================================
    0x8f32: RETURNPRIVATE v99earg1, v9c7

}

function name()() public {
    Begin block 0xea
    prev=[], succ=[0xf2, 0xf6]
    =================================
    0xeb: veb = CALLVALUE 
    0xed: ved = ISZERO veb
    0xee: vee(0xf6) = CONST 
    0xf1: JUMPI vee(0xf6), ved

    Begin block 0xf2
    prev=[0xea], succ=[]
    =================================
    0xf2: vf2(0x0) = CONST 
    0xf5: REVERT vf2(0x0), vf2(0x0)

    Begin block 0xf6
    prev=[0xea], succ=[0x55e]
    =================================
    0xf8: vf8(0x6598) = CONST 
    0xfb: vfb(0x55e) = CONST 
    0xfe: JUMP vfb(0x55e)

    Begin block 0x55e
    prev=[0xf6], succ=[0x6598]
    =================================
    0x55f: v55f(0x40) = CONST 
    0x561: v561 = MLOAD v55f(0x40)
    0x563: v563(0x60) = CONST 
    0x565: v565 = ADD v563(0x60), v561
    0x566: v566(0x40) = CONST 
    0x568: MSTORE v566(0x40), v565
    0x56a: v56a(0x23) = CONST 
    0x56d: MSTORE v561, v56a(0x23)
    0x56e: v56e(0x20) = CONST 
    0x570: v570 = ADD v56e(0x20), v561
    0x571: v571(0x9d9) = CONST 
    0x574: v574(0x23) = CONST 
    0x577: CODECOPY v570, v571(0x9d9), v574(0x23)
    0x579: JUMP vf8(0x6598)

    Begin block 0x6598
    prev=[0x55e], succ=[0x1210xea]
    =================================
    0x6599: v6599(0x40) = CONST 
    0x659c: v659c = MLOAD v6599(0x40)
    0x659d: v659d(0x20) = CONST 
    0x65a1: MSTORE v659c, v659d(0x20)
    0x65a3: v65a3 = MLOAD v561
    0x65a6: v65a6 = ADD v659c, v659d(0x20)
    0x65a7: MSTORE v65a6, v65a3
    0x65a9: v65a9 = MLOAD v561
    0x65b0: v65b0 = ADD v659c, v6599(0x40)
    0x65b3: v65b3 = ADD v561, v659d(0x20)
    0x65b8: v65b8(0x0) = CONST 
    0x78f3: v78f3(0x121) = CONST 
    0x7913: JUMP v78f3(0x121)

    Begin block 0x1210xea
    prev=[0x6598, 0x12a0xea], succ=[0x12a0xea, 0x1390xea]
    =================================
    0x1210xea_0x0: v121ea_0 = PHI v65b8(0x0), vea134
    0x1240xea: vea124 = LT v121ea_0, v65a9
    0x1250xea: vea125 = ISZERO vea124
    0x1260xea: vea126(0x139) = CONST 
    0x1290xea: JUMPI vea126(0x139), vea125

    Begin block 0x12a0xea
    prev=[0x1210xea], succ=[0x1210xea]
    =================================
    0x12a0xea_0x0: v12aea_0 = PHI v65b8(0x0), vea134
    0x12c0xea: vea12c = ADD v12aea_0, v65b3
    0x12d0xea: vea12d = MLOAD vea12c
    0x1300xea: vea130 = ADD v12aea_0, v65b0
    0x1310xea: MSTORE vea130, vea12d
    0x1320xea: vea132(0x20) = CONST 
    0x1340xea: vea134 = ADD vea132(0x20), v12aea_0
    0x1350xea: vea135(0x121) = CONST 
    0x1380xea: JUMP vea135(0x121)

    Begin block 0x1390xea
    prev=[0x1210xea], succ=[0x1660xea, 0x14d0xea]
    =================================
    0x1420xea: vea142 = ADD v65a9, v65b0
    0x1440xea: vea144(0x1f) = CONST 
    0x1460xea: vea146 = AND vea144(0x1f), v65a9
    0x1480xea: vea148 = ISZERO vea146
    0x1490xea: vea149(0x166) = CONST 
    0x14c0xea: JUMPI vea149(0x166), vea148

    Begin block 0x1660xea
    prev=[0x14d0xea, 0x1390xea], succ=[]
    =================================
    0x1660xea_0x1: v166ea_1 = PHI vea163, vea142
    0x16c0xea: vea16c(0x40) = CONST 
    0x16e0xea: vea16e = MLOAD vea16c(0x40)
    0x1710xea: vea171 = SUB v166ea_1, vea16e
    0x1730xea: RETURN vea16e, vea171

    Begin block 0x14d0xea
    prev=[0x1390xea], succ=[0x1660xea]
    =================================
    0x14f0xea: vea14f = SUB vea142, vea146
    0x1510xea: vea151 = MLOAD vea14f
    0x1520xea: vea152(0x1) = CONST 
    0x1550xea: vea155(0x20) = CONST 
    0x1570xea: vea157 = SUB vea155(0x20), vea146
    0x1580xea: vea158(0x100) = CONST 
    0x15b0xea: vea15b = EXP vea158(0x100), vea157
    0x15c0xea: vea15c = SUB vea15b, vea152(0x1)
    0x15d0xea: vea15d = NOT vea15c
    0x15e0xea: vea15e = AND vea15d, vea151
    0x1600xea: MSTORE vea14f, vea15e
    0x1610xea: vea161(0x20) = CONST 
    0x1630xea: vea163 = ADD vea161(0x20), vea14f
    0x1e5a0xea: vea1e5a(0x166) = CONST 
    0x1e7a0xea: JUMP vea1e5a(0x166)

}

