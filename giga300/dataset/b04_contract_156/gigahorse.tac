// ---- Gigahorse recovered facts ----
// Contract: b04_contract_156
// Public functions (16):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   buy()  [0xa6f2ae3a]
//   buyPrice()  [0x8620410b]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   sellPrice()  [0x4b750334]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdraw()  [0x3ccfd60b]
// Storage (9 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0xb, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (2):
//   burn(uint256) guarded by 0x9
//   transferFrom(address,address,uint256) guarded by 0xa
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2c598]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x22598: v22598(0x2c598) = CONST 
    0x225b8: JUMPI v22598(0x2c598), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x21b98]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x22f98: v22f98(0x21b98) = CONST 
    0x22fb8: JUMPI v22f98(0x21b98), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x2cf98]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x23998: v23998(0x2cf98) = CONST 
    0x239b8: JUMPI v23998(0x2cf98), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x2d998]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x24398: v24398(0x2d998) = CONST 
    0x243b8: JUMPI v24398(0x2d998), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2e398]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x24d98: v24d98(0x2e398) = CONST 
    0x24db8: JUMPI v24d98(0x2e398), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x2ed98]
    =================================
    0x63: v63(0x313ce567) = CONST 
    0x68: v68 = EQ v63(0x313ce567), v35
    0x25798: v25798(0x2ed98) = CONST 
    0x257b8: JUMPI v25798(0x2ed98), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x2f798]
    =================================
    0x6e: v6e(0x3ccfd60b) = CONST 
    0x73: v73 = EQ v6e(0x3ccfd60b), v35
    0x26198: v26198(0x2f798) = CONST 
    0x261b8: JUMPI v26198(0x2f798), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x30198]
    =================================
    0x79: v79(0x42966c68) = CONST 
    0x7e: v7e = EQ v79(0x42966c68), v35
    0x26b98: v26b98(0x30198) = CONST 
    0x26bb8: JUMPI v26b98(0x30198), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x30b98]
    =================================
    0x84: v84(0x4b750334) = CONST 
    0x89: v89 = EQ v84(0x4b750334), v35
    0x27598: v27598(0x30b98) = CONST 
    0x275b8: JUMPI v27598(0x30b98), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x31598]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x27f98: v27f98(0x31598) = CONST 
    0x27fb8: JUMPI v27f98(0x31598), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x31f98]
    =================================
    0x9a: v9a(0x8620410b) = CONST 
    0x9f: v9f = EQ v9a(0x8620410b), v35
    0x28998: v28998(0x31f98) = CONST 
    0x289b8: JUMPI v28998(0x31f98), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x32998]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x29398: v29398(0x32998) = CONST 
    0x293b8: JUMPI v29398(0x32998), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x33398]
    =================================
    0xb0: vb0(0xa6f2ae3a) = CONST 
    0xb5: vb5 = EQ vb0(0xa6f2ae3a), v35
    0x29d98: v29d98(0x33398) = CONST 
    0x29db8: JUMPI v29d98(0x33398), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x33d98]
    =================================
    0xbb: vbb(0xa9059cbb) = CONST 
    0xc0: vc0 = EQ vbb(0xa9059cbb), v35
    0x2a798: v2a798(0x33d98) = CONST 
    0x2a7b8: JUMPI v2a798(0x33d98), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x34798]
    =================================
    0xc6: vc6(0xcae9ca51) = CONST 
    0xcb: vcb = EQ vc6(0xcae9ca51), v35
    0x2b198: v2b198(0x34798) = CONST 
    0x2b1b8: JUMPI v2b198(0x34798), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0x2c598, 0x35198]
    =================================
    0xd1: vd1(0xdd62ed3e) = CONST 
    0xd6: vd6 = EQ vd1(0xdd62ed3e), v35
    0x2bb98: v2bb98(0x35198) = CONST 
    0x2bbb8: JUMPI v2bb98(0x35198), vd6

    Begin block 0x2c598
    prev=[0x0, 0xd0], succ=[]
    =================================
    0x2c5b8: v2c5b8(0xdb) = CONST 
    0x2c5d8: CALLPRIVATE v2c5b8(0xdb)

    Begin block 0x35198
    prev=[0xd0], succ=[]
    =================================
    0x351b8: v351b8(0x565) = CONST 
    0x351d8: CALLPRIVATE v351b8(0x565)

    Begin block 0x34798
    prev=[0xc5], succ=[]
    =================================
    0x347b8: v347b8(0x4ba) = CONST 
    0x347d8: CALLPRIVATE v347b8(0x4ba)

    Begin block 0x33d98
    prev=[0xba], succ=[]
    =================================
    0x33db8: v33db8(0x46d) = CONST 
    0x33dd8: CALLPRIVATE v33db8(0x46d)

    Begin block 0x33398
    prev=[0xaf], succ=[]
    =================================
    0x333b8: v333b8(0x44f) = CONST 
    0x333d8: CALLPRIVATE v333b8(0x44f)

    Begin block 0x32998
    prev=[0xa4], succ=[]
    =================================
    0x329b8: v329b8(0x3bf) = CONST 
    0x329d8: CALLPRIVATE v329b8(0x3bf)

    Begin block 0x31f98
    prev=[0x99], succ=[]
    =================================
    0x31fb8: v31fb8(0x394) = CONST 
    0x31fd8: CALLPRIVATE v31fb8(0x394)

    Begin block 0x31598
    prev=[0x8e], succ=[]
    =================================
    0x315b8: v315b8(0x33d) = CONST 
    0x315d8: CALLPRIVATE v315b8(0x33d)

    Begin block 0x30b98
    prev=[0x83], succ=[]
    =================================
    0x30bb8: v30bb8(0x312) = CONST 
    0x30bd8: CALLPRIVATE v30bb8(0x312)

    Begin block 0x30198
    prev=[0x78], succ=[]
    =================================
    0x301b8: v301b8(0x2cd) = CONST 
    0x301d8: CALLPRIVATE v301b8(0x2cd)

    Begin block 0x2f798
    prev=[0x6d], succ=[]
    =================================
    0x2f7b8: v2f7b8(0x2b6) = CONST 
    0x2f7d8: CALLPRIVATE v2f7b8(0x2b6)

    Begin block 0x2ed98
    prev=[0x62], succ=[]
    =================================
    0x2edb8: v2edb8(0x285) = CONST 
    0x2edd8: CALLPRIVATE v2edb8(0x285)

    Begin block 0x2e398
    prev=[0x57], succ=[]
    =================================
    0x2e3b8: v2e3b8(0x200) = CONST 
    0x2e3d8: CALLPRIVATE v2e3b8(0x200)

    Begin block 0x2d998
    prev=[0x4c], succ=[]
    =================================
    0x2d9b8: v2d9b8(0x1d5) = CONST 
    0x2d9d8: CALLPRIVATE v2d9b8(0x1d5)

    Begin block 0x2cf98
    prev=[0x41], succ=[]
    =================================
    0x2cfb8: v2cfb8(0x170) = CONST 
    0x2cfd8: CALLPRIVATE v2cfb8(0x170)

    Begin block 0x21b98
    prev=[0xd], succ=[]
    =================================
    0x21bb8: v21bb8(0xe0) = CONST 
    0x21bd8: CALLPRIVATE v21bb8(0xe0)

}

function approve(address,uint256)() public {
    Begin block 0x170
    prev=[], succ=[0x178, 0x17c]
    =================================
    0x171: v171 = CALLVALUE 
    0x173: v173 = ISZERO v171
    0x174: v174(0x17c) = CONST 
    0x177: JUMPI v174(0x17c), v173

    Begin block 0x178
    prev=[0x170], succ=[]
    =================================
    0x178: v178(0x0) = CONST 
    0x17b: REVERT v178(0x0), v178(0x0)

    Begin block 0x17c
    prev=[0x170], succ=[0x1bb]
    =================================
    0x17e: v17e(0x1bb) = CONST 
    0x181: v181(0x4) = CONST 
    0x184: v184 = CALLDATASIZE 
    0x185: v185 = SUB v184, v181(0x4)
    0x187: v187 = ADD v181(0x4), v185
    0x18b: v18b = CALLDATALOAD v181(0x4)
    0x18c: v18c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a1: v1a1 = AND v18c(0xffffffffffffffffffffffffffffffffffffffff), v18b
    0x1a3: v1a3(0x20) = CONST 
    0x1a5: v1a5(0x24) = ADD v1a3(0x20), v181(0x4)
    0x1ab: v1ab = CALLDATALOAD v1a5(0x24)
    0x1ad: v1ad(0x20) = CONST 
    0x1af: v1af(0x44) = ADD v1ad(0x20), v1a5(0x24)
    0x1b7: v1b7(0x67a) = CONST 
    0x1ba: v1ba_0 = CALLPRIVATE v1b7(0x67a), v1ab, v1a1, v17e(0x1bb)

    Begin block 0x1bb
    prev=[0x17c], succ=[]
    =================================
    0x1bc: v1bc(0x40) = CONST 
    0x1be: v1be = MLOAD v1bc(0x40)
    0x1c1: v1c1 = ISZERO v1ba_0
    0x1c2: v1c2 = ISZERO v1c1
    0x1c3: v1c3 = ISZERO v1c2
    0x1c4: v1c4 = ISZERO v1c3
    0x1c6: MSTORE v1be, v1c4
    0x1c7: v1c7(0x20) = CONST 
    0x1c9: v1c9 = ADD v1c7(0x20), v1be
    0x1cd: v1cd(0x40) = CONST 
    0x1cf: v1cf = MLOAD v1cd(0x40)
    0x1d2: v1d2 = SUB v1c9, v1cf
    0x1d4: RETURN v1cf, v1d2

}

function totalSupply()() public {
    Begin block 0x1d5
    prev=[], succ=[0x1dd, 0x1e1]
    =================================
    0x1d6: v1d6 = CALLVALUE 
    0x1d8: v1d8 = ISZERO v1d6
    0x1d9: v1d9(0x1e1) = CONST 
    0x1dc: JUMPI v1d9(0x1e1), v1d8

    Begin block 0x1dd
    prev=[0x1d5], succ=[]
    =================================
    0x1dd: v1dd(0x0) = CONST 
    0x1e0: REVERT v1dd(0x0), v1dd(0x0)

    Begin block 0x1e1
    prev=[0x1d5], succ=[0x707]
    =================================
    0x1e3: v1e3(0x1ea) = CONST 
    0x1e6: v1e6(0x707) = CONST 
    0x1e9: JUMP v1e6(0x707)

    Begin block 0x707
    prev=[0x1e1], succ=[0x1ea]
    =================================
    0x708: v708(0x3) = CONST 
    0x70a: v70a = SLOAD v708(0x3)
    0x70c: JUMP v1e3(0x1ea)

    Begin block 0x1ea
    prev=[0x707], succ=[]
    =================================
    0x1eb: v1eb(0x40) = CONST 
    0x1ed: v1ed = MLOAD v1eb(0x40)
    0x1f1: MSTORE v1ed, v70a
    0x1f2: v1f2(0x20) = CONST 
    0x1f4: v1f4 = ADD v1f2(0x20), v1ed
    0x1f8: v1f8(0x40) = CONST 
    0x1fa: v1fa = MLOAD v1f8(0x40)
    0x1fd: v1fd = SUB v1f4, v1fa
    0x1ff: RETURN v1fa, v1fd

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x200
    prev=[], succ=[0x208, 0x20c]
    =================================
    0x201: v201 = CALLVALUE 
    0x203: v203 = ISZERO v201
    0x204: v204(0x20c) = CONST 
    0x207: JUMPI v204(0x20c), v203

    Begin block 0x208
    prev=[0x200], succ=[]
    =================================
    0x208: v208(0x0) = CONST 
    0x20b: REVERT v208(0x0), v208(0x0)

    Begin block 0x20c
    prev=[0x200], succ=[0x70d]
    =================================
    0x20e: v20e(0x26b) = CONST 
    0x211: v211(0x4) = CONST 
    0x214: v214 = CALLDATASIZE 
    0x215: v215 = SUB v214, v211(0x4)
    0x217: v217 = ADD v211(0x4), v215
    0x21b: v21b = CALLDATALOAD v211(0x4)
    0x21c: v21c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x231: v231 = AND v21c(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0x233: v233(0x20) = CONST 
    0x235: v235(0x24) = ADD v233(0x20), v211(0x4)
    0x23b: v23b = CALLDATALOAD v235(0x24)
    0x23c: v23c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x251: v251 = AND v23c(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0x253: v253(0x20) = CONST 
    0x255: v255(0x44) = ADD v253(0x20), v235(0x24)
    0x25b: v25b = CALLDATALOAD v255(0x44)
    0x25d: v25d(0x20) = CONST 
    0x25f: v25f(0x64) = ADD v25d(0x20), v255(0x44)
    0x267: v267(0x70d) = CONST 
    0x26a: JUMP v267(0x70d)

    Begin block 0x70d
    prev=[0x20c], succ=[0x796, 0x79a]
    =================================
    0x70e: v70e(0x0) = CONST 
    0x710: v710(0xa) = CONST 
    0x712: v712(0x0) = CONST 
    0x715: v715(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72a: v72a = AND v715(0xffffffffffffffffffffffffffffffffffffffff), v231
    0x72b: v72b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x740: v740 = AND v72b(0xffffffffffffffffffffffffffffffffffffffff), v72a
    0x742: MSTORE v712(0x0), v740
    0x743: v743(0x20) = CONST 
    0x745: v745(0x20) = ADD v743(0x20), v712(0x0)
    0x748: MSTORE v745(0x20), v710(0xa)
    0x749: v749(0x20) = CONST 
    0x74b: v74b(0x40) = ADD v749(0x20), v745(0x20)
    0x74c: v74c(0x0) = CONST 
    0x74e: v74e = SHA3 v74c(0x0), v74b(0x40)
    0x74f: v74f(0x0) = CONST 
    0x751: v751 = CALLER 
    0x752: v752(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x767: v767 = AND v752(0xffffffffffffffffffffffffffffffffffffffff), v751
    0x768: v768(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x77d: v77d = AND v768(0xffffffffffffffffffffffffffffffffffffffff), v767
    0x77f: MSTORE v74f(0x0), v77d
    0x780: v780(0x20) = CONST 
    0x782: v782(0x20) = ADD v780(0x20), v74f(0x0)
    0x785: MSTORE v782(0x20), v74e
    0x786: v786(0x20) = CONST 
    0x788: v788(0x40) = ADD v786(0x20), v782(0x20)
    0x789: v789(0x0) = CONST 
    0x78b: v78b = SHA3 v789(0x0), v788(0x40)
    0x78c: v78c = SLOAD v78b
    0x78e: v78e = GT v25b, v78c
    0x78f: v78f = ISZERO v78e
    0x790: v790 = ISZERO v78f
    0x791: v791 = ISZERO v790
    0x792: v792(0x79a) = CONST 
    0x795: JUMPI v792(0x79a), v791

    Begin block 0x796
    prev=[0x70d], succ=[]
    =================================
    0x796: v796(0x0) = CONST 
    0x799: REVERT v796(0x0), v796(0x0)

    Begin block 0x79a
    prev=[0x70d], succ=[0x82f]
    =================================
    0x79c: v79c(0xa) = CONST 
    0x79e: v79e(0x0) = CONST 
    0x7a1: v7a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b6: v7b6 = AND v7a1(0xffffffffffffffffffffffffffffffffffffffff), v231
    0x7b7: v7b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7cc: v7cc = AND v7b7(0xffffffffffffffffffffffffffffffffffffffff), v7b6
    0x7ce: MSTORE v79e(0x0), v7cc
    0x7cf: v7cf(0x20) = CONST 
    0x7d1: v7d1(0x20) = ADD v7cf(0x20), v79e(0x0)
    0x7d4: MSTORE v7d1(0x20), v79c(0xa)
    0x7d5: v7d5(0x20) = CONST 
    0x7d7: v7d7(0x40) = ADD v7d5(0x20), v7d1(0x20)
    0x7d8: v7d8(0x0) = CONST 
    0x7da: v7da = SHA3 v7d8(0x0), v7d7(0x40)
    0x7db: v7db(0x0) = CONST 
    0x7dd: v7dd = CALLER 
    0x7de: v7de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f3: v7f3 = AND v7de(0xffffffffffffffffffffffffffffffffffffffff), v7dd
    0x7f4: v7f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x809: v809 = AND v7f4(0xffffffffffffffffffffffffffffffffffffffff), v7f3
    0x80b: MSTORE v7db(0x0), v809
    0x80c: v80c(0x20) = CONST 
    0x80e: v80e(0x20) = ADD v80c(0x20), v7db(0x0)
    0x811: MSTORE v80e(0x20), v7da
    0x812: v812(0x20) = CONST 
    0x814: v814(0x40) = ADD v812(0x20), v80e(0x20)
    0x815: v815(0x0) = CONST 
    0x817: v817 = SHA3 v815(0x0), v814(0x40)
    0x818: v818(0x0) = CONST 
    0x81c: v81c = SLOAD v817
    0x81d: v81d = SUB v81c, v25b
    0x823: SSTORE v817, v81d
    0x825: v825(0x82f) = CONST 
    0x82b: v82b(0xcb9) = CONST 
    0x82e: CALLPRIVATE v82b(0xcb9), v25b, v251, v231, v825(0x82f)

    Begin block 0x82f
    prev=[0x79a], succ=[0x26b]
    =================================
    0x830: v830(0x1) = CONST 
    0x839: JUMP v20e(0x26b)

    Begin block 0x26b
    prev=[0x82f], succ=[]
    =================================
    0x26c: v26c(0x40) = CONST 
    0x26e: v26e = MLOAD v26c(0x40)
    0x271: v271 = ISZERO v830(0x1)
    0x272: v272 = ISZERO v271
    0x273: v273 = ISZERO v272
    0x274: v274 = ISZERO v273
    0x276: MSTORE v26e, v274
    0x277: v277(0x20) = CONST 
    0x279: v279 = ADD v277(0x20), v26e
    0x27d: v27d(0x40) = CONST 
    0x27f: v27f = MLOAD v27d(0x40)
    0x282: v282 = SUB v279, v27f
    0x284: RETURN v27f, v282

}

function decimals()() public {
    Begin block 0x285
    prev=[], succ=[0x28d, 0x291]
    =================================
    0x286: v286 = CALLVALUE 
    0x288: v288 = ISZERO v286
    0x289: v289(0x291) = CONST 
    0x28c: JUMPI v289(0x291), v288

    Begin block 0x28d
    prev=[0x285], succ=[]
    =================================
    0x28d: v28d(0x0) = CONST 
    0x290: REVERT v28d(0x0), v28d(0x0)

    Begin block 0x291
    prev=[0x285], succ=[0x83a]
    =================================
    0x293: v293(0x29a) = CONST 
    0x296: v296(0x83a) = CONST 
    0x299: JUMP v296(0x83a)

    Begin block 0x83a
    prev=[0x291], succ=[0x29a]
    =================================
    0x83b: v83b(0x2) = CONST 
    0x83d: v83d(0x0) = CONST 
    0x840: v840 = SLOAD v83b(0x2)
    0x842: v842(0x100) = CONST 
    0x845: v845(0x1) = EXP v842(0x100), v83d(0x0)
    0x847: v847 = DIV v840, v845(0x1)
    0x848: v848(0xff) = CONST 
    0x84a: v84a = AND v848(0xff), v847
    0x84c: JUMP v293(0x29a)

    Begin block 0x29a
    prev=[0x83a], succ=[]
    =================================
    0x29b: v29b(0x40) = CONST 
    0x29d: v29d = MLOAD v29b(0x40)
    0x2a0: v2a0(0xff) = CONST 
    0x2a2: v2a2 = AND v2a0(0xff), v84a
    0x2a3: v2a3(0xff) = CONST 
    0x2a5: v2a5 = AND v2a3(0xff), v2a2
    0x2a7: MSTORE v29d, v2a5
    0x2a8: v2a8(0x20) = CONST 
    0x2aa: v2aa = ADD v2a8(0x20), v29d
    0x2ae: v2ae(0x40) = CONST 
    0x2b0: v2b0 = MLOAD v2ae(0x40)
    0x2b3: v2b3 = SUB v2aa, v2b0
    0x2b5: RETURN v2b0, v2b3

}

function withdraw()() public {
    Begin block 0x2b6
    prev=[], succ=[0x2be, 0x2c2]
    =================================
    0x2b7: v2b7 = CALLVALUE 
    0x2b9: v2b9 = ISZERO v2b7
    0x2ba: v2ba(0x2c2) = CONST 
    0x2bd: JUMPI v2ba(0x2c2), v2b9

    Begin block 0x2be
    prev=[0x2b6], succ=[]
    =================================
    0x2be: v2be(0x0) = CONST 
    0x2c1: REVERT v2be(0x0), v2be(0x0)

    Begin block 0x2c2
    prev=[0x2b6], succ=[0x2cb]
    =================================
    0x2c4: v2c4(0x2cb) = CONST 
    0x2c7: v2c7(0x84d) = CONST 
    0x2ca: CALLPRIVATE v2c7(0x84d), v2c4(0x2cb)

    Begin block 0x2cb
    prev=[0x2c2], succ=[]
    =================================
    0x2cc: STOP 

}

function burn(uint256)() public {
    Begin block 0x2cd
    prev=[], succ=[0x2d5, 0x2d9]
    =================================
    0x2ce: v2ce = CALLVALUE 
    0x2d0: v2d0 = ISZERO v2ce
    0x2d1: v2d1(0x2d9) = CONST 
    0x2d4: JUMPI v2d1(0x2d9), v2d0

    Begin block 0x2d5
    prev=[0x2cd], succ=[]
    =================================
    0x2d5: v2d5(0x0) = CONST 
    0x2d8: REVERT v2d5(0x0), v2d5(0x0)

    Begin block 0x2d9
    prev=[0x2cd], succ=[0x925]
    =================================
    0x2db: v2db(0x2f8) = CONST 
    0x2de: v2de(0x4) = CONST 
    0x2e1: v2e1 = CALLDATASIZE 
    0x2e2: v2e2 = SUB v2e1, v2de(0x4)
    0x2e4: v2e4 = ADD v2de(0x4), v2e2
    0x2e8: v2e8 = CALLDATALOAD v2de(0x4)
    0x2ea: v2ea(0x20) = CONST 
    0x2ec: v2ec(0x24) = ADD v2ea(0x20), v2de(0x4)
    0x2f4: v2f4(0x925) = CONST 
    0x2f7: JUMP v2f4(0x925)

    Begin block 0x925
    prev=[0x2d9], succ=[0x971, 0x975]
    =================================
    0x926: v926(0x0) = CONST 
    0x929: v929(0x9) = CONST 
    0x92b: v92b(0x0) = CONST 
    0x92d: v92d = CALLER 
    0x92e: v92e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x943: v943 = AND v92e(0xffffffffffffffffffffffffffffffffffffffff), v92d
    0x944: v944(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x959: v959 = AND v944(0xffffffffffffffffffffffffffffffffffffffff), v943
    0x95b: MSTORE v92b(0x0), v959
    0x95c: v95c(0x20) = CONST 
    0x95e: v95e(0x20) = ADD v95c(0x20), v92b(0x0)
    0x961: MSTORE v95e(0x20), v929(0x9)
    0x962: v962(0x20) = CONST 
    0x964: v964(0x40) = ADD v962(0x20), v95e(0x20)
    0x965: v965(0x0) = CONST 
    0x967: v967 = SHA3 v965(0x0), v964(0x40)
    0x968: v968 = SLOAD v967
    0x969: v969 = LT v968, v2e8
    0x96a: v96a = ISZERO v969
    0x96b: v96b = ISZERO v96a
    0x96c: v96c = ISZERO v96b
    0x96d: v96d(0x975) = CONST 
    0x970: JUMPI v96d(0x975), v96c

    Begin block 0x971
    prev=[0x925], succ=[]
    =================================
    0x971: v971(0x0) = CONST 
    0x974: REVERT v971(0x0), v971(0x0)

    Begin block 0x975
    prev=[0x925], succ=[0x2f8]
    =================================
    0x977: v977(0x9) = CONST 
    0x979: v979(0x0) = CONST 
    0x97b: v97b = CALLER 
    0x97c: v97c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x991: v991 = AND v97c(0xffffffffffffffffffffffffffffffffffffffff), v97b
    0x992: v992(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a7: v9a7 = AND v992(0xffffffffffffffffffffffffffffffffffffffff), v991
    0x9a9: MSTORE v979(0x0), v9a7
    0x9aa: v9aa(0x20) = CONST 
    0x9ac: v9ac(0x20) = ADD v9aa(0x20), v979(0x0)
    0x9af: MSTORE v9ac(0x20), v977(0x9)
    0x9b0: v9b0(0x20) = CONST 
    0x9b2: v9b2(0x40) = ADD v9b0(0x20), v9ac(0x20)
    0x9b3: v9b3(0x0) = CONST 
    0x9b5: v9b5 = SHA3 v9b3(0x0), v9b2(0x40)
    0x9b6: v9b6(0x0) = CONST 
    0x9ba: v9ba = SLOAD v9b5
    0x9bb: v9bb = SUB v9ba, v2e8
    0x9c1: SSTORE v9b5, v9bb
    0x9c4: v9c4(0x3) = CONST 
    0x9c6: v9c6(0x0) = CONST 
    0x9ca: v9ca = SLOAD v9c4(0x3)
    0x9cb: v9cb = SUB v9ca, v2e8
    0x9d1: SSTORE v9c4(0x3), v9cb
    0x9d3: v9d3 = CALLER 
    0x9d4: v9d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e9: v9e9 = AND v9d4(0xffffffffffffffffffffffffffffffffffffffff), v9d3
    0x9ea: v9ea(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xa0c: va0c(0x40) = CONST 
    0xa0e: va0e = MLOAD va0c(0x40)
    0xa12: MSTORE va0e, v2e8
    0xa13: va13(0x20) = CONST 
    0xa15: va15 = ADD va13(0x20), va0e
    0xa19: va19(0x40) = CONST 
    0xa1b: va1b = MLOAD va19(0x40)
    0xa1e: va1e = SUB va15, va1b
    0xa20: LOG2 va1b, va1e, v9ea(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v9e9
    0xa21: va21(0x1) = CONST 
    0xa28: JUMP v2db(0x2f8)

    Begin block 0x2f8
    prev=[0x975], succ=[]
    =================================
    0x2f9: v2f9(0x40) = CONST 
    0x2fb: v2fb = MLOAD v2f9(0x40)
    0x2fe: v2fe = ISZERO va21(0x1)
    0x2ff: v2ff = ISZERO v2fe
    0x300: v300 = ISZERO v2ff
    0x301: v301 = ISZERO v300
    0x303: MSTORE v2fb, v301
    0x304: v304(0x20) = CONST 
    0x306: v306 = ADD v304(0x20), v2fb
    0x30a: v30a(0x40) = CONST 
    0x30c: v30c = MLOAD v30a(0x40)
    0x30f: v30f = SUB v306, v30c
    0x311: RETURN v30c, v30f

}

function sellPrice()() public {
    Begin block 0x312
    prev=[], succ=[0x31a, 0x31e]
    =================================
    0x313: v313 = CALLVALUE 
    0x315: v315 = ISZERO v313
    0x316: v316(0x31e) = CONST 
    0x319: JUMPI v316(0x31e), v315

    Begin block 0x31a
    prev=[0x312], succ=[]
    =================================
    0x31a: v31a(0x0) = CONST 
    0x31d: REVERT v31a(0x0), v31a(0x0)

    Begin block 0x31e
    prev=[0x312], succ=[0xa29]
    =================================
    0x320: v320(0x327) = CONST 
    0x323: v323(0xa29) = CONST 
    0x326: JUMP v323(0xa29)

    Begin block 0xa29
    prev=[0x31e], succ=[0x327]
    =================================
    0xa2a: va2a(0x0) = CONST 
    0xa2c: va2c(0x8) = CONST 
    0xa2e: va2e = SLOAD va2c(0x8)
    0xa32: JUMP v320(0x327)

    Begin block 0x327
    prev=[0xa29], succ=[]
    =================================
    0x328: v328(0x40) = CONST 
    0x32a: v32a = MLOAD v328(0x40)
    0x32e: MSTORE v32a, va2e
    0x32f: v32f(0x20) = CONST 
    0x331: v331 = ADD v32f(0x20), v32a
    0x335: v335(0x40) = CONST 
    0x337: v337 = MLOAD v335(0x40)
    0x33a: v33a = SUB v331, v337
    0x33c: RETURN v337, v33a

}

function balanceOf(address)() public {
    Begin block 0x33d
    prev=[], succ=[0x345, 0x349]
    =================================
    0x33e: v33e = CALLVALUE 
    0x340: v340 = ISZERO v33e
    0x341: v341(0x349) = CONST 
    0x344: JUMPI v341(0x349), v340

    Begin block 0x345
    prev=[0x33d], succ=[]
    =================================
    0x345: v345(0x0) = CONST 
    0x348: REVERT v345(0x0), v345(0x0)

    Begin block 0x349
    prev=[0x33d], succ=[0xa33]
    =================================
    0x34b: v34b(0x37e) = CONST 
    0x34e: v34e(0x4) = CONST 
    0x351: v351 = CALLDATASIZE 
    0x352: v352 = SUB v351, v34e(0x4)
    0x354: v354 = ADD v34e(0x4), v352
    0x358: v358 = CALLDATALOAD v34e(0x4)
    0x359: v359(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36e: v36e = AND v359(0xffffffffffffffffffffffffffffffffffffffff), v358
    0x370: v370(0x20) = CONST 
    0x372: v372(0x24) = ADD v370(0x20), v34e(0x4)
    0x37a: v37a(0xa33) = CONST 
    0x37d: JUMP v37a(0xa33)

    Begin block 0xa33
    prev=[0x349], succ=[0x37e]
    =================================
    0xa34: va34(0x9) = CONST 
    0xa36: va36(0x20) = CONST 
    0xa38: MSTORE va36(0x20), va34(0x9)
    0xa3a: va3a(0x0) = CONST 
    0xa3c: MSTORE va3a(0x0), v36e
    0xa3d: va3d(0x40) = CONST 
    0xa3f: va3f(0x0) = CONST 
    0xa41: va41 = SHA3 va3f(0x0), va3d(0x40)
    0xa42: va42(0x0) = CONST 
    0xa48: va48 = SLOAD va41
    0xa4a: JUMP v34b(0x37e)

    Begin block 0x37e
    prev=[0xa33], succ=[]
    =================================
    0x37f: v37f(0x40) = CONST 
    0x381: v381 = MLOAD v37f(0x40)
    0x385: MSTORE v381, va48
    0x386: v386(0x20) = CONST 
    0x388: v388 = ADD v386(0x20), v381
    0x38c: v38c(0x40) = CONST 
    0x38e: v38e = MLOAD v38c(0x40)
    0x391: v391 = SUB v388, v38e
    0x393: RETURN v38e, v391

}

function buyPrice()() public {
    Begin block 0x394
    prev=[], succ=[0x39c, 0x3a0]
    =================================
    0x395: v395 = CALLVALUE 
    0x397: v397 = ISZERO v395
    0x398: v398(0x3a0) = CONST 
    0x39b: JUMPI v398(0x3a0), v397

    Begin block 0x39c
    prev=[0x394], succ=[]
    =================================
    0x39c: v39c(0x0) = CONST 
    0x39f: REVERT v39c(0x0), v39c(0x0)

    Begin block 0x3a0
    prev=[0x394], succ=[0xa4b]
    =================================
    0x3a2: v3a2(0x3a9) = CONST 
    0x3a5: v3a5(0xa4b) = CONST 
    0x3a8: JUMP v3a5(0xa4b)

    Begin block 0xa4b
    prev=[0x3a0], succ=[0x3a9]
    =================================
    0xa4c: va4c(0x0) = CONST 
    0xa4e: va4e(0x8) = CONST 
    0xa50: va50 = SLOAD va4e(0x8)
    0xa54: JUMP v3a2(0x3a9)

    Begin block 0x3a9
    prev=[0xa4b], succ=[]
    =================================
    0x3aa: v3aa(0x40) = CONST 
    0x3ac: v3ac = MLOAD v3aa(0x40)
    0x3b0: MSTORE v3ac, va50
    0x3b1: v3b1(0x20) = CONST 
    0x3b3: v3b3 = ADD v3b1(0x20), v3ac
    0x3b7: v3b7(0x40) = CONST 
    0x3b9: v3b9 = MLOAD v3b7(0x40)
    0x3bc: v3bc = SUB v3b3, v3b9
    0x3be: RETURN v3b9, v3bc

}

function symbol()() public {
    Begin block 0x3bf
    prev=[], succ=[0x3c7, 0x3cb]
    =================================
    0x3c0: v3c0 = CALLVALUE 
    0x3c2: v3c2 = ISZERO v3c0
    0x3c3: v3c3(0x3cb) = CONST 
    0x3c6: JUMPI v3c3(0x3cb), v3c2

    Begin block 0x3c7
    prev=[0x3bf], succ=[]
    =================================
    0x3c7: v3c7(0x0) = CONST 
    0x3ca: REVERT v3c7(0x0), v3c7(0x0)

    Begin block 0x3cb
    prev=[0x3bf], succ=[0x3d4]
    =================================
    0x3cd: v3cd(0x3d4) = CONST 
    0x3d0: v3d0(0xa55) = CONST 
    0x3d3: v3d3_0, v3d3_1 = CALLPRIVATE v3d0(0xa55), v3cd(0x3d4)

    Begin block 0x3d4
    prev=[0x3cb], succ=[0x3f9]
    =================================
    0x3d5: v3d5(0x40) = CONST 
    0x3d7: v3d7 = MLOAD v3d5(0x40)
    0x3da: v3da(0x20) = CONST 
    0x3dc: v3dc = ADD v3da(0x20), v3d7
    0x3df: v3df = SUB v3dc, v3d7
    0x3e1: MSTORE v3d7, v3df
    0x3e5: v3e5 = MLOAD v3d3_0
    0x3e7: MSTORE v3dc, v3e5
    0x3e8: v3e8(0x20) = CONST 
    0x3ea: v3ea = ADD v3e8(0x20), v3dc
    0x3ee: v3ee = MLOAD v3d3_0
    0x3f0: v3f0(0x20) = CONST 
    0x3f2: v3f2 = ADD v3f0(0x20), v3d3_0
    0x3f7: v3f7(0x0) = CONST 
    0x3622: v3622(0x3f9) = CONST 
    0x3642: JUMP v3622(0x3f9)

    Begin block 0x3f9
    prev=[0x3d4, 0x402], succ=[0x402, 0x414]
    =================================
    0x3f9_0x0: v3f9_0 = PHI v3f7(0x0), v40d
    0x3fc: v3fc = LT v3f9_0, v3ee
    0x3fd: v3fd = ISZERO v3fc
    0x3fe: v3fe(0x414) = CONST 
    0x401: JUMPI v3fe(0x414), v3fd

    Begin block 0x402
    prev=[0x3f9], succ=[0x3f9]
    =================================
    0x402_0x0: v402_0 = PHI v3f7(0x0), v40d
    0x404: v404 = ADD v3f2, v402_0
    0x405: v405 = MLOAD v404
    0x408: v408 = ADD v3ea, v402_0
    0x409: MSTORE v408, v405
    0x40a: v40a(0x20) = CONST 
    0x40d: v40d = ADD v402_0, v40a(0x20)
    0x410: v410(0x3f9) = CONST 
    0x413: JUMP v410(0x3f9)

    Begin block 0x414
    prev=[0x3f9], succ=[0x428, 0x441]
    =================================
    0x41d: v41d = ADD v3ee, v3ea
    0x41f: v41f(0x1f) = CONST 
    0x421: v421 = AND v41f(0x1f), v3ee
    0x423: v423 = ISZERO v421
    0x424: v424(0x441) = CONST 
    0x427: JUMPI v424(0x441), v423

    Begin block 0x428
    prev=[0x414], succ=[0x441]
    =================================
    0x42a: v42a = SUB v41d, v421
    0x42c: v42c = MLOAD v42a
    0x42d: v42d(0x1) = CONST 
    0x430: v430(0x20) = CONST 
    0x432: v432 = SUB v430(0x20), v421
    0x433: v433(0x100) = CONST 
    0x436: v436 = EXP v433(0x100), v432
    0x437: v437 = SUB v436, v42d(0x1)
    0x438: v438 = NOT v437
    0x439: v439 = AND v438, v42c
    0x43b: MSTORE v42a, v439
    0x43c: v43c(0x20) = CONST 
    0x43e: v43e = ADD v43c(0x20), v42a
    0x4022: v4022(0x441) = CONST 
    0x4042: JUMP v4022(0x441)

    Begin block 0x441
    prev=[0x414, 0x428], succ=[]
    =================================
    0x441_0x1: v441_1 = PHI v41d, v43e
    0x447: v447(0x40) = CONST 
    0x449: v449 = MLOAD v447(0x40)
    0x44c: v44c = SUB v441_1, v449
    0x44e: RETURN v449, v44c

}

function buy()() public {
    Begin block 0x44f
    prev=[], succ=[0x457]
    =================================
    0x450: v450(0x457) = CONST 
    0x453: v453(0xaf3) = CONST 
    0x456: v456_0 = CALLPRIVATE v453(0xaf3), v450(0x457)

    Begin block 0x457
    prev=[0x44f], succ=[]
    =================================
    0x458: v458(0x40) = CONST 
    0x45a: v45a = MLOAD v458(0x40)
    0x45e: MSTORE v45a, v456_0
    0x45f: v45f(0x20) = CONST 
    0x461: v461 = ADD v45f(0x20), v45a
    0x465: v465(0x40) = CONST 
    0x467: v467 = MLOAD v465(0x40)
    0x46a: v46a = SUB v461, v467
    0x46c: RETURN v467, v46a

}

function transfer(address,uint256)() public {
    Begin block 0x46d
    prev=[], succ=[0x475, 0x479]
    =================================
    0x46e: v46e = CALLVALUE 
    0x470: v470 = ISZERO v46e
    0x471: v471(0x479) = CONST 
    0x474: JUMPI v471(0x479), v470

    Begin block 0x475
    prev=[0x46d], succ=[]
    =================================
    0x475: v475(0x0) = CONST 
    0x478: REVERT v475(0x0), v475(0x0)

    Begin block 0x479
    prev=[0x46d], succ=[0x4b8]
    =================================
    0x47b: v47b(0x4b8) = CONST 
    0x47e: v47e(0x4) = CONST 
    0x481: v481 = CALLDATASIZE 
    0x482: v482 = SUB v481, v47e(0x4)
    0x484: v484 = ADD v47e(0x4), v482
    0x488: v488 = CALLDATALOAD v47e(0x4)
    0x489: v489(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x49e: v49e = AND v489(0xffffffffffffffffffffffffffffffffffffffff), v488
    0x4a0: v4a0(0x20) = CONST 
    0x4a2: v4a2(0x24) = ADD v4a0(0x20), v47e(0x4)
    0x4a8: v4a8 = CALLDATALOAD v4a2(0x24)
    0x4aa: v4aa(0x20) = CONST 
    0x4ac: v4ac(0x44) = ADD v4aa(0x20), v4a2(0x24)
    0x4b4: v4b4(0xb02) = CONST 
    0x4b7: CALLPRIVATE v4b4(0xb02), v4a8, v49e, v47b(0x4b8)

    Begin block 0x4b8
    prev=[0x479], succ=[]
    =================================
    0x4b9: STOP 

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x4ba
    prev=[], succ=[0x4c2, 0x4c6]
    =================================
    0x4bb: v4bb = CALLVALUE 
    0x4bd: v4bd = ISZERO v4bb
    0x4be: v4be(0x4c6) = CONST 
    0x4c1: JUMPI v4be(0x4c6), v4bd

    Begin block 0x4c2
    prev=[0x4ba], succ=[]
    =================================
    0x4c2: v4c2(0x0) = CONST 
    0x4c5: REVERT v4c2(0x0), v4c2(0x0)

    Begin block 0x4c6
    prev=[0x4ba], succ=[0x54b]
    =================================
    0x4c8: v4c8(0x54b) = CONST 
    0x4cb: v4cb(0x4) = CONST 
    0x4ce: v4ce = CALLDATASIZE 
    0x4cf: v4cf = SUB v4ce, v4cb(0x4)
    0x4d1: v4d1 = ADD v4cb(0x4), v4cf
    0x4d5: v4d5 = CALLDATALOAD v4cb(0x4)
    0x4d6: v4d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4eb: v4eb = AND v4d6(0xffffffffffffffffffffffffffffffffffffffff), v4d5
    0x4ed: v4ed(0x20) = CONST 
    0x4ef: v4ef(0x24) = ADD v4ed(0x20), v4cb(0x4)
    0x4f5: v4f5 = CALLDATALOAD v4ef(0x24)
    0x4f7: v4f7(0x20) = CONST 
    0x4f9: v4f9(0x44) = ADD v4f7(0x20), v4ef(0x24)
    0x4ff: v4ff = CALLDATALOAD v4f9(0x44)
    0x501: v501(0x20) = CONST 
    0x503: v503(0x64) = ADD v501(0x20), v4f9(0x44)
    0x506: v506 = ADD v4cb(0x4), v4ff
    0x508: v508 = CALLDATALOAD v506
    0x50a: v50a(0x20) = CONST 
    0x50c: v50c = ADD v50a(0x20), v506
    0x510: v510(0x1f) = CONST 
    0x512: v512 = ADD v510(0x1f), v508
    0x513: v513(0x20) = CONST 
    0x517: v517 = DIV v512, v513(0x20)
    0x518: v518 = MUL v517, v513(0x20)
    0x519: v519(0x20) = CONST 
    0x51b: v51b = ADD v519(0x20), v518
    0x51c: v51c(0x40) = CONST 
    0x51e: v51e = MLOAD v51c(0x40)
    0x521: v521 = ADD v51e, v51b
    0x522: v522(0x40) = CONST 
    0x524: MSTORE v522(0x40), v521
    0x52c: MSTORE v51e, v508
    0x52d: v52d(0x20) = CONST 
    0x52f: v52f = ADD v52d(0x20), v51e
    0x535: CALLDATACOPY v52f, v50c, v508
    0x537: v537 = ADD v52f, v508
    0x547: v547(0xb11) = CONST 
    0x54a: v54a_0 = CALLPRIVATE v547(0xb11), v51e, v4f5, v4eb, v4c8(0x54b)

    Begin block 0x54b
    prev=[0x4c6], succ=[]
    =================================
    0x54c: v54c(0x40) = CONST 
    0x54e: v54e = MLOAD v54c(0x40)
    0x551: v551 = ISZERO v54a_0
    0x552: v552 = ISZERO v551
    0x553: v553 = ISZERO v552
    0x554: v554 = ISZERO v553
    0x556: MSTORE v54e, v554
    0x557: v557(0x20) = CONST 
    0x559: v559 = ADD v557(0x20), v54e
    0x55d: v55d(0x40) = CONST 
    0x55f: v55f = MLOAD v55d(0x40)
    0x562: v562 = SUB v559, v55f
    0x564: RETURN v55f, v562

}

function allowance(address,address)() public {
    Begin block 0x565
    prev=[], succ=[0x56d, 0x571]
    =================================
    0x566: v566 = CALLVALUE 
    0x568: v568 = ISZERO v566
    0x569: v569(0x571) = CONST 
    0x56c: JUMPI v569(0x571), v568

    Begin block 0x56d
    prev=[0x565], succ=[]
    =================================
    0x56d: v56d(0x0) = CONST 
    0x570: REVERT v56d(0x0), v56d(0x0)

    Begin block 0x571
    prev=[0x565], succ=[0xc94]
    =================================
    0x573: v573(0x5c6) = CONST 
    0x576: v576(0x4) = CONST 
    0x579: v579 = CALLDATASIZE 
    0x57a: v57a = SUB v579, v576(0x4)
    0x57c: v57c = ADD v576(0x4), v57a
    0x580: v580 = CALLDATALOAD v576(0x4)
    0x581: v581(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x596: v596 = AND v581(0xffffffffffffffffffffffffffffffffffffffff), v580
    0x598: v598(0x20) = CONST 
    0x59a: v59a(0x24) = ADD v598(0x20), v576(0x4)
    0x5a0: v5a0 = CALLDATALOAD v59a(0x24)
    0x5a1: v5a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b6: v5b6 = AND v5a1(0xffffffffffffffffffffffffffffffffffffffff), v5a0
    0x5b8: v5b8(0x20) = CONST 
    0x5ba: v5ba(0x44) = ADD v5b8(0x20), v59a(0x24)
    0x5c2: v5c2(0xc94) = CONST 
    0x5c5: JUMP v5c2(0xc94)

    Begin block 0xc94
    prev=[0x571], succ=[0x5c6]
    =================================
    0xc95: vc95(0xa) = CONST 
    0xc97: vc97(0x20) = CONST 
    0xc99: MSTORE vc97(0x20), vc95(0xa)
    0xc9b: vc9b(0x0) = CONST 
    0xc9d: MSTORE vc9b(0x0), v596
    0xc9e: vc9e(0x40) = CONST 
    0xca0: vca0(0x0) = CONST 
    0xca2: vca2 = SHA3 vca0(0x0), vc9e(0x40)
    0xca3: vca3(0x20) = CONST 
    0xca5: MSTORE vca3(0x20), vca2
    0xca7: vca7(0x0) = CONST 
    0xca9: MSTORE vca7(0x0), v5b6
    0xcaa: vcaa(0x40) = CONST 
    0xcac: vcac(0x0) = CONST 
    0xcae: vcae = SHA3 vcac(0x0), vcaa(0x40)
    0xcaf: vcaf(0x0) = CONST 
    0xcb6: vcb6 = SLOAD vcae
    0xcb8: JUMP v573(0x5c6)

    Begin block 0x5c6
    prev=[0xc94], succ=[]
    =================================
    0x5c7: v5c7(0x40) = CONST 
    0x5c9: v5c9 = MLOAD v5c7(0x40)
    0x5cd: MSTORE v5c9, vcb6
    0x5ce: v5ce(0x20) = CONST 
    0x5d0: v5d0 = ADD v5ce(0x20), v5c9
    0x5d4: v5d4(0x40) = CONST 
    0x5d6: v5d6 = MLOAD v5d4(0x40)
    0x5d9: v5d9 = SUB v5d0, v5d6
    0x5db: RETURN v5d6, v5d9

}

function 0x5dc(v5dcarg0) private {
    Begin block 0x5dc
    prev=[], succ=[0x62c, 0x10ca4]
    =================================
    0x5dd: v5dd(0x0) = CONST 
    0x5e0: v5e0 = SLOAD v5dd(0x0)
    0x5e1: v5e1(0x1) = CONST 
    0x5e4: v5e4(0x1) = CONST 
    0x5e6: v5e6 = AND v5e4(0x1), v5e0
    0x5e7: v5e7 = ISZERO v5e6
    0x5e8: v5e8(0x100) = CONST 
    0x5eb: v5eb = MUL v5e8(0x100), v5e7
    0x5ec: v5ec = SUB v5eb, v5e1(0x1)
    0x5ed: v5ed = AND v5ec, v5e0
    0x5ee: v5ee(0x2) = CONST 
    0x5f1: v5f1 = DIV v5ed, v5ee(0x2)
    0x5f3: v5f3(0x1f) = CONST 
    0x5f5: v5f5 = ADD v5f3(0x1f), v5f1
    0x5f6: v5f6(0x20) = CONST 
    0x5fa: v5fa = DIV v5f5, v5f6(0x20)
    0x5fb: v5fb = MUL v5fa, v5f6(0x20)
    0x5fc: v5fc(0x20) = CONST 
    0x5fe: v5fe = ADD v5fc(0x20), v5fb
    0x5ff: v5ff(0x40) = CONST 
    0x601: v601 = MLOAD v5ff(0x40)
    0x604: v604 = ADD v601, v5fe
    0x605: v605(0x40) = CONST 
    0x607: MSTORE v605(0x40), v604
    0x60e: MSTORE v601, v5f1
    0x60f: v60f(0x20) = CONST 
    0x611: v611 = ADD v60f(0x20), v601
    0x614: v614 = SLOAD v5dd(0x0)
    0x615: v615(0x1) = CONST 
    0x618: v618(0x1) = CONST 
    0x61a: v61a = AND v618(0x1), v614
    0x61b: v61b = ISZERO v61a
    0x61c: v61c(0x100) = CONST 
    0x61f: v61f = MUL v61c(0x100), v61b
    0x620: v620 = SUB v61f, v615(0x1)
    0x621: v621 = AND v620, v614
    0x622: v622(0x2) = CONST 
    0x625: v625 = DIV v621, v622(0x2)
    0x627: v627 = ISZERO v625
    0x628: v628(0x10ca4) = CONST 
    0x62b: JUMPI v628(0x10ca4), v627

    Begin block 0x62c
    prev=[0x5dc], succ=[0x634, 0x647]
    =================================
    0x62d: v62d(0x1f) = CONST 
    0x62f: v62f = LT v62d(0x1f), v625
    0x630: v630(0x647) = CONST 
    0x633: JUMPI v630(0x647), v62f

    Begin block 0x634
    prev=[0x62c], succ=[0x10ccb]
    =================================
    0x634: v634(0x100) = CONST 
    0x639: v639 = SLOAD v5dd(0x0)
    0x63a: v63a = DIV v639, v634(0x100)
    0x63b: v63b = MUL v63a, v634(0x100)
    0x63d: MSTORE v611, v63b
    0x63f: v63f(0x20) = CONST 
    0x641: v641 = ADD v63f(0x20), v611
    0x643: v643(0x10ccb) = CONST 
    0x646: JUMP v643(0x10ccb)

    Begin block 0x10ccb
    prev=[0x634], succ=[]
    =================================
    0x10cd2: RETURNPRIVATE v5dcarg0, v601, v5dcarg0

    Begin block 0x647
    prev=[0x62c], succ=[0x655]
    =================================
    0x649: v649 = ADD v611, v625
    0x64c: v64c(0x0) = CONST 
    0x64e: MSTORE v64c(0x0), v5dd(0x0)
    0x64f: v64f(0x20) = CONST 
    0x651: v651(0x0) = CONST 
    0x653: v653 = SHA3 v651(0x0), v64f(0x20)
    0x4a22: v4a22(0x655) = CONST 
    0x4a42: JUMP v4a22(0x655)

    Begin block 0x655
    prev=[0x647, 0x655], succ=[0x655, 0x669]
    =================================
    0x655_0x0: v655_0 = PHI v611, v661
    0x655_0x1: v655_1 = PHI v653, v65d
    0x657: v657 = SLOAD v655_1
    0x659: MSTORE v655_0, v657
    0x65b: v65b(0x1) = CONST 
    0x65d: v65d = ADD v65b(0x1), v655_1
    0x65f: v65f(0x20) = CONST 
    0x661: v661 = ADD v65f(0x20), v655_0
    0x664: v664 = GT v649, v661
    0x665: v665(0x655) = CONST 
    0x668: JUMPI v665(0x655), v664

    Begin block 0x669
    prev=[0x655], succ=[0x10d67]
    =================================
    0x66b: v66b = SUB v661, v649
    0x66c: v66c(0x1f) = CONST 
    0x66e: v66e = AND v66c(0x1f), v66b
    0x670: v670 = ADD v649, v66e
    0x5422: v5422(0x10d67) = CONST 
    0x5442: JUMP v5422(0x10d67)

    Begin block 0x10d67
    prev=[0x669], succ=[]
    =================================
    0x10d6e: RETURNPRIVATE v5dcarg0, v601, v5dcarg0

    Begin block 0x10ca4
    prev=[0x5dc], succ=[]
    =================================
    0x10cab: RETURNPRIVATE v5dcarg0, v601, v5dcarg0

}

function 0x67a(v67aarg0, v67aarg1, v67aarg2) private {
    Begin block 0x67a
    prev=[], succ=[]
    =================================
    0x67b: v67b(0x0) = CONST 
    0x67e: v67e(0xa) = CONST 
    0x680: v680(0x0) = CONST 
    0x682: v682 = CALLER 
    0x683: v683(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x698: v698 = AND v683(0xffffffffffffffffffffffffffffffffffffffff), v682
    0x699: v699(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ae: v6ae = AND v699(0xffffffffffffffffffffffffffffffffffffffff), v698
    0x6b0: MSTORE v680(0x0), v6ae
    0x6b1: v6b1(0x20) = CONST 
    0x6b3: v6b3(0x20) = ADD v6b1(0x20), v680(0x0)
    0x6b6: MSTORE v6b3(0x20), v67e(0xa)
    0x6b7: v6b7(0x20) = CONST 
    0x6b9: v6b9(0x40) = ADD v6b7(0x20), v6b3(0x20)
    0x6ba: v6ba(0x0) = CONST 
    0x6bc: v6bc = SHA3 v6ba(0x0), v6b9(0x40)
    0x6bd: v6bd(0x0) = CONST 
    0x6c0: v6c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6d5: v6d5 = AND v6c0(0xffffffffffffffffffffffffffffffffffffffff), v67aarg1
    0x6d6: v6d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6eb: v6eb = AND v6d6(0xffffffffffffffffffffffffffffffffffffffff), v6d5
    0x6ed: MSTORE v6bd(0x0), v6eb
    0x6ee: v6ee(0x20) = CONST 
    0x6f0: v6f0(0x20) = ADD v6ee(0x20), v6bd(0x0)
    0x6f3: MSTORE v6f0(0x20), v6bc
    0x6f4: v6f4(0x20) = CONST 
    0x6f6: v6f6(0x40) = ADD v6f4(0x20), v6f0(0x20)
    0x6f7: v6f7(0x0) = CONST 
    0x6f9: v6f9 = SHA3 v6f7(0x0), v6f6(0x40)
    0x6fc: SSTORE v6f9, v67aarg0
    0x6fe: v6fe(0x1) = CONST 
    0x706: RETURNPRIVATE v67aarg2, v6fe(0x1)

}

function 0x84d(v84darg0) private {
    Begin block 0x84d
    prev=[], succ=[0x917, 0x920]
    =================================
    0x84e: v84e(0x0) = CONST 
    0x851: v851 = CALLER 
    0x854: v854(0xb) = CONST 
    0x856: v856(0x0) = CONST 
    0x859: v859(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86e: v86e = AND v859(0xffffffffffffffffffffffffffffffffffffffff), v851
    0x86f: v86f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x884: v884 = AND v86f(0xffffffffffffffffffffffffffffffffffffffff), v86e
    0x886: MSTORE v856(0x0), v884
    0x887: v887(0x20) = CONST 
    0x889: v889(0x20) = ADD v887(0x20), v856(0x0)
    0x88c: MSTORE v889(0x20), v854(0xb)
    0x88d: v88d(0x20) = CONST 
    0x88f: v88f(0x40) = ADD v88d(0x20), v889(0x20)
    0x890: v890(0x0) = CONST 
    0x892: v892 = SHA3 v890(0x0), v88f(0x40)
    0x893: v893 = SLOAD v892
    0x896: v896(0x0) = CONST 
    0x898: v898(0xb) = CONST 
    0x89a: v89a(0x0) = CONST 
    0x89d: v89d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b2: v8b2 = AND v89d(0xffffffffffffffffffffffffffffffffffffffff), v851
    0x8b3: v8b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c8: v8c8 = AND v8b3(0xffffffffffffffffffffffffffffffffffffffff), v8b2
    0x8ca: MSTORE v89a(0x0), v8c8
    0x8cb: v8cb(0x20) = CONST 
    0x8cd: v8cd(0x20) = ADD v8cb(0x20), v89a(0x0)
    0x8d0: MSTORE v8cd(0x20), v898(0xb)
    0x8d1: v8d1(0x20) = CONST 
    0x8d3: v8d3(0x40) = ADD v8d1(0x20), v8cd(0x20)
    0x8d4: v8d4(0x0) = CONST 
    0x8d6: v8d6 = SHA3 v8d4(0x0), v8d3(0x40)
    0x8d9: SSTORE v8d6, v896(0x0)
    0x8dc: v8dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f1: v8f1 = AND v8dc(0xffffffffffffffffffffffffffffffffffffffff), v851
    0x8f2: v8f2(0x8fc) = CONST 
    0x8f8: v8f8 = ISZERO v893
    0x8f9: v8f9 = MUL v8f8, v8f2(0x8fc)
    0x8fb: v8fb(0x40) = CONST 
    0x8fd: v8fd = MLOAD v8fb(0x40)
    0x8fe: v8fe(0x0) = CONST 
    0x900: v900(0x40) = CONST 
    0x902: v902 = MLOAD v900(0x40)
    0x905: v905 = SUB v8fd, v902
    0x90a: v90a = CALL v8f9, v8f1, v893, v902, v905, v902, v8fe(0x0)
    0x910: v910 = ISZERO v90a
    0x912: v912 = ISZERO v910
    0x913: v913(0x920) = CONST 
    0x916: JUMPI v913(0x920), v912

    Begin block 0x917
    prev=[0x84d], succ=[]
    =================================
    0x917: v917 = RETURNDATASIZE 
    0x918: v918(0x0) = CONST 
    0x91b: RETURNDATACOPY v918(0x0), v918(0x0), v917
    0x91c: v91c = RETURNDATASIZE 
    0x91d: v91d(0x0) = CONST 
    0x91f: REVERT v91d(0x0), v91c

    Begin block 0x920
    prev=[0x84d], succ=[]
    =================================
    0x924: RETURNPRIVATE v84darg0

}

function 0xa55(va55arg0) private {
    Begin block 0xa55
    prev=[], succ=[0xaa5, 0x10cf2]
    =================================
    0xa56: va56(0x1) = CONST 
    0xa59: va59 = SLOAD va56(0x1)
    0xa5a: va5a(0x1) = CONST 
    0xa5d: va5d(0x1) = CONST 
    0xa5f: va5f = AND va5d(0x1), va59
    0xa60: va60 = ISZERO va5f
    0xa61: va61(0x100) = CONST 
    0xa64: va64 = MUL va61(0x100), va60
    0xa65: va65 = SUB va64, va5a(0x1)
    0xa66: va66 = AND va65, va59
    0xa67: va67(0x2) = CONST 
    0xa6a: va6a = DIV va66, va67(0x2)
    0xa6c: va6c(0x1f) = CONST 
    0xa6e: va6e = ADD va6c(0x1f), va6a
    0xa6f: va6f(0x20) = CONST 
    0xa73: va73 = DIV va6e, va6f(0x20)
    0xa74: va74 = MUL va73, va6f(0x20)
    0xa75: va75(0x20) = CONST 
    0xa77: va77 = ADD va75(0x20), va74
    0xa78: va78(0x40) = CONST 
    0xa7a: va7a = MLOAD va78(0x40)
    0xa7d: va7d = ADD va7a, va77
    0xa7e: va7e(0x40) = CONST 
    0xa80: MSTORE va7e(0x40), va7d
    0xa87: MSTORE va7a, va6a
    0xa88: va88(0x20) = CONST 
    0xa8a: va8a = ADD va88(0x20), va7a
    0xa8d: va8d = SLOAD va56(0x1)
    0xa8e: va8e(0x1) = CONST 
    0xa91: va91(0x1) = CONST 
    0xa93: va93 = AND va91(0x1), va8d
    0xa94: va94 = ISZERO va93
    0xa95: va95(0x100) = CONST 
    0xa98: va98 = MUL va95(0x100), va94
    0xa99: va99 = SUB va98, va8e(0x1)
    0xa9a: va9a = AND va99, va8d
    0xa9b: va9b(0x2) = CONST 
    0xa9e: va9e = DIV va9a, va9b(0x2)
    0xaa0: vaa0 = ISZERO va9e
    0xaa1: vaa1(0x10cf2) = CONST 
    0xaa4: JUMPI vaa1(0x10cf2), vaa0

    Begin block 0xaa5
    prev=[0xa55], succ=[0xaad, 0xac0]
    =================================
    0xaa6: vaa6(0x1f) = CONST 
    0xaa8: vaa8 = LT vaa6(0x1f), va9e
    0xaa9: vaa9(0xac0) = CONST 
    0xaac: JUMPI vaa9(0xac0), vaa8

    Begin block 0xaad
    prev=[0xaa5], succ=[0x10d19]
    =================================
    0xaad: vaad(0x100) = CONST 
    0xab2: vab2 = SLOAD va56(0x1)
    0xab3: vab3 = DIV vab2, vaad(0x100)
    0xab4: vab4 = MUL vab3, vaad(0x100)
    0xab6: MSTORE va8a, vab4
    0xab8: vab8(0x20) = CONST 
    0xaba: vaba = ADD vab8(0x20), va8a
    0xabc: vabc(0x10d19) = CONST 
    0xabf: JUMP vabc(0x10d19)

    Begin block 0x10d19
    prev=[0xaad], succ=[]
    =================================
    0x10d20: RETURNPRIVATE va55arg0, va7a, va55arg0

    Begin block 0xac0
    prev=[0xaa5], succ=[0xace]
    =================================
    0xac2: vac2 = ADD va8a, va9e
    0xac5: vac5(0x0) = CONST 
    0xac7: MSTORE vac5(0x0), va56(0x1)
    0xac8: vac8(0x20) = CONST 
    0xaca: vaca(0x0) = CONST 
    0xacc: vacc = SHA3 vaca(0x0), vac8(0x20)
    0x5e22: v5e22(0xace) = CONST 
    0x5e42: JUMP v5e22(0xace)

    Begin block 0xace
    prev=[0xac0, 0xace], succ=[0xace, 0xae2]
    =================================
    0xace_0x0: vace_0 = PHI va8a, vada
    0xace_0x1: vace_1 = PHI vacc, vad6
    0xad0: vad0 = SLOAD vace_1
    0xad2: MSTORE vace_0, vad0
    0xad4: vad4(0x1) = CONST 
    0xad6: vad6 = ADD vad4(0x1), vace_1
    0xad8: vad8(0x20) = CONST 
    0xada: vada = ADD vad8(0x20), vace_0
    0xadd: vadd = GT vac2, vada
    0xade: vade(0xace) = CONST 
    0xae1: JUMPI vade(0xace), vadd

    Begin block 0xae2
    prev=[0xace], succ=[0x10d8e]
    =================================
    0xae4: vae4 = SUB vada, vac2
    0xae5: vae5(0x1f) = CONST 
    0xae7: vae7 = AND vae5(0x1f), vae4
    0xae9: vae9 = ADD vac2, vae7
    0x6822: v6822(0x10d8e) = CONST 
    0x6842: JUMP v6822(0x10d8e)

    Begin block 0x10d8e
    prev=[0xae2], succ=[]
    =================================
    0x10d95: RETURNPRIVATE va55arg0, va7a, va55arg0

    Begin block 0x10cf2
    prev=[0xa55], succ=[]
    =================================
    0x10cf9: RETURNPRIVATE va55arg0, va7a, va55arg0

}

function 0xaf3(vaf3arg0) private {
    Begin block 0xaf3
    prev=[], succ=[0xfd0]
    =================================
    0xaf4: vaf4(0x0) = CONST 
    0xaf6: vaf6(0xafe) = CONST 
    0xaf9: vaf9 = CALLVALUE 
    0xafa: vafa(0xfd0) = CONST 
    0xafd: JUMP vafa(0xfd0)

    Begin block 0xfd0
    prev=[0xaf3], succ=[0x10b3]
    =================================
    0xfd1: vfd1(0x0) = CONST 
    0xfd4: vfd4(0xfdc) = CONST 
    0xfd8: vfd8(0x10b3) = CONST 
    0xfdb: JUMP vfd8(0x10b3)

    Begin block 0x10b3
    prev=[0xfd0], succ=[0x10d0]
    =================================
    0x10b4: v10b4(0x0) = CONST 
    0x10b7: v10b7(0x64) = CONST 
    0x10b9: v10b9(0x10c4) = CONST 
    0x10bd: v10bd(0x8) = CONST 
    0x10bf: v10bf = SLOAD v10bd(0x8)
    0x10c0: v10c0(0x10d0) = CONST 
    0x10c3: JUMP v10c0(0x10d0)

    Begin block 0x10d0
    prev=[0x10b3], succ=[0x10dd, 0x10de]
    =================================
    0x10d1: v10d1(0x0) = CONST 
    0x10d7: v10d7 = ISZERO v10bf
    0x10d8: v10d8 = ISZERO v10d7
    0x10d9: v10d9(0x10de) = CONST 
    0x10dc: JUMPI v10d9(0x10de), v10d8

    Begin block 0x10dd
    prev=[0x10d0], succ=[]
    =================================
    0x10dd: THROW 

    Begin block 0x10de
    prev=[0x10d0], succ=[0x10c4]
    =================================
    0x10df: v10df = DIV vaf9, v10bf
    0x10ea: JUMP v10b9(0x10c4)

    Begin block 0x10c4
    prev=[0x10de], succ=[0xfdc]
    =================================
    0x10c5: v10c5 = MUL v10df, v10b7(0x64)
    0x10cf: JUMP vfd4(0xfdc)

    Begin block 0xfdc
    prev=[0x10c4], succ=[0xafe]
    =================================
    0xfe0: vfe0(0x9) = CONST 
    0xfe2: vfe2(0x0) = CONST 
    0xfe4: vfe4 = CALLER 
    0xfe5: vfe5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xffa: vffa = AND vfe5(0xffffffffffffffffffffffffffffffffffffffff), vfe4
    0xffb: vffb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1010: v1010 = AND vffb(0xffffffffffffffffffffffffffffffffffffffff), vffa
    0x1012: MSTORE vfe2(0x0), v1010
    0x1013: v1013(0x20) = CONST 
    0x1015: v1015(0x20) = ADD v1013(0x20), vfe2(0x0)
    0x1018: MSTORE v1015(0x20), vfe0(0x9)
    0x1019: v1019(0x20) = CONST 
    0x101b: v101b(0x40) = ADD v1019(0x20), v1015(0x20)
    0x101c: v101c(0x0) = CONST 
    0x101e: v101e = SHA3 v101c(0x0), v101b(0x40)
    0x101f: v101f(0x0) = CONST 
    0x1023: v1023 = SLOAD v101e
    0x1024: v1024 = ADD v1023, v10c5
    0x102a: SSTORE v101e, v1024
    0x102d: v102d(0xb) = CONST 
    0x102f: v102f(0x0) = CONST 
    0x1031: v1031(0x4) = CONST 
    0x1033: v1033(0x0) = CONST 
    0x1036: v1036 = SLOAD v1031(0x4)
    0x1038: v1038(0x100) = CONST 
    0x103b: v103b(0x1) = EXP v1038(0x100), v1033(0x0)
    0x103d: v103d = DIV v1036, v103b(0x1)
    0x103e: v103e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1053: v1053 = AND v103e(0xffffffffffffffffffffffffffffffffffffffff), v103d
    0x1054: v1054(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1069: v1069 = AND v1054(0xffffffffffffffffffffffffffffffffffffffff), v1053
    0x106a: v106a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x107f: v107f = AND v106a(0xffffffffffffffffffffffffffffffffffffffff), v1069
    0x1081: MSTORE v102f(0x0), v107f
    0x1082: v1082(0x20) = CONST 
    0x1084: v1084(0x20) = ADD v1082(0x20), v102f(0x0)
    0x1087: MSTORE v1084(0x20), v102d(0xb)
    0x1088: v1088(0x20) = CONST 
    0x108a: v108a(0x40) = ADD v1088(0x20), v1084(0x20)
    0x108b: v108b(0x0) = CONST 
    0x108d: v108d = SHA3 v108b(0x0), v108a(0x40)
    0x108e: v108e(0x0) = CONST 
    0x1092: v1092 = SLOAD v108d
    0x1093: v1093 = ADD v1092, vaf9
    0x1099: SSTORE v108d, v1093
    0x109c: v109c(0x3) = CONST 
    0x109e: v109e(0x0) = CONST 
    0x10a2: v10a2 = SLOAD v109c(0x3)
    0x10a3: v10a3 = ADD v10a2, v10c5
    0x10a9: SSTORE v109c(0x3), v10a3
    0x10b2: JUMP vaf6(0xafe)

    Begin block 0xafe
    prev=[0xfdc], succ=[]
    =================================
    0xb01: RETURNPRIVATE vaf3arg0, vaf4(0x0)

}

function 0xb02(vb02arg0, vb02arg1, vb02arg2) private {
    Begin block 0xb02
    prev=[], succ=[0xb0d]
    =================================
    0xb03: vb03(0xb0d) = CONST 
    0xb06: vb06 = CALLER 
    0xb09: vb09(0xcb9) = CONST 
    0xb0c: CALLPRIVATE vb09(0xcb9), vb02arg0, vb02arg1, vb06, vb03(0xb0d)

    Begin block 0xb0d
    prev=[0xb02], succ=[]
    =================================
    0xb10: RETURNPRIVATE vb02arg2

}

function 0xb11(vb11arg0, vb11arg1, vb11arg2, vb11arg3) private {
    Begin block 0xb11
    prev=[], succ=[0xb21]
    =================================
    0xb12: vb12(0x0) = CONST 
    0xb18: vb18(0xb21) = CONST 
    0xb1d: vb1d(0x67a) = CONST 
    0xb20: vb20_0 = CALLPRIVATE vb1d(0x67a), vb11arg1, vb11arg2, vb18(0xb21)

    Begin block 0xb21
    prev=[0xb11], succ=[0xb27, 0xc8b]
    =================================
    0xb22: vb22 = ISZERO vb20_0
    0xb23: vb23(0xc8b) = CONST 
    0xb26: JUMPI vb23(0xc8b), vb22

    Begin block 0xb27
    prev=[0xb21], succ=[0xc00]
    =================================
    0xb28: vb28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3d: vb3d = AND vb28(0xffffffffffffffffffffffffffffffffffffffff), vb11arg2
    0xb3e: vb3e(0x8f4ffcb1) = CONST 
    0xb43: vb43 = CALLER 
    0xb45: vb45 = ADDRESS 
    0xb47: vb47(0x40) = CONST 
    0xb49: vb49 = MLOAD vb47(0x40)
    0xb4b: vb4b(0xffffffff) = CONST 
    0xb50: vb50(0x8f4ffcb1) = AND vb4b(0xffffffff), vb3e(0x8f4ffcb1)
    0xb51: vb51(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xb6f: vb6f(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL vb51(0x100000000000000000000000000000000000000000000000000000000), vb50(0x8f4ffcb1)
    0xb71: MSTORE vb49, vb6f(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0xb72: vb72(0x4) = CONST 
    0xb74: vb74 = ADD vb72(0x4), vb49
    0xb77: vb77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8c: vb8c = AND vb77(0xffffffffffffffffffffffffffffffffffffffff), vb43
    0xb8d: vb8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba2: vba2 = AND vb8d(0xffffffffffffffffffffffffffffffffffffffff), vb8c
    0xba4: MSTORE vb74, vba2
    0xba5: vba5(0x20) = CONST 
    0xba7: vba7 = ADD vba5(0x20), vb74
    0xbaa: MSTORE vba7, vb11arg1
    0xbab: vbab(0x20) = CONST 
    0xbad: vbad = ADD vbab(0x20), vba7
    0xbaf: vbaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc4: vbc4 = AND vbaf(0xffffffffffffffffffffffffffffffffffffffff), vb45
    0xbc5: vbc5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbda: vbda = AND vbc5(0xffffffffffffffffffffffffffffffffffffffff), vbc4
    0xbdc: MSTORE vbad, vbda
    0xbdd: vbdd(0x20) = CONST 
    0xbdf: vbdf = ADD vbdd(0x20), vbad
    0xbe1: vbe1(0x20) = CONST 
    0xbe3: vbe3 = ADD vbe1(0x20), vbdf
    0xbe6: vbe6 = SUB vbe3, vb74
    0xbe8: MSTORE vbdf, vbe6
    0xbec: vbec = MLOAD vb11arg0
    0xbee: MSTORE vbe3, vbec
    0xbef: vbef(0x20) = CONST 
    0xbf1: vbf1 = ADD vbef(0x20), vbe3
    0xbf5: vbf5 = MLOAD vb11arg0
    0xbf7: vbf7(0x20) = CONST 
    0xbf9: vbf9 = ADD vbf7(0x20), vb11arg0
    0xbfe: vbfe(0x0) = CONST 
    0x7222: v7222(0xc00) = CONST 
    0x7242: JUMP v7222(0xc00)

    Begin block 0xc00
    prev=[0xb27, 0xc09], succ=[0xc09, 0xc1b]
    =================================
    0xc00_0x0: vc00_0 = PHI vbfe(0x0), vc14
    0xc03: vc03 = LT vc00_0, vbf5
    0xc04: vc04 = ISZERO vc03
    0xc05: vc05(0xc1b) = CONST 
    0xc08: JUMPI vc05(0xc1b), vc04

    Begin block 0xc09
    prev=[0xc00], succ=[0xc00]
    =================================
    0xc09_0x0: vc09_0 = PHI vbfe(0x0), vc14
    0xc0b: vc0b = ADD vbf9, vc09_0
    0xc0c: vc0c = MLOAD vc0b
    0xc0f: vc0f = ADD vbf1, vc09_0
    0xc10: MSTORE vc0f, vc0c
    0xc11: vc11(0x20) = CONST 
    0xc14: vc14 = ADD vc09_0, vc11(0x20)
    0xc17: vc17(0xc00) = CONST 
    0xc1a: JUMP vc17(0xc00)

    Begin block 0xc1b
    prev=[0xc00], succ=[0xc2f, 0xc48]
    =================================
    0xc24: vc24 = ADD vbf5, vbf1
    0xc26: vc26(0x1f) = CONST 
    0xc28: vc28 = AND vc26(0x1f), vbf5
    0xc2a: vc2a = ISZERO vc28
    0xc2b: vc2b(0xc48) = CONST 
    0xc2e: JUMPI vc2b(0xc48), vc2a

    Begin block 0xc2f
    prev=[0xc1b], succ=[0xc48]
    =================================
    0xc31: vc31 = SUB vc24, vc28
    0xc33: vc33 = MLOAD vc31
    0xc34: vc34(0x1) = CONST 
    0xc37: vc37(0x20) = CONST 
    0xc39: vc39 = SUB vc37(0x20), vc28
    0xc3a: vc3a(0x100) = CONST 
    0xc3d: vc3d = EXP vc3a(0x100), vc39
    0xc3e: vc3e = SUB vc3d, vc34(0x1)
    0xc3f: vc3f = NOT vc3e
    0xc40: vc40 = AND vc3f, vc33
    0xc42: MSTORE vc31, vc40
    0xc43: vc43(0x20) = CONST 
    0xc45: vc45 = ADD vc43(0x20), vc31
    0x7c22: v7c22(0xc48) = CONST 
    0x7c42: JUMP v7c22(0xc48)

    Begin block 0xc48
    prev=[0xc1b, 0xc2f], succ=[0xc66, 0xc6a]
    =================================
    0xc48_0x1: vc48_1 = PHI vc24, vc45
    0xc51: vc51(0x0) = CONST 
    0xc53: vc53(0x40) = CONST 
    0xc55: vc55 = MLOAD vc53(0x40)
    0xc58: vc58 = SUB vc48_1, vc55
    0xc5a: vc5a(0x0) = CONST 
    0xc5e: vc5e = EXTCODESIZE vb3d
    0xc5f: vc5f = ISZERO vc5e
    0xc61: vc61 = ISZERO vc5f
    0xc62: vc62(0xc6a) = CONST 
    0xc65: JUMPI vc62(0xc6a), vc61

    Begin block 0xc66
    prev=[0xc48], succ=[]
    =================================
    0xc66: vc66(0x0) = CONST 
    0xc69: REVERT vc66(0x0), vc66(0x0)

    Begin block 0xc6a
    prev=[0xc48], succ=[0xc75, 0xc7e]
    =================================
    0xc6c: vc6c = GAS 
    0xc6d: vc6d = CALL vc6c, vb3d, vc5a(0x0), vc55, vc58, vc55, vc51(0x0)
    0xc6e: vc6e = ISZERO vc6d
    0xc70: vc70 = ISZERO vc6e
    0xc71: vc71(0xc7e) = CONST 
    0xc74: JUMPI vc71(0xc7e), vc70

    Begin block 0xc75
    prev=[0xc6a], succ=[]
    =================================
    0xc75: vc75 = RETURNDATASIZE 
    0xc76: vc76(0x0) = CONST 
    0xc79: RETURNDATACOPY vc76(0x0), vc76(0x0), vc75
    0xc7a: vc7a = RETURNDATASIZE 
    0xc7b: vc7b(0x0) = CONST 
    0xc7d: REVERT vc7b(0x0), vc7a

    Begin block 0xc7e
    prev=[0xc6a], succ=[0x10d40]
    =================================
    0xc83: vc83(0x1) = CONST 
    0xc87: vc87(0x10d40) = CONST 
    0xc8a: JUMP vc87(0x10d40)

    Begin block 0x10d40
    prev=[0xc7e], succ=[]
    =================================
    0x10d47: RETURNPRIVATE vb11arg3, vc83(0x1)

    Begin block 0xc8b
    prev=[0xb21], succ=[0x10db5]
    =================================
    0x8622: v8622(0x10db5) = CONST 
    0x8642: JUMP v8622(0x10db5)

    Begin block 0x10db5
    prev=[0xc8b], succ=[]
    =================================
    0x10dbc: RETURNPRIVATE vb11arg3, vb12(0x0)

}

function 0xcb9(vcb9arg0, vcb9arg1, vcb9arg2, vcb9arg3) private {
    Begin block 0xcb9
    prev=[], succ=[0xcdc, 0xce0]
    =================================
    0xcba: vcba(0x0) = CONST 
    0xcbe: vcbe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd3: vcd3 = AND vcbe(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg1
    0xcd4: vcd4 = EQ vcd3, vcba(0x0)
    0xcd5: vcd5 = ISZERO vcd4
    0xcd6: vcd6 = ISZERO vcd5
    0xcd7: vcd7 = ISZERO vcd6
    0xcd8: vcd8(0xce0) = CONST 
    0xcdb: JUMPI vcd8(0xce0), vcd7

    Begin block 0xcdc
    prev=[0xcb9], succ=[]
    =================================
    0xcdc: vcdc(0x0) = CONST 
    0xcdf: REVERT vcdc(0x0), vcdc(0x0)

    Begin block 0xce0
    prev=[0xcb9], succ=[0xd2a, 0xd2e]
    =================================
    0xce2: vce2(0x9) = CONST 
    0xce4: vce4(0x0) = CONST 
    0xce7: vce7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfc: vcfc = AND vce7(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg2
    0xcfd: vcfd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd12: vd12 = AND vcfd(0xffffffffffffffffffffffffffffffffffffffff), vcfc
    0xd14: MSTORE vce4(0x0), vd12
    0xd15: vd15(0x20) = CONST 
    0xd17: vd17(0x20) = ADD vd15(0x20), vce4(0x0)
    0xd1a: MSTORE vd17(0x20), vce2(0x9)
    0xd1b: vd1b(0x20) = CONST 
    0xd1d: vd1d(0x40) = ADD vd1b(0x20), vd17(0x20)
    0xd1e: vd1e(0x0) = CONST 
    0xd20: vd20 = SHA3 vd1e(0x0), vd1d(0x40)
    0xd21: vd21 = SLOAD vd20
    0xd22: vd22 = LT vd21, vcb9arg0
    0xd23: vd23 = ISZERO vd22
    0xd24: vd24 = ISZERO vd23
    0xd25: vd25 = ISZERO vd24
    0xd26: vd26(0xd2e) = CONST 
    0xd29: JUMPI vd26(0xd2e), vd25

    Begin block 0xd2a
    prev=[0xce0], succ=[]
    =================================
    0xd2a: vd2a(0x0) = CONST 
    0xd2d: REVERT vd2a(0x0), vd2a(0x0)

    Begin block 0xd2e
    prev=[0xce0], succ=[0xdb9, 0xdbd]
    =================================
    0xd2f: vd2f(0x9) = CONST 
    0xd31: vd31(0x0) = CONST 
    0xd34: vd34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd49: vd49 = AND vd34(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg1
    0xd4a: vd4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5f: vd5f = AND vd4a(0xffffffffffffffffffffffffffffffffffffffff), vd49
    0xd61: MSTORE vd31(0x0), vd5f
    0xd62: vd62(0x20) = CONST 
    0xd64: vd64(0x20) = ADD vd62(0x20), vd31(0x0)
    0xd67: MSTORE vd64(0x20), vd2f(0x9)
    0xd68: vd68(0x20) = CONST 
    0xd6a: vd6a(0x40) = ADD vd68(0x20), vd64(0x20)
    0xd6b: vd6b(0x0) = CONST 
    0xd6d: vd6d = SHA3 vd6b(0x0), vd6a(0x40)
    0xd6e: vd6e = SLOAD vd6d
    0xd70: vd70(0x9) = CONST 
    0xd72: vd72(0x0) = CONST 
    0xd75: vd75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8a: vd8a = AND vd75(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg1
    0xd8b: vd8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda0: vda0 = AND vd8b(0xffffffffffffffffffffffffffffffffffffffff), vd8a
    0xda2: MSTORE vd72(0x0), vda0
    0xda3: vda3(0x20) = CONST 
    0xda5: vda5(0x20) = ADD vda3(0x20), vd72(0x0)
    0xda8: MSTORE vda5(0x20), vd70(0x9)
    0xda9: vda9(0x20) = CONST 
    0xdab: vdab(0x40) = ADD vda9(0x20), vda5(0x20)
    0xdac: vdac(0x0) = CONST 
    0xdae: vdae = SHA3 vdac(0x0), vdab(0x40)
    0xdaf: vdaf = SLOAD vdae
    0xdb0: vdb0 = ADD vdaf, vcb9arg0
    0xdb1: vdb1 = LT vdb0, vd6e
    0xdb2: vdb2 = ISZERO vdb1
    0xdb3: vdb3 = ISZERO vdb2
    0xdb4: vdb4 = ISZERO vdb3
    0xdb5: vdb5(0xdbd) = CONST 
    0xdb8: JUMPI vdb5(0xdbd), vdb4

    Begin block 0xdb9
    prev=[0xd2e], succ=[]
    =================================
    0xdb9: vdb9(0x0) = CONST 
    0xdbc: REVERT vdb9(0x0), vdb9(0x0)

    Begin block 0xdbd
    prev=[0xd2e], succ=[0xfc9, 0xfca]
    =================================
    0xdbe: vdbe(0x9) = CONST 
    0xdc0: vdc0(0x0) = CONST 
    0xdc3: vdc3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd8: vdd8 = AND vdc3(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg1
    0xdd9: vdd9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdee: vdee = AND vdd9(0xffffffffffffffffffffffffffffffffffffffff), vdd8
    0xdf0: MSTORE vdc0(0x0), vdee
    0xdf1: vdf1(0x20) = CONST 
    0xdf3: vdf3(0x20) = ADD vdf1(0x20), vdc0(0x0)
    0xdf6: MSTORE vdf3(0x20), vdbe(0x9)
    0xdf7: vdf7(0x20) = CONST 
    0xdf9: vdf9(0x40) = ADD vdf7(0x20), vdf3(0x20)
    0xdfa: vdfa(0x0) = CONST 
    0xdfc: vdfc = SHA3 vdfa(0x0), vdf9(0x40)
    0xdfd: vdfd = SLOAD vdfc
    0xdfe: vdfe(0x9) = CONST 
    0xe00: ve00(0x0) = CONST 
    0xe03: ve03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe18: ve18 = AND ve03(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg2
    0xe19: ve19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe2e: ve2e = AND ve19(0xffffffffffffffffffffffffffffffffffffffff), ve18
    0xe30: MSTORE ve00(0x0), ve2e
    0xe31: ve31(0x20) = CONST 
    0xe33: ve33(0x20) = ADD ve31(0x20), ve00(0x0)
    0xe36: MSTORE ve33(0x20), vdfe(0x9)
    0xe37: ve37(0x20) = CONST 
    0xe39: ve39(0x40) = ADD ve37(0x20), ve33(0x20)
    0xe3a: ve3a(0x0) = CONST 
    0xe3c: ve3c = SHA3 ve3a(0x0), ve39(0x40)
    0xe3d: ve3d = SLOAD ve3c
    0xe3e: ve3e = ADD ve3d, vdfd
    0xe42: ve42(0x9) = CONST 
    0xe44: ve44(0x0) = CONST 
    0xe47: ve47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5c: ve5c = AND ve47(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg2
    0xe5d: ve5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe72: ve72 = AND ve5d(0xffffffffffffffffffffffffffffffffffffffff), ve5c
    0xe74: MSTORE ve44(0x0), ve72
    0xe75: ve75(0x20) = CONST 
    0xe77: ve77(0x20) = ADD ve75(0x20), ve44(0x0)
    0xe7a: MSTORE ve77(0x20), ve42(0x9)
    0xe7b: ve7b(0x20) = CONST 
    0xe7d: ve7d(0x40) = ADD ve7b(0x20), ve77(0x20)
    0xe7e: ve7e(0x0) = CONST 
    0xe80: ve80 = SHA3 ve7e(0x0), ve7d(0x40)
    0xe81: ve81(0x0) = CONST 
    0xe85: ve85 = SLOAD ve80
    0xe86: ve86 = SUB ve85, vcb9arg0
    0xe8c: SSTORE ve80, ve86
    0xe8f: ve8f(0x9) = CONST 
    0xe91: ve91(0x0) = CONST 
    0xe94: ve94(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea9: vea9 = AND ve94(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg1
    0xeaa: veaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xebf: vebf = AND veaa(0xffffffffffffffffffffffffffffffffffffffff), vea9
    0xec1: MSTORE ve91(0x0), vebf
    0xec2: vec2(0x20) = CONST 
    0xec4: vec4(0x20) = ADD vec2(0x20), ve91(0x0)
    0xec7: MSTORE vec4(0x20), ve8f(0x9)
    0xec8: vec8(0x20) = CONST 
    0xeca: veca(0x40) = ADD vec8(0x20), vec4(0x20)
    0xecb: vecb(0x0) = CONST 
    0xecd: vecd = SHA3 vecb(0x0), veca(0x40)
    0xece: vece(0x0) = CONST 
    0xed2: ved2 = SLOAD vecd
    0xed3: ved3 = ADD ved2, vcb9arg0
    0xed9: SSTORE vecd, ved3
    0xedc: vedc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef1: vef1 = AND vedc(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg1
    0xef3: vef3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf08: vf08 = AND vef3(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg2
    0xf09: vf09(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xf2b: vf2b(0x40) = CONST 
    0xf2d: vf2d = MLOAD vf2b(0x40)
    0xf31: MSTORE vf2d, vcb9arg0
    0xf32: vf32(0x20) = CONST 
    0xf34: vf34 = ADD vf32(0x20), vf2d
    0xf38: vf38(0x40) = CONST 
    0xf3a: vf3a = MLOAD vf38(0x40)
    0xf3d: vf3d = SUB vf34, vf3a
    0xf3f: LOG3 vf3a, vf3d, vf09(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vf08, vef1
    0xf41: vf41(0x9) = CONST 
    0xf43: vf43(0x0) = CONST 
    0xf46: vf46(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf5b: vf5b = AND vf46(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg1
    0xf5c: vf5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf71: vf71 = AND vf5c(0xffffffffffffffffffffffffffffffffffffffff), vf5b
    0xf73: MSTORE vf43(0x0), vf71
    0xf74: vf74(0x20) = CONST 
    0xf76: vf76(0x20) = ADD vf74(0x20), vf43(0x0)
    0xf79: MSTORE vf76(0x20), vf41(0x9)
    0xf7a: vf7a(0x20) = CONST 
    0xf7c: vf7c(0x40) = ADD vf7a(0x20), vf76(0x20)
    0xf7d: vf7d(0x0) = CONST 
    0xf7f: vf7f = SHA3 vf7d(0x0), vf7c(0x40)
    0xf80: vf80 = SLOAD vf7f
    0xf81: vf81(0x9) = CONST 
    0xf83: vf83(0x0) = CONST 
    0xf86: vf86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf9b: vf9b = AND vf86(0xffffffffffffffffffffffffffffffffffffffff), vcb9arg2
    0xf9c: vf9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb1: vfb1 = AND vf9c(0xffffffffffffffffffffffffffffffffffffffff), vf9b
    0xfb3: MSTORE vf83(0x0), vfb1
    0xfb4: vfb4(0x20) = CONST 
    0xfb6: vfb6(0x20) = ADD vfb4(0x20), vf83(0x0)
    0xfb9: MSTORE vfb6(0x20), vf81(0x9)
    0xfba: vfba(0x20) = CONST 
    0xfbc: vfbc(0x40) = ADD vfba(0x20), vfb6(0x20)
    0xfbd: vfbd(0x0) = CONST 
    0xfbf: vfbf = SHA3 vfbd(0x0), vfbc(0x40)
    0xfc0: vfc0 = SLOAD vfbf
    0xfc1: vfc1 = ADD vfc0, vf80
    0xfc2: vfc2 = EQ vfc1, ve3e
    0xfc3: vfc3 = ISZERO vfc2
    0xfc4: vfc4 = ISZERO vfc3
    0xfc5: vfc5(0xfca) = CONST 
    0xfc8: JUMPI vfc5(0xfca), vfc4

    Begin block 0xfc9
    prev=[0xdbd], succ=[]
    =================================
    0xfc9: THROW 

    Begin block 0xfca
    prev=[0xdbd], succ=[]
    =================================
    0xfcf: RETURNPRIVATE vcb9arg3

}

function fallback()() public {
    Begin block 0xdb
    prev=[], succ=[]
    =================================
    0xdc: vdc(0x0) = CONST 
    0xdf: REVERT vdc(0x0), vdc(0x0)

}

function name()() public {
    Begin block 0xe0
    prev=[], succ=[0xe8, 0xec]
    =================================
    0xe1: ve1 = CALLVALUE 
    0xe3: ve3 = ISZERO ve1
    0xe4: ve4(0xec) = CONST 
    0xe7: JUMPI ve4(0xec), ve3

    Begin block 0xe8
    prev=[0xe0], succ=[]
    =================================
    0xe8: ve8(0x0) = CONST 
    0xeb: REVERT ve8(0x0), ve8(0x0)

    Begin block 0xec
    prev=[0xe0], succ=[0xf5]
    =================================
    0xee: vee(0xf5) = CONST 
    0xf1: vf1(0x5dc) = CONST 
    0xf4: vf4_0, vf4_1 = CALLPRIVATE vf1(0x5dc), vee(0xf5)

    Begin block 0xf5
    prev=[0xec], succ=[0x11a]
    =================================
    0xf6: vf6(0x40) = CONST 
    0xf8: vf8 = MLOAD vf6(0x40)
    0xfb: vfb(0x20) = CONST 
    0xfd: vfd = ADD vfb(0x20), vf8
    0x100: v100 = SUB vfd, vf8
    0x102: MSTORE vf8, v100
    0x106: v106 = MLOAD vf4_0
    0x108: MSTORE vfd, v106
    0x109: v109(0x20) = CONST 
    0x10b: v10b = ADD v109(0x20), vfd
    0x10f: v10f = MLOAD vf4_0
    0x111: v111(0x20) = CONST 
    0x113: v113 = ADD v111(0x20), vf4_0
    0x118: v118(0x0) = CONST 
    0x2222: v2222(0x11a) = CONST 
    0x2242: JUMP v2222(0x11a)

    Begin block 0x11a
    prev=[0xf5, 0x123], succ=[0x123, 0x135]
    =================================
    0x11a_0x0: v11a_0 = PHI v118(0x0), v12e
    0x11d: v11d = LT v11a_0, v10f
    0x11e: v11e = ISZERO v11d
    0x11f: v11f(0x135) = CONST 
    0x122: JUMPI v11f(0x135), v11e

    Begin block 0x123
    prev=[0x11a], succ=[0x11a]
    =================================
    0x123_0x0: v123_0 = PHI v118(0x0), v12e
    0x125: v125 = ADD v113, v123_0
    0x126: v126 = MLOAD v125
    0x129: v129 = ADD v10b, v123_0
    0x12a: MSTORE v129, v126
    0x12b: v12b(0x20) = CONST 
    0x12e: v12e = ADD v123_0, v12b(0x20)
    0x131: v131(0x11a) = CONST 
    0x134: JUMP v131(0x11a)

    Begin block 0x135
    prev=[0x11a], succ=[0x149, 0x162]
    =================================
    0x13e: v13e = ADD v10f, v10b
    0x140: v140(0x1f) = CONST 
    0x142: v142 = AND v140(0x1f), v10f
    0x144: v144 = ISZERO v142
    0x145: v145(0x162) = CONST 
    0x148: JUMPI v145(0x162), v144

    Begin block 0x149
    prev=[0x135], succ=[0x162]
    =================================
    0x14b: v14b = SUB v13e, v142
    0x14d: v14d = MLOAD v14b
    0x14e: v14e(0x1) = CONST 
    0x151: v151(0x20) = CONST 
    0x153: v153 = SUB v151(0x20), v142
    0x154: v154(0x100) = CONST 
    0x157: v157 = EXP v154(0x100), v153
    0x158: v158 = SUB v157, v14e(0x1)
    0x159: v159 = NOT v158
    0x15a: v15a = AND v159, v14d
    0x15c: MSTORE v14b, v15a
    0x15d: v15d(0x20) = CONST 
    0x15f: v15f = ADD v15d(0x20), v14b
    0x2c22: v2c22(0x162) = CONST 
    0x2c42: JUMP v2c22(0x162)

    Begin block 0x162
    prev=[0x135, 0x149], succ=[]
    =================================
    0x162_0x1: v162_1 = PHI v13e, v15f
    0x168: v168(0x40) = CONST 
    0x16a: v16a = MLOAD v168(0x40)
    0x16d: v16d = SUB v162_1, v16a
    0x16f: RETURN v16a, v16d

}

