// ---- Gigahorse recovered facts ----
// Contract: b04_contract_123
// Public functions (17):
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw()  [0x3ccfd60b]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (3):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   transferAnyERC20Token(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2c664]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x21c64: v21c64(0x2c664) = CONST 
    0x21c84: JUMPI v21c64(0x2c664), v8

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
    0x1f: v1f(0xd4ee1d90) = CONST 
    0x24: v24 = GT v1f(0xd4ee1d90), v12
    0x25: v25(0x59) = CONST 
    0x28: JUMPI v25(0x59), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x34864]
    =================================
    0x2a: v2a(0xd4ee1d90) = CONST 
    0x2f: v2f = EQ v2a(0xd4ee1d90), v12
    0x22664: v22664(0x34864) = CONST 
    0x22684: JUMPI v22664(0x34864), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x35264]
    =================================
    0x35: v35(0xdc39d06d) = CONST 
    0x3a: v3a = EQ v35(0xdc39d06d), v12
    0x23064: v23064(0x35264) = CONST 
    0x23084: JUMPI v23064(0x35264), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x35c64]
    =================================
    0x40: v40(0xdd62ed3e) = CONST 
    0x45: v45 = EQ v40(0xdd62ed3e), v12
    0x23a64: v23a64(0x35c64) = CONST 
    0x23a84: JUMPI v23a64(0x35c64), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x36664]
    =================================
    0x4b: v4b(0xf2fde38b) = CONST 
    0x50: v50 = EQ v4b(0xf2fde38b), v12
    0x24464: v24464(0x36664) = CONST 
    0x24484: JUMPI v24464(0x36664), v50

    Begin block 0x55
    prev=[0x4a], succ=[]
    =================================
    0x55: v55(0xf3) = CONST 
    0x58: JUMP v55(0xf3)

    Begin block 0x36664
    prev=[0x4a], succ=[]
    =================================
    0x36684: v36684(0x72d) = CONST 
    0x366a4: CALLPRIVATE v36684(0x72d)

    Begin block 0x35c64
    prev=[0x3f], succ=[]
    =================================
    0x35c84: v35c84(0x6a8) = CONST 
    0x35ca4: CALLPRIVATE v35c84(0x6a8)

    Begin block 0x35264
    prev=[0x34], succ=[]
    =================================
    0x35284: v35284(0x635) = CONST 
    0x352a4: CALLPRIVATE v35284(0x635)

    Begin block 0x34864
    prev=[0x29], succ=[]
    =================================
    0x34884: v34884(0x5de) = CONST 
    0x348a4: CALLPRIVATE v34884(0x5de)

    Begin block 0x59
    prev=[0x1e], succ=[0x65, 0x32064]
    =================================
    0x5b: v5b(0x8da5cb5b) = CONST 
    0x60: v60 = EQ v5b(0x8da5cb5b), v12
    0x24e64: v24e64(0x32064) = CONST 
    0x24e84: JUMPI v24e64(0x32064), v60

    Begin block 0x65
    prev=[0x59], succ=[0x70, 0x32a64]
    =================================
    0x66: v66(0x95d89b41) = CONST 
    0x6b: v6b = EQ v66(0x95d89b41), v12
    0x25864: v25864(0x32a64) = CONST 
    0x25884: JUMPI v25864(0x32a64), v6b

    Begin block 0x70
    prev=[0x65], succ=[0x7b, 0x33464]
    =================================
    0x71: v71(0xa9059cbb) = CONST 
    0x76: v76 = EQ v71(0xa9059cbb), v12
    0x26264: v26264(0x33464) = CONST 
    0x26284: JUMPI v26264(0x33464), v76

    Begin block 0x7b
    prev=[0x70], succ=[0x86, 0x33e64]
    =================================
    0x7c: v7c(0xcae9ca51) = CONST 
    0x81: v81 = EQ v7c(0xcae9ca51), v12
    0x26c64: v26c64(0x33e64) = CONST 
    0x26c84: JUMPI v26c64(0x33e64), v81

    Begin block 0x86
    prev=[0x7b], succ=[]
    =================================
    0x86: v86(0xf3) = CONST 
    0x89: JUMP v86(0xf3)

    Begin block 0x33e64
    prev=[0x7b], succ=[]
    =================================
    0x33e84: v33e84(0x4d4) = CONST 
    0x33ea4: CALLPRIVATE v33e84(0x4d4)

    Begin block 0x33464
    prev=[0x70], succ=[]
    =================================
    0x33484: v33484(0x461) = CONST 
    0x334a4: CALLPRIVATE v33484(0x461)

    Begin block 0x32a64
    prev=[0x65], succ=[]
    =================================
    0x32a84: v32a84(0x3d1) = CONST 
    0x32aa4: CALLPRIVATE v32a84(0x3d1)

    Begin block 0x32064
    prev=[0x59], succ=[]
    =================================
    0x32084: v32084(0x37a) = CONST 
    0x320a4: CALLPRIVATE v32084(0x37a)

    Begin block 0x8a
    prev=[0xd], succ=[0x96, 0xc6]
    =================================
    0x8c: v8c(0x313ce567) = CONST 
    0x91: v91 = GT v8c(0x313ce567), v12
    0x92: v92(0xc6) = CONST 
    0x95: JUMPI v92(0xc6), v91

    Begin block 0x96
    prev=[0x8a], succ=[0xa1, 0x2f864]
    =================================
    0x97: v97(0x313ce567) = CONST 
    0x9c: v9c = EQ v97(0x313ce567), v12
    0x27664: v27664(0x2f864) = CONST 
    0x27684: JUMPI v27664(0x2f864), v9c

    Begin block 0xa1
    prev=[0x96], succ=[0xac, 0x30264]
    =================================
    0xa2: va2(0x3ccfd60b) = CONST 
    0xa7: va7 = EQ va2(0x3ccfd60b), v12
    0x28064: v28064(0x30264) = CONST 
    0x28084: JUMPI v28064(0x30264), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x30c64]
    =================================
    0xad: vad(0x70a08231) = CONST 
    0xb2: vb2 = EQ vad(0x70a08231), v12
    0x28a64: v28a64(0x30c64) = CONST 
    0x28a84: JUMPI v28a64(0x30c64), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x31664]
    =================================
    0xb8: vb8(0x79ba5097) = CONST 
    0xbd: vbd = EQ vb8(0x79ba5097), v12
    0x29464: v29464(0x31664) = CONST 
    0x29484: JUMPI v29464(0x31664), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[]
    =================================
    0xc2: vc2(0xf3) = CONST 
    0xc5: JUMP vc2(0xf3)

    Begin block 0x31664
    prev=[0xb7], succ=[]
    =================================
    0x31684: v31684(0x363) = CONST 
    0x316a4: CALLPRIVATE v31684(0x363)

    Begin block 0x30c64
    prev=[0xac], succ=[]
    =================================
    0x30c84: v30c84(0x2fe) = CONST 
    0x30ca4: CALLPRIVATE v30c84(0x2fe)

    Begin block 0x30264
    prev=[0xa1], succ=[]
    =================================
    0x30284: v30284(0x2e7) = CONST 
    0x302a4: CALLPRIVATE v30284(0x2e7)

    Begin block 0x2f864
    prev=[0x96], succ=[]
    =================================
    0x2f884: v2f884(0x2b6) = CONST 
    0x2f8a4: CALLPRIVATE v2f884(0x2b6)

    Begin block 0xc6
    prev=[0x8a], succ=[0xd2, 0x2d064]
    =================================
    0xc8: vc8(0x6fdde03) = CONST 
    0xcd: vcd = EQ vc8(0x6fdde03), v12
    0x29e64: v29e64(0x2d064) = CONST 
    0x29e84: JUMPI v29e64(0x2d064), vcd

    Begin block 0xd2
    prev=[0xc6], succ=[0xdd, 0x2da64]
    =================================
    0xd3: vd3(0x95ea7b3) = CONST 
    0xd8: vd8 = EQ vd3(0x95ea7b3), v12
    0x2a864: v2a864(0x2da64) = CONST 
    0x2a884: JUMPI v2a864(0x2da64), vd8

    Begin block 0xdd
    prev=[0xd2], succ=[0xe8, 0x2e464]
    =================================
    0xde: vde(0x18160ddd) = CONST 
    0xe3: ve3 = EQ vde(0x18160ddd), v12
    0x2b264: v2b264(0x2e464) = CONST 
    0x2b284: JUMPI v2b264(0x2e464), ve3

    Begin block 0xe8
    prev=[0xdd], succ=[0x2ee64, 0x2c664]
    =================================
    0xe9: ve9(0x23b872dd) = CONST 
    0xee: vee = EQ ve9(0x23b872dd), v12
    0x2bc64: v2bc64(0x2ee64) = CONST 
    0x2bc84: JUMPI v2bc64(0x2ee64), vee

    Begin block 0x2ee64
    prev=[0xe8], succ=[]
    =================================
    0x2ee84: v2ee84(0x223) = CONST 
    0x2eea4: CALLPRIVATE v2ee84(0x223)

    Begin block 0x2c664
    prev=[0x0, 0xe8], succ=[]
    =================================
    0x2c684: v2c684(0xf3) = CONST 
    0x2c6a4: CALLPRIVATE v2c684(0xf3)

    Begin block 0x2e464
    prev=[0xdd], succ=[]
    =================================
    0x2e484: v2e484(0x1f8) = CONST 
    0x2e4a4: CALLPRIVATE v2e484(0x1f8)

    Begin block 0x2da64
    prev=[0xd2], succ=[]
    =================================
    0x2da84: v2da84(0x185) = CONST 
    0x2daa4: CALLPRIVATE v2da84(0x185)

    Begin block 0x2d064
    prev=[0xc6], succ=[]
    =================================
    0x2d084: v2d084(0xf5) = CONST 
    0x2d0a4: CALLPRIVATE v2d084(0xf5)

}

function 0x15e7(v15e7arg0, v15e7arg1, v15e7arg2) private {
    Begin block 0x15e7
    prev=[], succ=[0x15f2, 0x15f6]
    =================================
    0x15e8: v15e8(0x0) = CONST 
    0x15ec: v15ec = GT v15e7arg0, v15e7arg1
    0x15ed: v15ed = ISZERO v15ec
    0x15ee: v15ee(0x15f6) = CONST 
    0x15f1: JUMPI v15ee(0x15f6), v15ed

    Begin block 0x15f2
    prev=[0x15e7], succ=[]
    =================================
    0x15f2: v15f2(0x0) = CONST 
    0x15f5: REVERT v15f2(0x0), v15f2(0x0)

    Begin block 0x15f6
    prev=[0x15e7], succ=[]
    =================================
    0x15f9: v15f9 = SUB v15e7arg1, v15e7arg0
    0x1600: RETURNPRIVATE v15e7arg2, v15f9

}

function 0x1601(v1601arg0, v1601arg1, v1601arg2) private {
    Begin block 0x1601
    prev=[], succ=[0x1611, 0x1615]
    =================================
    0x1602: v1602(0x0) = CONST 
    0x1606: v1606 = ADD v1601arg1, v1601arg0
    0x160b: v160b = LT v1606, v1601arg1
    0x160c: v160c = ISZERO v160b
    0x160d: v160d(0x1615) = CONST 
    0x1610: JUMPI v160d(0x1615), v160c

    Begin block 0x1611
    prev=[0x1601], succ=[]
    =================================
    0x1611: v1611(0x0) = CONST 
    0x1614: REVERT v1611(0x0), v1611(0x0)

    Begin block 0x1615
    prev=[0x1601], succ=[]
    =================================
    0x161a: RETURNPRIVATE v1601arg2, v1606

}

function approve(address,uint256)() public {
    Begin block 0x185
    prev=[], succ=[0x18d, 0x191]
    =================================
    0x186: v186 = CALLVALUE 
    0x188: v188 = ISZERO v186
    0x189: v189(0x191) = CONST 
    0x18c: JUMPI v189(0x191), v188

    Begin block 0x18d
    prev=[0x185], succ=[]
    =================================
    0x18d: v18d(0x0) = CONST 
    0x190: REVERT v18d(0x0), v18d(0x0)

    Begin block 0x191
    prev=[0x185], succ=[0x1a4, 0x1a8]
    =================================
    0x193: v193(0x1de) = CONST 
    0x196: v196(0x4) = CONST 
    0x199: v199 = CALLDATASIZE 
    0x19a: v19a = SUB v199, v196(0x4)
    0x19b: v19b(0x40) = CONST 
    0x19e: v19e = LT v19a, v19b(0x40)
    0x19f: v19f = ISZERO v19e
    0x1a0: v1a0(0x1a8) = CONST 
    0x1a3: JUMPI v1a0(0x1a8), v19f

    Begin block 0x1a4
    prev=[0x191], succ=[]
    =================================
    0x1a4: v1a4(0x0) = CONST 
    0x1a7: REVERT v1a4(0x0), v1a4(0x0)

    Begin block 0x1a8
    prev=[0x191], succ=[0x81c]
    =================================
    0x1aa: v1aa = ADD v196(0x4), v19a
    0x1ae: v1ae = CALLDATALOAD v196(0x4)
    0x1af: v1af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c4: v1c4 = AND v1af(0xffffffffffffffffffffffffffffffffffffffff), v1ae
    0x1c6: v1c6(0x20) = CONST 
    0x1c8: v1c8 = ADD v1c6(0x20), v196(0x4)
    0x1ce: v1ce = CALLDATALOAD v1c8
    0x1d0: v1d0(0x20) = CONST 
    0x1d2: v1d2 = ADD v1d0(0x20), v1c8
    0x1da: v1da(0x81c) = CONST 
    0x1dd: JUMP v1da(0x81c)

    Begin block 0x81c
    prev=[0x1a8], succ=[0x1de]
    =================================
    0x81d: v81d(0x0) = CONST 
    0x820: v820(0x7) = CONST 
    0x822: v822(0x0) = CONST 
    0x824: v824 = CALLER 
    0x825: v825(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x83a: v83a = AND v825(0xffffffffffffffffffffffffffffffffffffffff), v824
    0x83b: v83b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x850: v850 = AND v83b(0xffffffffffffffffffffffffffffffffffffffff), v83a
    0x852: MSTORE v822(0x0), v850
    0x853: v853(0x20) = CONST 
    0x855: v855(0x20) = ADD v853(0x20), v822(0x0)
    0x858: MSTORE v855(0x20), v820(0x7)
    0x859: v859(0x20) = CONST 
    0x85b: v85b(0x40) = ADD v859(0x20), v855(0x20)
    0x85c: v85c(0x0) = CONST 
    0x85e: v85e = SHA3 v85c(0x0), v85b(0x40)
    0x85f: v85f(0x0) = CONST 
    0x862: v862(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x877: v877 = AND v862(0xffffffffffffffffffffffffffffffffffffffff), v1c4
    0x878: v878(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88d: v88d = AND v878(0xffffffffffffffffffffffffffffffffffffffff), v877
    0x88f: MSTORE v85f(0x0), v88d
    0x890: v890(0x20) = CONST 
    0x892: v892(0x20) = ADD v890(0x20), v85f(0x0)
    0x895: MSTORE v892(0x20), v85e
    0x896: v896(0x20) = CONST 
    0x898: v898(0x40) = ADD v896(0x20), v892(0x20)
    0x899: v899(0x0) = CONST 
    0x89b: v89b = SHA3 v899(0x0), v898(0x40)
    0x89e: SSTORE v89b, v1ce
    0x8a1: v8a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b6: v8b6 = AND v8a1(0xffffffffffffffffffffffffffffffffffffffff), v1c4
    0x8b7: v8b7 = CALLER 
    0x8b8: v8b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8cd: v8cd = AND v8b8(0xffffffffffffffffffffffffffffffffffffffff), v8b7
    0x8ce: v8ce(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x8f0: v8f0(0x40) = CONST 
    0x8f2: v8f2 = MLOAD v8f0(0x40)
    0x8f6: MSTORE v8f2, v1ce
    0x8f7: v8f7(0x20) = CONST 
    0x8f9: v8f9 = ADD v8f7(0x20), v8f2
    0x8fd: v8fd(0x40) = CONST 
    0x8ff: v8ff = MLOAD v8fd(0x40)
    0x902: v902 = SUB v8f9, v8ff
    0x904: LOG3 v8ff, v902, v8ce(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v8cd, v8b6
    0x905: v905(0x1) = CONST 
    0x90d: JUMP v193(0x1de)

    Begin block 0x1de
    prev=[0x81c], succ=[]
    =================================
    0x1df: v1df(0x40) = CONST 
    0x1e1: v1e1 = MLOAD v1df(0x40)
    0x1e4: v1e4 = ISZERO v905(0x1)
    0x1e5: v1e5 = ISZERO v1e4
    0x1e6: v1e6 = ISZERO v1e5
    0x1e7: v1e7 = ISZERO v1e6
    0x1e9: MSTORE v1e1, v1e7
    0x1ea: v1ea(0x20) = CONST 
    0x1ec: v1ec = ADD v1ea(0x20), v1e1
    0x1f0: v1f0(0x40) = CONST 
    0x1f2: v1f2 = MLOAD v1f0(0x40)
    0x1f5: v1f5 = SUB v1ec, v1f2
    0x1f7: RETURN v1f2, v1f5

}

function totalSupply()() public {
    Begin block 0x1f8
    prev=[], succ=[0x200, 0x204]
    =================================
    0x1f9: v1f9 = CALLVALUE 
    0x1fb: v1fb = ISZERO v1f9
    0x1fc: v1fc(0x204) = CONST 
    0x1ff: JUMPI v1fc(0x204), v1fb

    Begin block 0x200
    prev=[0x1f8], succ=[]
    =================================
    0x200: v200(0x0) = CONST 
    0x203: REVERT v200(0x0), v200(0x0)

    Begin block 0x204
    prev=[0x1f8], succ=[0x20d]
    =================================
    0x206: v206(0x20d) = CONST 
    0x209: v209(0x90e) = CONST 
    0x20c: v20c_0 = CALLPRIVATE v209(0x90e), v206(0x20d)

    Begin block 0x20d
    prev=[0x204], succ=[]
    =================================
    0x20e: v20e(0x40) = CONST 
    0x210: v210 = MLOAD v20e(0x40)
    0x214: MSTORE v210, v20c_0
    0x215: v215(0x20) = CONST 
    0x217: v217 = ADD v215(0x20), v210
    0x21b: v21b(0x40) = CONST 
    0x21d: v21d = MLOAD v21b(0x40)
    0x220: v220 = SUB v217, v21d
    0x222: RETURN v21d, v220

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
    prev=[0x223], succ=[0x242, 0x246]
    =================================
    0x231: v231(0x29c) = CONST 
    0x234: v234(0x4) = CONST 
    0x237: v237 = CALLDATASIZE 
    0x238: v238 = SUB v237, v234(0x4)
    0x239: v239(0x60) = CONST 
    0x23c: v23c = LT v238, v239(0x60)
    0x23d: v23d = ISZERO v23c
    0x23e: v23e(0x246) = CONST 
    0x241: JUMPI v23e(0x246), v23d

    Begin block 0x242
    prev=[0x22f], succ=[]
    =================================
    0x242: v242(0x0) = CONST 
    0x245: REVERT v242(0x0), v242(0x0)

    Begin block 0x246
    prev=[0x22f], succ=[0x969]
    =================================
    0x248: v248 = ADD v234(0x4), v238
    0x24c: v24c = CALLDATALOAD v234(0x4)
    0x24d: v24d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x262: v262 = AND v24d(0xffffffffffffffffffffffffffffffffffffffff), v24c
    0x264: v264(0x20) = CONST 
    0x266: v266 = ADD v264(0x20), v234(0x4)
    0x26c: v26c = CALLDATALOAD v266
    0x26d: v26d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x282: v282 = AND v26d(0xffffffffffffffffffffffffffffffffffffffff), v26c
    0x284: v284(0x20) = CONST 
    0x286: v286 = ADD v284(0x20), v266
    0x28c: v28c = CALLDATALOAD v286
    0x28e: v28e(0x20) = CONST 
    0x290: v290 = ADD v28e(0x20), v286
    0x298: v298(0x969) = CONST 
    0x29b: JUMP v298(0x969)

    Begin block 0x969
    prev=[0x246], succ=[0x9bd]
    =================================
    0x96a: v96a(0x0) = CONST 
    0x96c: v96c(0x9bd) = CONST 
    0x970: v970(0x6) = CONST 
    0x972: v972(0x0) = CONST 
    0x975: v975(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98a: v98a = AND v975(0xffffffffffffffffffffffffffffffffffffffff), v262
    0x98b: v98b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a0: v9a0 = AND v98b(0xffffffffffffffffffffffffffffffffffffffff), v98a
    0x9a2: MSTORE v972(0x0), v9a0
    0x9a3: v9a3(0x20) = CONST 
    0x9a5: v9a5(0x20) = ADD v9a3(0x20), v972(0x0)
    0x9a8: MSTORE v9a5(0x20), v970(0x6)
    0x9a9: v9a9(0x20) = CONST 
    0x9ab: v9ab(0x40) = ADD v9a9(0x20), v9a5(0x20)
    0x9ac: v9ac(0x0) = CONST 
    0x9ae: v9ae = SHA3 v9ac(0x0), v9ab(0x40)
    0x9af: v9af = SLOAD v9ae
    0x9b0: v9b0(0x15e7) = CONST 
    0x9b6: v9b6(0xffffffff) = CONST 
    0x9bb: v9bb(0x15e7) = AND v9b6(0xffffffff), v9b0(0x15e7)
    0x9bc: v9bc_0 = CALLPRIVATE v9bb(0x15e7), v28c, v9af, v96c(0x9bd)

    Begin block 0x9bd
    prev=[0x969], succ=[0xa8f]
    =================================
    0x9be: v9be(0x6) = CONST 
    0x9c0: v9c0(0x0) = CONST 
    0x9c3: v9c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d8: v9d8 = AND v9c3(0xffffffffffffffffffffffffffffffffffffffff), v262
    0x9d9: v9d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ee: v9ee = AND v9d9(0xffffffffffffffffffffffffffffffffffffffff), v9d8
    0x9f0: MSTORE v9c0(0x0), v9ee
    0x9f1: v9f1(0x20) = CONST 
    0x9f3: v9f3(0x20) = ADD v9f1(0x20), v9c0(0x0)
    0x9f6: MSTORE v9f3(0x20), v9be(0x6)
    0x9f7: v9f7(0x20) = CONST 
    0x9f9: v9f9(0x40) = ADD v9f7(0x20), v9f3(0x20)
    0x9fa: v9fa(0x0) = CONST 
    0x9fc: v9fc = SHA3 v9fa(0x0), v9f9(0x40)
    0x9ff: SSTORE v9fc, v9bc_0
    0xa01: va01(0xa8f) = CONST 
    0xa05: va05(0x7) = CONST 
    0xa07: va07(0x0) = CONST 
    0xa0a: va0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1f: va1f = AND va0a(0xffffffffffffffffffffffffffffffffffffffff), v262
    0xa20: va20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa35: va35 = AND va20(0xffffffffffffffffffffffffffffffffffffffff), va1f
    0xa37: MSTORE va07(0x0), va35
    0xa38: va38(0x20) = CONST 
    0xa3a: va3a(0x20) = ADD va38(0x20), va07(0x0)
    0xa3d: MSTORE va3a(0x20), va05(0x7)
    0xa3e: va3e(0x20) = CONST 
    0xa40: va40(0x40) = ADD va3e(0x20), va3a(0x20)
    0xa41: va41(0x0) = CONST 
    0xa43: va43 = SHA3 va41(0x0), va40(0x40)
    0xa44: va44(0x0) = CONST 
    0xa46: va46 = CALLER 
    0xa47: va47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5c: va5c = AND va47(0xffffffffffffffffffffffffffffffffffffffff), va46
    0xa5d: va5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa72: va72 = AND va5d(0xffffffffffffffffffffffffffffffffffffffff), va5c
    0xa74: MSTORE va44(0x0), va72
    0xa75: va75(0x20) = CONST 
    0xa77: va77(0x20) = ADD va75(0x20), va44(0x0)
    0xa7a: MSTORE va77(0x20), va43
    0xa7b: va7b(0x20) = CONST 
    0xa7d: va7d(0x40) = ADD va7b(0x20), va77(0x20)
    0xa7e: va7e(0x0) = CONST 
    0xa80: va80 = SHA3 va7e(0x0), va7d(0x40)
    0xa81: va81 = SLOAD va80
    0xa82: va82(0x15e7) = CONST 
    0xa88: va88(0xffffffff) = CONST 
    0xa8d: va8d(0x15e7) = AND va88(0xffffffff), va82(0x15e7)
    0xa8e: va8e_0 = CALLPRIVATE va8d(0x15e7), v28c, va81, va01(0xa8f)

    Begin block 0xa8f
    prev=[0x9bd], succ=[0xb61]
    =================================
    0xa90: va90(0x7) = CONST 
    0xa92: va92(0x0) = CONST 
    0xa95: va95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaaa: vaaa = AND va95(0xffffffffffffffffffffffffffffffffffffffff), v262
    0xaab: vaab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac0: vac0 = AND vaab(0xffffffffffffffffffffffffffffffffffffffff), vaaa
    0xac2: MSTORE va92(0x0), vac0
    0xac3: vac3(0x20) = CONST 
    0xac5: vac5(0x20) = ADD vac3(0x20), va92(0x0)
    0xac8: MSTORE vac5(0x20), va90(0x7)
    0xac9: vac9(0x20) = CONST 
    0xacb: vacb(0x40) = ADD vac9(0x20), vac5(0x20)
    0xacc: vacc(0x0) = CONST 
    0xace: vace = SHA3 vacc(0x0), vacb(0x40)
    0xacf: vacf(0x0) = CONST 
    0xad1: vad1 = CALLER 
    0xad2: vad2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae7: vae7 = AND vad2(0xffffffffffffffffffffffffffffffffffffffff), vad1
    0xae8: vae8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafd: vafd = AND vae8(0xffffffffffffffffffffffffffffffffffffffff), vae7
    0xaff: MSTORE vacf(0x0), vafd
    0xb00: vb00(0x20) = CONST 
    0xb02: vb02(0x20) = ADD vb00(0x20), vacf(0x0)
    0xb05: MSTORE vb02(0x20), vace
    0xb06: vb06(0x20) = CONST 
    0xb08: vb08(0x40) = ADD vb06(0x20), vb02(0x20)
    0xb09: vb09(0x0) = CONST 
    0xb0b: vb0b = SHA3 vb09(0x0), vb08(0x40)
    0xb0e: SSTORE vb0b, va8e_0
    0xb10: vb10(0xb61) = CONST 
    0xb14: vb14(0x6) = CONST 
    0xb16: vb16(0x0) = CONST 
    0xb19: vb19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2e: vb2e = AND vb19(0xffffffffffffffffffffffffffffffffffffffff), v282
    0xb2f: vb2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb44: vb44 = AND vb2f(0xffffffffffffffffffffffffffffffffffffffff), vb2e
    0xb46: MSTORE vb16(0x0), vb44
    0xb47: vb47(0x20) = CONST 
    0xb49: vb49(0x20) = ADD vb47(0x20), vb16(0x0)
    0xb4c: MSTORE vb49(0x20), vb14(0x6)
    0xb4d: vb4d(0x20) = CONST 
    0xb4f: vb4f(0x40) = ADD vb4d(0x20), vb49(0x20)
    0xb50: vb50(0x0) = CONST 
    0xb52: vb52 = SHA3 vb50(0x0), vb4f(0x40)
    0xb53: vb53 = SLOAD vb52
    0xb54: vb54(0x1601) = CONST 
    0xb5a: vb5a(0xffffffff) = CONST 
    0xb5f: vb5f(0x1601) = AND vb5a(0xffffffff), vb54(0x1601)
    0xb60: vb60_0 = CALLPRIVATE vb5f(0x1601), v28c, vb53, vb10(0xb61)

    Begin block 0xb61
    prev=[0xa8f], succ=[0x29c]
    =================================
    0xb62: vb62(0x6) = CONST 
    0xb64: vb64(0x0) = CONST 
    0xb67: vb67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7c: vb7c = AND vb67(0xffffffffffffffffffffffffffffffffffffffff), v282
    0xb7d: vb7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb92: vb92 = AND vb7d(0xffffffffffffffffffffffffffffffffffffffff), vb7c
    0xb94: MSTORE vb64(0x0), vb92
    0xb95: vb95(0x20) = CONST 
    0xb97: vb97(0x20) = ADD vb95(0x20), vb64(0x0)
    0xb9a: MSTORE vb97(0x20), vb62(0x6)
    0xb9b: vb9b(0x20) = CONST 
    0xb9d: vb9d(0x40) = ADD vb9b(0x20), vb97(0x20)
    0xb9e: vb9e(0x0) = CONST 
    0xba0: vba0 = SHA3 vb9e(0x0), vb9d(0x40)
    0xba3: SSTORE vba0, vb60_0
    0xba6: vba6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbbb: vbbb = AND vba6(0xffffffffffffffffffffffffffffffffffffffff), v282
    0xbbd: vbbd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd2: vbd2 = AND vbbd(0xffffffffffffffffffffffffffffffffffffffff), v262
    0xbd3: vbd3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xbf5: vbf5(0x40) = CONST 
    0xbf7: vbf7 = MLOAD vbf5(0x40)
    0xbfb: MSTORE vbf7, v28c
    0xbfc: vbfc(0x20) = CONST 
    0xbfe: vbfe = ADD vbfc(0x20), vbf7
    0xc02: vc02(0x40) = CONST 
    0xc04: vc04 = MLOAD vc02(0x40)
    0xc07: vc07 = SUB vbfe, vc04
    0xc09: LOG3 vc04, vc07, vbd3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vbd2, vbbb
    0xc0a: vc0a(0x1) = CONST 
    0xc13: JUMP v231(0x29c)

    Begin block 0x29c
    prev=[0xb61], succ=[]
    =================================
    0x29d: v29d(0x40) = CONST 
    0x29f: v29f = MLOAD v29d(0x40)
    0x2a2: v2a2 = ISZERO vc0a(0x1)
    0x2a3: v2a3 = ISZERO v2a2
    0x2a4: v2a4 = ISZERO v2a3
    0x2a5: v2a5 = ISZERO v2a4
    0x2a7: MSTORE v29f, v2a5
    0x2a8: v2a8(0x20) = CONST 
    0x2aa: v2aa = ADD v2a8(0x20), v29f
    0x2ae: v2ae(0x40) = CONST 
    0x2b0: v2b0 = MLOAD v2ae(0x40)
    0x2b3: v2b3 = SUB v2aa, v2b0
    0x2b5: RETURN v2b0, v2b3

}

function decimals()() public {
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
    prev=[0x2b6], succ=[0xc14]
    =================================
    0x2c4: v2c4(0x2cb) = CONST 
    0x2c7: v2c7(0xc14) = CONST 
    0x2ca: JUMP v2c7(0xc14)

    Begin block 0xc14
    prev=[0x2c2], succ=[0x2cb]
    =================================
    0xc15: vc15(0x4) = CONST 
    0xc17: vc17(0x0) = CONST 
    0xc1a: vc1a = SLOAD vc15(0x4)
    0xc1c: vc1c(0x100) = CONST 
    0xc1f: vc1f(0x1) = EXP vc1c(0x100), vc17(0x0)
    0xc21: vc21 = DIV vc1a, vc1f(0x1)
    0xc22: vc22(0xff) = CONST 
    0xc24: vc24 = AND vc22(0xff), vc21
    0xc26: JUMP v2c4(0x2cb)

    Begin block 0x2cb
    prev=[0xc14], succ=[]
    =================================
    0x2cc: v2cc(0x40) = CONST 
    0x2ce: v2ce = MLOAD v2cc(0x40)
    0x2d1: v2d1(0xff) = CONST 
    0x2d3: v2d3 = AND v2d1(0xff), vc24
    0x2d4: v2d4(0xff) = CONST 
    0x2d6: v2d6 = AND v2d4(0xff), v2d3
    0x2d8: MSTORE v2ce, v2d6
    0x2d9: v2d9(0x20) = CONST 
    0x2db: v2db = ADD v2d9(0x20), v2ce
    0x2df: v2df(0x40) = CONST 
    0x2e1: v2e1 = MLOAD v2df(0x40)
    0x2e4: v2e4 = SUB v2db, v2e1
    0x2e6: RETURN v2e1, v2e4

}

function withdraw()() public {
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
    prev=[0x2e7], succ=[0x2fc]
    =================================
    0x2f5: v2f5(0x2fc) = CONST 
    0x2f8: v2f8(0xc27) = CONST 
    0x2fb: CALLPRIVATE v2f8(0xc27), v2f5(0x2fc)

    Begin block 0x2fc
    prev=[0x2f3], succ=[]
    =================================
    0x2fd: STOP 

}

function balanceOf(address)() public {
    Begin block 0x2fe
    prev=[], succ=[0x306, 0x30a]
    =================================
    0x2ff: v2ff = CALLVALUE 
    0x301: v301 = ISZERO v2ff
    0x302: v302(0x30a) = CONST 
    0x305: JUMPI v302(0x30a), v301

    Begin block 0x306
    prev=[0x2fe], succ=[]
    =================================
    0x306: v306(0x0) = CONST 
    0x309: REVERT v306(0x0), v306(0x0)

    Begin block 0x30a
    prev=[0x2fe], succ=[0x31d, 0x321]
    =================================
    0x30c: v30c(0x34d) = CONST 
    0x30f: v30f(0x4) = CONST 
    0x312: v312 = CALLDATASIZE 
    0x313: v313 = SUB v312, v30f(0x4)
    0x314: v314(0x20) = CONST 
    0x317: v317 = LT v313, v314(0x20)
    0x318: v318 = ISZERO v317
    0x319: v319(0x321) = CONST 
    0x31c: JUMPI v319(0x321), v318

    Begin block 0x31d
    prev=[0x30a], succ=[]
    =================================
    0x31d: v31d(0x0) = CONST 
    0x320: REVERT v31d(0x0), v31d(0x0)

    Begin block 0x321
    prev=[0x30a], succ=[0xce0]
    =================================
    0x323: v323 = ADD v30f(0x4), v313
    0x327: v327 = CALLDATALOAD v30f(0x4)
    0x328: v328(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33d: v33d = AND v328(0xffffffffffffffffffffffffffffffffffffffff), v327
    0x33f: v33f(0x20) = CONST 
    0x341: v341 = ADD v33f(0x20), v30f(0x4)
    0x349: v349(0xce0) = CONST 
    0x34c: JUMP v349(0xce0)

    Begin block 0xce0
    prev=[0x321], succ=[0x34d]
    =================================
    0xce1: vce1(0x0) = CONST 
    0xce3: vce3(0x6) = CONST 
    0xce5: vce5(0x0) = CONST 
    0xce8: vce8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfd: vcfd = AND vce8(0xffffffffffffffffffffffffffffffffffffffff), v33d
    0xcfe: vcfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd13: vd13 = AND vcfe(0xffffffffffffffffffffffffffffffffffffffff), vcfd
    0xd15: MSTORE vce5(0x0), vd13
    0xd16: vd16(0x20) = CONST 
    0xd18: vd18(0x20) = ADD vd16(0x20), vce5(0x0)
    0xd1b: MSTORE vd18(0x20), vce3(0x6)
    0xd1c: vd1c(0x20) = CONST 
    0xd1e: vd1e(0x40) = ADD vd1c(0x20), vd18(0x20)
    0xd1f: vd1f(0x0) = CONST 
    0xd21: vd21 = SHA3 vd1f(0x0), vd1e(0x40)
    0xd22: vd22 = SLOAD vd21
    0xd28: JUMP v30c(0x34d)

    Begin block 0x34d
    prev=[0xce0], succ=[]
    =================================
    0x34e: v34e(0x40) = CONST 
    0x350: v350 = MLOAD v34e(0x40)
    0x354: MSTORE v350, vd22
    0x355: v355(0x20) = CONST 
    0x357: v357 = ADD v355(0x20), v350
    0x35b: v35b(0x40) = CONST 
    0x35d: v35d = MLOAD v35b(0x40)
    0x360: v360 = SUB v357, v35d
    0x362: RETURN v35d, v360

}

function acceptOwnership()() public {
    Begin block 0x363
    prev=[], succ=[0x36b, 0x36f]
    =================================
    0x364: v364 = CALLVALUE 
    0x366: v366 = ISZERO v364
    0x367: v367(0x36f) = CONST 
    0x36a: JUMPI v367(0x36f), v366

    Begin block 0x36b
    prev=[0x363], succ=[]
    =================================
    0x36b: v36b(0x0) = CONST 
    0x36e: REVERT v36b(0x0), v36b(0x0)

    Begin block 0x36f
    prev=[0x363], succ=[0xd29]
    =================================
    0x371: v371(0x378) = CONST 
    0x374: v374(0xd29) = CONST 
    0x377: JUMP v374(0xd29)

    Begin block 0xd29
    prev=[0x36f], succ=[0xd7f, 0xd83]
    =================================
    0xd2a: vd2a(0x1) = CONST 
    0xd2c: vd2c(0x0) = CONST 
    0xd2f: vd2f = SLOAD vd2a(0x1)
    0xd31: vd31(0x100) = CONST 
    0xd34: vd34(0x1) = EXP vd31(0x100), vd2c(0x0)
    0xd36: vd36 = DIV vd2f, vd34(0x1)
    0xd37: vd37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4c: vd4c = AND vd37(0xffffffffffffffffffffffffffffffffffffffff), vd36
    0xd4d: vd4d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd62: vd62 = AND vd4d(0xffffffffffffffffffffffffffffffffffffffff), vd4c
    0xd63: vd63 = CALLER 
    0xd64: vd64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd79: vd79 = AND vd64(0xffffffffffffffffffffffffffffffffffffffff), vd63
    0xd7a: vd7a = EQ vd79, vd62
    0xd7b: vd7b(0xd83) = CONST 
    0xd7e: JUMPI vd7b(0xd83), vd7a

    Begin block 0xd7f
    prev=[0xd29], succ=[]
    =================================
    0xd7f: vd7f(0x0) = CONST 
    0xd82: REVERT vd7f(0x0), vd7f(0x0)

    Begin block 0xd83
    prev=[0xd29], succ=[0x378]
    =================================
    0xd84: vd84(0x1) = CONST 
    0xd86: vd86(0x0) = CONST 
    0xd89: vd89 = SLOAD vd84(0x1)
    0xd8b: vd8b(0x100) = CONST 
    0xd8e: vd8e(0x1) = EXP vd8b(0x100), vd86(0x0)
    0xd90: vd90 = DIV vd89, vd8e(0x1)
    0xd91: vd91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda6: vda6 = AND vd91(0xffffffffffffffffffffffffffffffffffffffff), vd90
    0xda7: vda7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbc: vdbc = AND vda7(0xffffffffffffffffffffffffffffffffffffffff), vda6
    0xdbd: vdbd(0x0) = CONST 
    0xdc1: vdc1 = SLOAD vdbd(0x0)
    0xdc3: vdc3(0x100) = CONST 
    0xdc6: vdc6(0x1) = EXP vdc3(0x100), vdbd(0x0)
    0xdc8: vdc8 = DIV vdc1, vdc6(0x1)
    0xdc9: vdc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdde: vdde = AND vdc9(0xffffffffffffffffffffffffffffffffffffffff), vdc8
    0xddf: vddf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf4: vdf4 = AND vddf(0xffffffffffffffffffffffffffffffffffffffff), vdde
    0xdf5: vdf5(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xe16: ve16(0x40) = CONST 
    0xe18: ve18 = MLOAD ve16(0x40)
    0xe19: ve19(0x40) = CONST 
    0xe1b: ve1b = MLOAD ve19(0x40)
    0xe1e: ve1e = SUB ve18, ve1b
    0xe20: LOG3 ve1b, ve1e, vdf5(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vdf4, vdbc
    0xe21: ve21(0x1) = CONST 
    0xe23: ve23(0x0) = CONST 
    0xe26: ve26 = SLOAD ve21(0x1)
    0xe28: ve28(0x100) = CONST 
    0xe2b: ve2b(0x1) = EXP ve28(0x100), ve23(0x0)
    0xe2d: ve2d = DIV ve26, ve2b(0x1)
    0xe2e: ve2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe43: ve43 = AND ve2e(0xffffffffffffffffffffffffffffffffffffffff), ve2d
    0xe44: ve44(0x0) = CONST 
    0xe47: ve47(0x100) = CONST 
    0xe4a: ve4a(0x1) = EXP ve47(0x100), ve44(0x0)
    0xe4c: ve4c = SLOAD ve44(0x0)
    0xe4e: ve4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe63: ve63(0xffffffffffffffffffffffffffffffffffffffff) = MUL ve4e(0xffffffffffffffffffffffffffffffffffffffff), ve4a(0x1)
    0xe64: ve64(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ve63(0xffffffffffffffffffffffffffffffffffffffff)
    0xe65: ve65 = AND ve64(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve4c
    0xe68: ve68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7d: ve7d = AND ve68(0xffffffffffffffffffffffffffffffffffffffff), ve43
    0xe7e: ve7e = MUL ve7d, ve4a(0x1)
    0xe7f: ve7f = OR ve7e, ve65
    0xe81: SSTORE ve44(0x0), ve7f
    0xe83: ve83(0x0) = CONST 
    0xe85: ve85(0x1) = CONST 
    0xe87: ve87(0x0) = CONST 
    0xe89: ve89(0x100) = CONST 
    0xe8c: ve8c(0x1) = EXP ve89(0x100), ve87(0x0)
    0xe8e: ve8e = SLOAD ve85(0x1)
    0xe90: ve90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea5: vea5(0xffffffffffffffffffffffffffffffffffffffff) = MUL ve90(0xffffffffffffffffffffffffffffffffffffffff), ve8c(0x1)
    0xea6: vea6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vea5(0xffffffffffffffffffffffffffffffffffffffff)
    0xea7: vea7 = AND vea6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve8e
    0xeaa: veaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xebf: vebf(0x0) = AND veaa(0xffffffffffffffffffffffffffffffffffffffff), ve83(0x0)
    0xec0: vec0(0x0) = MUL vebf(0x0), ve8c(0x1)
    0xec1: vec1 = OR vec0(0x0), vea7
    0xec3: SSTORE ve85(0x1), vec1
    0xec5: JUMP v371(0x378)

    Begin block 0x378
    prev=[0xd83], succ=[]
    =================================
    0x379: STOP 

}

function owner()() public {
    Begin block 0x37a
    prev=[], succ=[0x382, 0x386]
    =================================
    0x37b: v37b = CALLVALUE 
    0x37d: v37d = ISZERO v37b
    0x37e: v37e(0x386) = CONST 
    0x381: JUMPI v37e(0x386), v37d

    Begin block 0x382
    prev=[0x37a], succ=[]
    =================================
    0x382: v382(0x0) = CONST 
    0x385: REVERT v382(0x0), v382(0x0)

    Begin block 0x386
    prev=[0x37a], succ=[0xec6]
    =================================
    0x388: v388(0x38f) = CONST 
    0x38b: v38b(0xec6) = CONST 
    0x38e: JUMP v38b(0xec6)

    Begin block 0xec6
    prev=[0x386], succ=[0x38f]
    =================================
    0xec7: vec7(0x0) = CONST 
    0xecb: vecb = SLOAD vec7(0x0)
    0xecd: vecd(0x100) = CONST 
    0xed0: ved0(0x1) = EXP vecd(0x100), vec7(0x0)
    0xed2: ved2 = DIV vecb, ved0(0x1)
    0xed3: ved3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee8: vee8 = AND ved3(0xffffffffffffffffffffffffffffffffffffffff), ved2
    0xeea: JUMP v388(0x38f)

    Begin block 0x38f
    prev=[0xec6], succ=[]
    =================================
    0x390: v390(0x40) = CONST 
    0x392: v392 = MLOAD v390(0x40)
    0x395: v395(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3aa: v3aa = AND v395(0xffffffffffffffffffffffffffffffffffffffff), vee8
    0x3ab: v3ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c0: v3c0 = AND v3ab(0xffffffffffffffffffffffffffffffffffffffff), v3aa
    0x3c2: MSTORE v392, v3c0
    0x3c3: v3c3(0x20) = CONST 
    0x3c5: v3c5 = ADD v3c3(0x20), v392
    0x3c9: v3c9(0x40) = CONST 
    0x3cb: v3cb = MLOAD v3c9(0x40)
    0x3ce: v3ce = SUB v3c5, v3cb
    0x3d0: RETURN v3cb, v3ce

}

function symbol()() public {
    Begin block 0x3d1
    prev=[], succ=[0x3d9, 0x3dd]
    =================================
    0x3d2: v3d2 = CALLVALUE 
    0x3d4: v3d4 = ISZERO v3d2
    0x3d5: v3d5(0x3dd) = CONST 
    0x3d8: JUMPI v3d5(0x3dd), v3d4

    Begin block 0x3d9
    prev=[0x3d1], succ=[]
    =================================
    0x3d9: v3d9(0x0) = CONST 
    0x3dc: REVERT v3d9(0x0), v3d9(0x0)

    Begin block 0x3dd
    prev=[0x3d1], succ=[0x3e6]
    =================================
    0x3df: v3df(0x3e6) = CONST 
    0x3e2: v3e2(0xeeb) = CONST 
    0x3e5: v3e5_0, v3e5_1 = CALLPRIVATE v3e2(0xeeb), v3df(0x3e6)

    Begin block 0x3e6
    prev=[0x3dd], succ=[0x40b]
    =================================
    0x3e7: v3e7(0x40) = CONST 
    0x3e9: v3e9 = MLOAD v3e7(0x40)
    0x3ec: v3ec(0x20) = CONST 
    0x3ee: v3ee = ADD v3ec(0x20), v3e9
    0x3f1: v3f1 = SUB v3ee, v3e9
    0x3f3: MSTORE v3e9, v3f1
    0x3f7: v3f7 = MLOAD v3e5_0
    0x3f9: MSTORE v3ee, v3f7
    0x3fa: v3fa(0x20) = CONST 
    0x3fc: v3fc = ADD v3fa(0x20), v3ee
    0x400: v400 = MLOAD v3e5_0
    0x402: v402(0x20) = CONST 
    0x404: v404 = ADD v402(0x20), v3e5_0
    0x409: v409(0x0) = CONST 
    0x407c: v407c(0x40b) = CONST 
    0x409c: JUMP v407c(0x40b)

    Begin block 0x40b
    prev=[0x3e6, 0x414], succ=[0x414, 0x426]
    =================================
    0x40b_0x0: v40b_0 = PHI v409(0x0), v41f
    0x40e: v40e = LT v40b_0, v400
    0x40f: v40f = ISZERO v40e
    0x410: v410(0x426) = CONST 
    0x413: JUMPI v410(0x426), v40f

    Begin block 0x414
    prev=[0x40b], succ=[0x40b]
    =================================
    0x414_0x0: v414_0 = PHI v409(0x0), v41f
    0x416: v416 = ADD v404, v414_0
    0x417: v417 = MLOAD v416
    0x41a: v41a = ADD v3fc, v414_0
    0x41b: MSTORE v41a, v417
    0x41c: v41c(0x20) = CONST 
    0x41f: v41f = ADD v414_0, v41c(0x20)
    0x422: v422(0x40b) = CONST 
    0x425: JUMP v422(0x40b)

    Begin block 0x426
    prev=[0x40b], succ=[0x43a, 0x453]
    =================================
    0x42f: v42f = ADD v400, v3fc
    0x431: v431(0x1f) = CONST 
    0x433: v433 = AND v431(0x1f), v400
    0x435: v435 = ISZERO v433
    0x436: v436(0x453) = CONST 
    0x439: JUMPI v436(0x453), v435

    Begin block 0x43a
    prev=[0x426], succ=[0x453]
    =================================
    0x43c: v43c = SUB v42f, v433
    0x43e: v43e = MLOAD v43c
    0x43f: v43f(0x1) = CONST 
    0x442: v442(0x20) = CONST 
    0x444: v444 = SUB v442(0x20), v433
    0x445: v445(0x100) = CONST 
    0x448: v448 = EXP v445(0x100), v444
    0x449: v449 = SUB v448, v43f(0x1)
    0x44a: v44a = NOT v449
    0x44b: v44b = AND v44a, v43e
    0x44d: MSTORE v43c, v44b
    0x44e: v44e(0x20) = CONST 
    0x450: v450 = ADD v44e(0x20), v43c
    0x4a7c: v4a7c(0x453) = CONST 
    0x4a9c: JUMP v4a7c(0x453)

    Begin block 0x453
    prev=[0x426, 0x43a], succ=[]
    =================================
    0x453_0x1: v453_1 = PHI v42f, v450
    0x459: v459(0x40) = CONST 
    0x45b: v45b = MLOAD v459(0x40)
    0x45e: v45e = SUB v453_1, v45b
    0x460: RETURN v45b, v45e

}

function transfer(address,uint256)() public {
    Begin block 0x461
    prev=[], succ=[0x469, 0x46d]
    =================================
    0x462: v462 = CALLVALUE 
    0x464: v464 = ISZERO v462
    0x465: v465(0x46d) = CONST 
    0x468: JUMPI v465(0x46d), v464

    Begin block 0x469
    prev=[0x461], succ=[]
    =================================
    0x469: v469(0x0) = CONST 
    0x46c: REVERT v469(0x0), v469(0x0)

    Begin block 0x46d
    prev=[0x461], succ=[0x480, 0x484]
    =================================
    0x46f: v46f(0x4ba) = CONST 
    0x472: v472(0x4) = CONST 
    0x475: v475 = CALLDATASIZE 
    0x476: v476 = SUB v475, v472(0x4)
    0x477: v477(0x40) = CONST 
    0x47a: v47a = LT v476, v477(0x40)
    0x47b: v47b = ISZERO v47a
    0x47c: v47c(0x484) = CONST 
    0x47f: JUMPI v47c(0x484), v47b

    Begin block 0x480
    prev=[0x46d], succ=[]
    =================================
    0x480: v480(0x0) = CONST 
    0x483: REVERT v480(0x0), v480(0x0)

    Begin block 0x484
    prev=[0x46d], succ=[0xf89]
    =================================
    0x486: v486 = ADD v472(0x4), v476
    0x48a: v48a = CALLDATALOAD v472(0x4)
    0x48b: v48b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a0: v4a0 = AND v48b(0xffffffffffffffffffffffffffffffffffffffff), v48a
    0x4a2: v4a2(0x20) = CONST 
    0x4a4: v4a4 = ADD v4a2(0x20), v472(0x4)
    0x4aa: v4aa = CALLDATALOAD v4a4
    0x4ac: v4ac(0x20) = CONST 
    0x4ae: v4ae = ADD v4ac(0x20), v4a4
    0x4b6: v4b6(0xf89) = CONST 
    0x4b9: JUMP v4b6(0xf89)

    Begin block 0xf89
    prev=[0x484], succ=[0xfdd]
    =================================
    0xf8a: vf8a(0x0) = CONST 
    0xf8c: vf8c(0xfdd) = CONST 
    0xf90: vf90(0x6) = CONST 
    0xf92: vf92(0x0) = CONST 
    0xf94: vf94 = CALLER 
    0xf95: vf95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfaa: vfaa = AND vf95(0xffffffffffffffffffffffffffffffffffffffff), vf94
    0xfab: vfab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc0: vfc0 = AND vfab(0xffffffffffffffffffffffffffffffffffffffff), vfaa
    0xfc2: MSTORE vf92(0x0), vfc0
    0xfc3: vfc3(0x20) = CONST 
    0xfc5: vfc5(0x20) = ADD vfc3(0x20), vf92(0x0)
    0xfc8: MSTORE vfc5(0x20), vf90(0x6)
    0xfc9: vfc9(0x20) = CONST 
    0xfcb: vfcb(0x40) = ADD vfc9(0x20), vfc5(0x20)
    0xfcc: vfcc(0x0) = CONST 
    0xfce: vfce = SHA3 vfcc(0x0), vfcb(0x40)
    0xfcf: vfcf = SLOAD vfce
    0xfd0: vfd0(0x15e7) = CONST 
    0xfd6: vfd6(0xffffffff) = CONST 
    0xfdb: vfdb(0x15e7) = AND vfd6(0xffffffff), vfd0(0x15e7)
    0xfdc: vfdc_0 = CALLPRIVATE vfdb(0x15e7), v4aa, vfcf, vf8c(0xfdd)

    Begin block 0xfdd
    prev=[0xf89], succ=[0x1072]
    =================================
    0xfde: vfde(0x6) = CONST 
    0xfe0: vfe0(0x0) = CONST 
    0xfe2: vfe2 = CALLER 
    0xfe3: vfe3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff8: vff8 = AND vfe3(0xffffffffffffffffffffffffffffffffffffffff), vfe2
    0xff9: vff9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x100e: v100e = AND vff9(0xffffffffffffffffffffffffffffffffffffffff), vff8
    0x1010: MSTORE vfe0(0x0), v100e
    0x1011: v1011(0x20) = CONST 
    0x1013: v1013(0x20) = ADD v1011(0x20), vfe0(0x0)
    0x1016: MSTORE v1013(0x20), vfde(0x6)
    0x1017: v1017(0x20) = CONST 
    0x1019: v1019(0x40) = ADD v1017(0x20), v1013(0x20)
    0x101a: v101a(0x0) = CONST 
    0x101c: v101c = SHA3 v101a(0x0), v1019(0x40)
    0x101f: SSTORE v101c, vfdc_0
    0x1021: v1021(0x1072) = CONST 
    0x1025: v1025(0x6) = CONST 
    0x1027: v1027(0x0) = CONST 
    0x102a: v102a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103f: v103f = AND v102a(0xffffffffffffffffffffffffffffffffffffffff), v4a0
    0x1040: v1040(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1055: v1055 = AND v1040(0xffffffffffffffffffffffffffffffffffffffff), v103f
    0x1057: MSTORE v1027(0x0), v1055
    0x1058: v1058(0x20) = CONST 
    0x105a: v105a(0x20) = ADD v1058(0x20), v1027(0x0)
    0x105d: MSTORE v105a(0x20), v1025(0x6)
    0x105e: v105e(0x20) = CONST 
    0x1060: v1060(0x40) = ADD v105e(0x20), v105a(0x20)
    0x1061: v1061(0x0) = CONST 
    0x1063: v1063 = SHA3 v1061(0x0), v1060(0x40)
    0x1064: v1064 = SLOAD v1063
    0x1065: v1065(0x1601) = CONST 
    0x106b: v106b(0xffffffff) = CONST 
    0x1070: v1070(0x1601) = AND v106b(0xffffffff), v1065(0x1601)
    0x1071: v1071_0 = CALLPRIVATE v1070(0x1601), v4aa, v1064, v1021(0x1072)

    Begin block 0x1072
    prev=[0xfdd], succ=[0x4ba]
    =================================
    0x1073: v1073(0x6) = CONST 
    0x1075: v1075(0x0) = CONST 
    0x1078: v1078(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108d: v108d = AND v1078(0xffffffffffffffffffffffffffffffffffffffff), v4a0
    0x108e: v108e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a3: v10a3 = AND v108e(0xffffffffffffffffffffffffffffffffffffffff), v108d
    0x10a5: MSTORE v1075(0x0), v10a3
    0x10a6: v10a6(0x20) = CONST 
    0x10a8: v10a8(0x20) = ADD v10a6(0x20), v1075(0x0)
    0x10ab: MSTORE v10a8(0x20), v1073(0x6)
    0x10ac: v10ac(0x20) = CONST 
    0x10ae: v10ae(0x40) = ADD v10ac(0x20), v10a8(0x20)
    0x10af: v10af(0x0) = CONST 
    0x10b1: v10b1 = SHA3 v10af(0x0), v10ae(0x40)
    0x10b4: SSTORE v10b1, v1071_0
    0x10b7: v10b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10cc: v10cc = AND v10b7(0xffffffffffffffffffffffffffffffffffffffff), v4a0
    0x10cd: v10cd = CALLER 
    0x10ce: v10ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e3: v10e3 = AND v10ce(0xffffffffffffffffffffffffffffffffffffffff), v10cd
    0x10e4: v10e4(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1106: v1106(0x40) = CONST 
    0x1108: v1108 = MLOAD v1106(0x40)
    0x110c: MSTORE v1108, v4aa
    0x110d: v110d(0x20) = CONST 
    0x110f: v110f = ADD v110d(0x20), v1108
    0x1113: v1113(0x40) = CONST 
    0x1115: v1115 = MLOAD v1113(0x40)
    0x1118: v1118 = SUB v110f, v1115
    0x111a: LOG3 v1115, v1118, v10e4(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v10e3, v10cc
    0x111b: v111b(0x1) = CONST 
    0x1123: JUMP v46f(0x4ba)

    Begin block 0x4ba
    prev=[0x1072], succ=[]
    =================================
    0x4bb: v4bb(0x40) = CONST 
    0x4bd: v4bd = MLOAD v4bb(0x40)
    0x4c0: v4c0 = ISZERO v111b(0x1)
    0x4c1: v4c1 = ISZERO v4c0
    0x4c2: v4c2 = ISZERO v4c1
    0x4c3: v4c3 = ISZERO v4c2
    0x4c5: MSTORE v4bd, v4c3
    0x4c6: v4c6(0x20) = CONST 
    0x4c8: v4c8 = ADD v4c6(0x20), v4bd
    0x4cc: v4cc(0x40) = CONST 
    0x4ce: v4ce = MLOAD v4cc(0x40)
    0x4d1: v4d1 = SUB v4c8, v4ce
    0x4d3: RETURN v4ce, v4d1

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x4d4
    prev=[], succ=[0x4dc, 0x4e0]
    =================================
    0x4d5: v4d5 = CALLVALUE 
    0x4d7: v4d7 = ISZERO v4d5
    0x4d8: v4d8(0x4e0) = CONST 
    0x4db: JUMPI v4d8(0x4e0), v4d7

    Begin block 0x4dc
    prev=[0x4d4], succ=[]
    =================================
    0x4dc: v4dc(0x0) = CONST 
    0x4df: REVERT v4dc(0x0), v4dc(0x0)

    Begin block 0x4e0
    prev=[0x4d4], succ=[0x4f3, 0x4f7]
    =================================
    0x4e2: v4e2(0x5c4) = CONST 
    0x4e5: v4e5(0x4) = CONST 
    0x4e8: v4e8 = CALLDATASIZE 
    0x4e9: v4e9 = SUB v4e8, v4e5(0x4)
    0x4ea: v4ea(0x60) = CONST 
    0x4ed: v4ed = LT v4e9, v4ea(0x60)
    0x4ee: v4ee = ISZERO v4ed
    0x4ef: v4ef(0x4f7) = CONST 
    0x4f2: JUMPI v4ef(0x4f7), v4ee

    Begin block 0x4f3
    prev=[0x4e0], succ=[]
    =================================
    0x4f3: v4f3(0x0) = CONST 
    0x4f6: REVERT v4f3(0x0), v4f3(0x0)

    Begin block 0x4f7
    prev=[0x4e0], succ=[0x53a, 0x53e]
    =================================
    0x4f9: v4f9 = ADD v4e5(0x4), v4e9
    0x4fd: v4fd = CALLDATALOAD v4e5(0x4)
    0x4fe: v4fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x513: v513 = AND v4fe(0xffffffffffffffffffffffffffffffffffffffff), v4fd
    0x515: v515(0x20) = CONST 
    0x517: v517 = ADD v515(0x20), v4e5(0x4)
    0x51d: v51d = CALLDATALOAD v517
    0x51f: v51f(0x20) = CONST 
    0x521: v521 = ADD v51f(0x20), v517
    0x527: v527 = CALLDATALOAD v521
    0x529: v529(0x20) = CONST 
    0x52b: v52b = ADD v529(0x20), v521
    0x52d: v52d(0x100000000) = CONST 
    0x534: v534 = GT v527, v52d(0x100000000)
    0x535: v535 = ISZERO v534
    0x536: v536(0x53e) = CONST 
    0x539: JUMPI v536(0x53e), v535

    Begin block 0x53a
    prev=[0x4f7], succ=[]
    =================================
    0x53a: v53a(0x0) = CONST 
    0x53d: REVERT v53a(0x0), v53a(0x0)

    Begin block 0x53e
    prev=[0x4f7], succ=[0x54c, 0x550]
    =================================
    0x540: v540 = ADD v4e5(0x4), v527
    0x542: v542(0x20) = CONST 
    0x545: v545 = ADD v540, v542(0x20)
    0x546: v546 = GT v545, v4f9
    0x547: v547 = ISZERO v546
    0x548: v548(0x550) = CONST 
    0x54b: JUMPI v548(0x550), v547

    Begin block 0x54c
    prev=[0x53e], succ=[]
    =================================
    0x54c: v54c(0x0) = CONST 
    0x54f: REVERT v54c(0x0), v54c(0x0)

    Begin block 0x550
    prev=[0x53e], succ=[0x56e, 0x572]
    =================================
    0x552: v552 = CALLDATALOAD v540
    0x554: v554(0x20) = CONST 
    0x556: v556 = ADD v554(0x20), v540
    0x559: v559(0x1) = CONST 
    0x55c: v55c = MUL v552, v559(0x1)
    0x55e: v55e = ADD v556, v55c
    0x55f: v55f = GT v55e, v4f9
    0x560: v560(0x100000000) = CONST 
    0x567: v567 = GT v552, v560(0x100000000)
    0x568: v568 = OR v567, v55f
    0x569: v569 = ISZERO v568
    0x56a: v56a(0x572) = CONST 
    0x56d: JUMPI v56a(0x572), v569

    Begin block 0x56e
    prev=[0x550], succ=[]
    =================================
    0x56e: v56e(0x0) = CONST 
    0x571: REVERT v56e(0x0), v56e(0x0)

    Begin block 0x572
    prev=[0x550], succ=[0x1124]
    =================================
    0x577: v577(0x1f) = CONST 
    0x579: v579 = ADD v577(0x1f), v552
    0x57a: v57a(0x20) = CONST 
    0x57e: v57e = DIV v579, v57a(0x20)
    0x57f: v57f = MUL v57e, v57a(0x20)
    0x580: v580(0x20) = CONST 
    0x582: v582 = ADD v580(0x20), v57f
    0x583: v583(0x40) = CONST 
    0x585: v585 = MLOAD v583(0x40)
    0x588: v588 = ADD v585, v582
    0x589: v589(0x40) = CONST 
    0x58b: MSTORE v589(0x40), v588
    0x593: MSTORE v585, v552
    0x594: v594(0x20) = CONST 
    0x596: v596 = ADD v594(0x20), v585
    0x59c: CALLDATACOPY v596, v556, v552
    0x59d: v59d(0x0) = CONST 
    0x5a1: v5a1 = ADD v596, v552
    0x5a2: MSTORE v5a1, v59d(0x0)
    0x5a3: v5a3(0x1f) = CONST 
    0x5a5: v5a5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v5a3(0x1f)
    0x5a6: v5a6(0x1f) = CONST 
    0x5a9: v5a9 = ADD v552, v5a6(0x1f)
    0x5aa: v5aa = AND v5a9, v5a5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x5af: v5af = ADD v596, v5aa
    0x5c0: v5c0(0x1124) = CONST 
    0x5c3: JUMP v5c0(0x1124)

    Begin block 0x1124
    prev=[0x572], succ=[0x12ca]
    =================================
    0x1125: v1125(0x0) = CONST 
    0x1128: v1128(0x7) = CONST 
    0x112a: v112a(0x0) = CONST 
    0x112c: v112c = CALLER 
    0x112d: v112d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1142: v1142 = AND v112d(0xffffffffffffffffffffffffffffffffffffffff), v112c
    0x1143: v1143(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1158: v1158 = AND v1143(0xffffffffffffffffffffffffffffffffffffffff), v1142
    0x115a: MSTORE v112a(0x0), v1158
    0x115b: v115b(0x20) = CONST 
    0x115d: v115d(0x20) = ADD v115b(0x20), v112a(0x0)
    0x1160: MSTORE v115d(0x20), v1128(0x7)
    0x1161: v1161(0x20) = CONST 
    0x1163: v1163(0x40) = ADD v1161(0x20), v115d(0x20)
    0x1164: v1164(0x0) = CONST 
    0x1166: v1166 = SHA3 v1164(0x0), v1163(0x40)
    0x1167: v1167(0x0) = CONST 
    0x116a: v116a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117f: v117f = AND v116a(0xffffffffffffffffffffffffffffffffffffffff), v513
    0x1180: v1180(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1195: v1195 = AND v1180(0xffffffffffffffffffffffffffffffffffffffff), v117f
    0x1197: MSTORE v1167(0x0), v1195
    0x1198: v1198(0x20) = CONST 
    0x119a: v119a(0x20) = ADD v1198(0x20), v1167(0x0)
    0x119d: MSTORE v119a(0x20), v1166
    0x119e: v119e(0x20) = CONST 
    0x11a0: v11a0(0x40) = ADD v119e(0x20), v119a(0x20)
    0x11a1: v11a1(0x0) = CONST 
    0x11a3: v11a3 = SHA3 v11a1(0x0), v11a0(0x40)
    0x11a6: SSTORE v11a3, v51d
    0x11a9: v11a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11be: v11be = AND v11a9(0xffffffffffffffffffffffffffffffffffffffff), v513
    0x11bf: v11bf = CALLER 
    0x11c0: v11c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d5: v11d5 = AND v11c0(0xffffffffffffffffffffffffffffffffffffffff), v11bf
    0x11d6: v11d6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x11f8: v11f8(0x40) = CONST 
    0x11fa: v11fa = MLOAD v11f8(0x40)
    0x11fe: MSTORE v11fa, v51d
    0x11ff: v11ff(0x20) = CONST 
    0x1201: v1201 = ADD v11ff(0x20), v11fa
    0x1205: v1205(0x40) = CONST 
    0x1207: v1207 = MLOAD v1205(0x40)
    0x120a: v120a = SUB v1201, v1207
    0x120c: LOG3 v1207, v120a, v11d6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v11d5, v11be
    0x120e: v120e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1223: v1223 = AND v120e(0xffffffffffffffffffffffffffffffffffffffff), v513
    0x1224: v1224(0x8f4ffcb1) = CONST 
    0x1229: v1229 = CALLER 
    0x122b: v122b = ADDRESS 
    0x122d: v122d(0x40) = CONST 
    0x122f: v122f = MLOAD v122d(0x40)
    0x1231: v1231(0xffffffff) = CONST 
    0x1236: v1236(0x8f4ffcb1) = AND v1231(0xffffffff), v1224(0x8f4ffcb1)
    0x1237: v1237(0xe0) = CONST 
    0x1239: v1239(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = SHL v1237(0xe0), v1236(0x8f4ffcb1)
    0x123b: MSTORE v122f, v1239(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x123c: v123c(0x4) = CONST 
    0x123e: v123e = ADD v123c(0x4), v122f
    0x1241: v1241(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1256: v1256 = AND v1241(0xffffffffffffffffffffffffffffffffffffffff), v1229
    0x1257: v1257(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126c: v126c = AND v1257(0xffffffffffffffffffffffffffffffffffffffff), v1256
    0x126e: MSTORE v123e, v126c
    0x126f: v126f(0x20) = CONST 
    0x1271: v1271 = ADD v126f(0x20), v123e
    0x1274: MSTORE v1271, v51d
    0x1275: v1275(0x20) = CONST 
    0x1277: v1277 = ADD v1275(0x20), v1271
    0x1279: v1279(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x128e: v128e = AND v1279(0xffffffffffffffffffffffffffffffffffffffff), v122b
    0x128f: v128f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a4: v12a4 = AND v128f(0xffffffffffffffffffffffffffffffffffffffff), v128e
    0x12a6: MSTORE v1277, v12a4
    0x12a7: v12a7(0x20) = CONST 
    0x12a9: v12a9 = ADD v12a7(0x20), v1277
    0x12ab: v12ab(0x20) = CONST 
    0x12ad: v12ad = ADD v12ab(0x20), v12a9
    0x12b0: v12b0 = SUB v12ad, v123e
    0x12b2: MSTORE v12a9, v12b0
    0x12b6: v12b6 = MLOAD v585
    0x12b8: MSTORE v12ad, v12b6
    0x12b9: v12b9(0x20) = CONST 
    0x12bb: v12bb = ADD v12b9(0x20), v12ad
    0x12bf: v12bf = MLOAD v585
    0x12c1: v12c1(0x20) = CONST 
    0x12c3: v12c3 = ADD v12c1(0x20), v585
    0x12c8: v12c8(0x0) = CONST 
    0x7c7c: v7c7c(0x12ca) = CONST 
    0x7c9c: JUMP v7c7c(0x12ca)

    Begin block 0x12ca
    prev=[0x1124, 0x12d3], succ=[0x12d3, 0x12e5]
    =================================
    0x12ca_0x0: v12ca_0 = PHI v12c8(0x0), v12de
    0x12cd: v12cd = LT v12ca_0, v12bf
    0x12ce: v12ce = ISZERO v12cd
    0x12cf: v12cf(0x12e5) = CONST 
    0x12d2: JUMPI v12cf(0x12e5), v12ce

    Begin block 0x12d3
    prev=[0x12ca], succ=[0x12ca]
    =================================
    0x12d3_0x0: v12d3_0 = PHI v12c8(0x0), v12de
    0x12d5: v12d5 = ADD v12c3, v12d3_0
    0x12d6: v12d6 = MLOAD v12d5
    0x12d9: v12d9 = ADD v12bb, v12d3_0
    0x12da: MSTORE v12d9, v12d6
    0x12db: v12db(0x20) = CONST 
    0x12de: v12de = ADD v12d3_0, v12db(0x20)
    0x12e1: v12e1(0x12ca) = CONST 
    0x12e4: JUMP v12e1(0x12ca)

    Begin block 0x12e5
    prev=[0x12ca], succ=[0x12f9, 0x1312]
    =================================
    0x12ee: v12ee = ADD v12bf, v12bb
    0x12f0: v12f0(0x1f) = CONST 
    0x12f2: v12f2 = AND v12f0(0x1f), v12bf
    0x12f4: v12f4 = ISZERO v12f2
    0x12f5: v12f5(0x1312) = CONST 
    0x12f8: JUMPI v12f5(0x1312), v12f4

    Begin block 0x12f9
    prev=[0x12e5], succ=[0x1312]
    =================================
    0x12fb: v12fb = SUB v12ee, v12f2
    0x12fd: v12fd = MLOAD v12fb
    0x12fe: v12fe(0x1) = CONST 
    0x1301: v1301(0x20) = CONST 
    0x1303: v1303 = SUB v1301(0x20), v12f2
    0x1304: v1304(0x100) = CONST 
    0x1307: v1307 = EXP v1304(0x100), v1303
    0x1308: v1308 = SUB v1307, v12fe(0x1)
    0x1309: v1309 = NOT v1308
    0x130a: v130a = AND v1309, v12fd
    0x130c: MSTORE v12fb, v130a
    0x130d: v130d(0x20) = CONST 
    0x130f: v130f = ADD v130d(0x20), v12fb
    0x867c: v867c(0x1312) = CONST 
    0x869c: JUMP v867c(0x1312)

    Begin block 0x1312
    prev=[0x12e5, 0x12f9], succ=[0x1330, 0x1334]
    =================================
    0x1312_0x1: v1312_1 = PHI v12ee, v130f
    0x131b: v131b(0x0) = CONST 
    0x131d: v131d(0x40) = CONST 
    0x131f: v131f = MLOAD v131d(0x40)
    0x1322: v1322 = SUB v1312_1, v131f
    0x1324: v1324(0x0) = CONST 
    0x1328: v1328 = EXTCODESIZE v1223
    0x1329: v1329 = ISZERO v1328
    0x132b: v132b = ISZERO v1329
    0x132c: v132c(0x1334) = CONST 
    0x132f: JUMPI v132c(0x1334), v132b

    Begin block 0x1330
    prev=[0x1312], succ=[]
    =================================
    0x1330: v1330(0x0) = CONST 
    0x1333: REVERT v1330(0x0), v1330(0x0)

    Begin block 0x1334
    prev=[0x1312], succ=[0x133f, 0x1348]
    =================================
    0x1336: v1336 = GAS 
    0x1337: v1337 = CALL v1336, v1223, v1324(0x0), v131f, v1322, v131f, v131b(0x0)
    0x1338: v1338 = ISZERO v1337
    0x133a: v133a = ISZERO v1338
    0x133b: v133b(0x1348) = CONST 
    0x133e: JUMPI v133b(0x1348), v133a

    Begin block 0x133f
    prev=[0x1334], succ=[]
    =================================
    0x133f: v133f = RETURNDATASIZE 
    0x1340: v1340(0x0) = CONST 
    0x1343: RETURNDATACOPY v1340(0x0), v1340(0x0), v133f
    0x1344: v1344 = RETURNDATASIZE 
    0x1345: v1345(0x0) = CONST 
    0x1347: REVERT v1345(0x0), v1344

    Begin block 0x1348
    prev=[0x1334], succ=[0x5c4]
    =================================
    0x134d: v134d(0x1) = CONST 
    0x1356: JUMP v4e2(0x5c4)

    Begin block 0x5c4
    prev=[0x1348], succ=[]
    =================================
    0x5c5: v5c5(0x40) = CONST 
    0x5c7: v5c7 = MLOAD v5c5(0x40)
    0x5ca: v5ca = ISZERO v134d(0x1)
    0x5cb: v5cb = ISZERO v5ca
    0x5cc: v5cc = ISZERO v5cb
    0x5cd: v5cd = ISZERO v5cc
    0x5cf: MSTORE v5c7, v5cd
    0x5d0: v5d0(0x20) = CONST 
    0x5d2: v5d2 = ADD v5d0(0x20), v5c7
    0x5d6: v5d6(0x40) = CONST 
    0x5d8: v5d8 = MLOAD v5d6(0x40)
    0x5db: v5db = SUB v5d2, v5d8
    0x5dd: RETURN v5d8, v5db

}

function newOwner()() public {
    Begin block 0x5de
    prev=[], succ=[0x5e6, 0x5ea]
    =================================
    0x5df: v5df = CALLVALUE 
    0x5e1: v5e1 = ISZERO v5df
    0x5e2: v5e2(0x5ea) = CONST 
    0x5e5: JUMPI v5e2(0x5ea), v5e1

    Begin block 0x5e6
    prev=[0x5de], succ=[]
    =================================
    0x5e6: v5e6(0x0) = CONST 
    0x5e9: REVERT v5e6(0x0), v5e6(0x0)

    Begin block 0x5ea
    prev=[0x5de], succ=[0x1357]
    =================================
    0x5ec: v5ec(0x5f3) = CONST 
    0x5ef: v5ef(0x1357) = CONST 
    0x5f2: JUMP v5ef(0x1357)

    Begin block 0x1357
    prev=[0x5ea], succ=[0x5f3]
    =================================
    0x1358: v1358(0x1) = CONST 
    0x135a: v135a(0x0) = CONST 
    0x135d: v135d = SLOAD v1358(0x1)
    0x135f: v135f(0x100) = CONST 
    0x1362: v1362(0x1) = EXP v135f(0x100), v135a(0x0)
    0x1364: v1364 = DIV v135d, v1362(0x1)
    0x1365: v1365(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137a: v137a = AND v1365(0xffffffffffffffffffffffffffffffffffffffff), v1364
    0x137c: JUMP v5ec(0x5f3)

    Begin block 0x5f3
    prev=[0x1357], succ=[]
    =================================
    0x5f4: v5f4(0x40) = CONST 
    0x5f6: v5f6 = MLOAD v5f4(0x40)
    0x5f9: v5f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x60e: v60e = AND v5f9(0xffffffffffffffffffffffffffffffffffffffff), v137a
    0x60f: v60f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x624: v624 = AND v60f(0xffffffffffffffffffffffffffffffffffffffff), v60e
    0x626: MSTORE v5f6, v624
    0x627: v627(0x20) = CONST 
    0x629: v629 = ADD v627(0x20), v5f6
    0x62d: v62d(0x40) = CONST 
    0x62f: v62f = MLOAD v62d(0x40)
    0x632: v632 = SUB v629, v62f
    0x634: RETURN v62f, v632

}

function transferAnyERC20Token(address,uint256)() public {
    Begin block 0x635
    prev=[], succ=[0x63d, 0x641]
    =================================
    0x636: v636 = CALLVALUE 
    0x638: v638 = ISZERO v636
    0x639: v639(0x641) = CONST 
    0x63c: JUMPI v639(0x641), v638

    Begin block 0x63d
    prev=[0x635], succ=[]
    =================================
    0x63d: v63d(0x0) = CONST 
    0x640: REVERT v63d(0x0), v63d(0x0)

    Begin block 0x641
    prev=[0x635], succ=[0x654, 0x658]
    =================================
    0x643: v643(0x68e) = CONST 
    0x646: v646(0x4) = CONST 
    0x649: v649 = CALLDATASIZE 
    0x64a: v64a = SUB v649, v646(0x4)
    0x64b: v64b(0x40) = CONST 
    0x64e: v64e = LT v64a, v64b(0x40)
    0x64f: v64f = ISZERO v64e
    0x650: v650(0x658) = CONST 
    0x653: JUMPI v650(0x658), v64f

    Begin block 0x654
    prev=[0x641], succ=[]
    =================================
    0x654: v654(0x0) = CONST 
    0x657: REVERT v654(0x0), v654(0x0)

    Begin block 0x658
    prev=[0x641], succ=[0x137d]
    =================================
    0x65a: v65a = ADD v646(0x4), v64a
    0x65e: v65e = CALLDATALOAD v646(0x4)
    0x65f: v65f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x674: v674 = AND v65f(0xffffffffffffffffffffffffffffffffffffffff), v65e
    0x676: v676(0x20) = CONST 
    0x678: v678 = ADD v676(0x20), v646(0x4)
    0x67e: v67e = CALLDATALOAD v678
    0x680: v680(0x20) = CONST 
    0x682: v682 = ADD v680(0x20), v678
    0x68a: v68a(0x137d) = CONST 
    0x68d: JUMP v68a(0x137d)

    Begin block 0x137d
    prev=[0x658], succ=[0x13d4, 0x13d8]
    =================================
    0x137e: v137e(0x0) = CONST 
    0x1381: v1381(0x0) = CONST 
    0x1384: v1384 = SLOAD v137e(0x0)
    0x1386: v1386(0x100) = CONST 
    0x1389: v1389(0x1) = EXP v1386(0x100), v1381(0x0)
    0x138b: v138b = DIV v1384, v1389(0x1)
    0x138c: v138c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a1: v13a1 = AND v138c(0xffffffffffffffffffffffffffffffffffffffff), v138b
    0x13a2: v13a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b7: v13b7 = AND v13a2(0xffffffffffffffffffffffffffffffffffffffff), v13a1
    0x13b8: v13b8 = CALLER 
    0x13b9: v13b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ce: v13ce = AND v13b9(0xffffffffffffffffffffffffffffffffffffffff), v13b8
    0x13cf: v13cf = EQ v13ce, v13b7
    0x13d0: v13d0(0x13d8) = CONST 
    0x13d3: JUMPI v13d0(0x13d8), v13cf

    Begin block 0x13d4
    prev=[0x137d], succ=[]
    =================================
    0x13d4: v13d4(0x0) = CONST 
    0x13d7: REVERT v13d4(0x0), v13d4(0x0)

    Begin block 0x13d8
    prev=[0x137d], succ=[0x147c, 0x1480]
    =================================
    0x13da: v13da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ef: v13ef = AND v13da(0xffffffffffffffffffffffffffffffffffffffff), v674
    0x13f0: v13f0(0xa9059cbb) = CONST 
    0x13f5: v13f5(0x0) = CONST 
    0x13f9: v13f9 = SLOAD v13f5(0x0)
    0x13fb: v13fb(0x100) = CONST 
    0x13fe: v13fe(0x1) = EXP v13fb(0x100), v13f5(0x0)
    0x1400: v1400 = DIV v13f9, v13fe(0x1)
    0x1401: v1401(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1416: v1416 = AND v1401(0xffffffffffffffffffffffffffffffffffffffff), v1400
    0x1418: v1418(0x40) = CONST 
    0x141a: v141a = MLOAD v1418(0x40)
    0x141c: v141c(0xffffffff) = CONST 
    0x1421: v1421(0xa9059cbb) = AND v141c(0xffffffff), v13f0(0xa9059cbb)
    0x1422: v1422(0xe0) = CONST 
    0x1424: v1424(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = SHL v1422(0xe0), v1421(0xa9059cbb)
    0x1426: MSTORE v141a, v1424(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1427: v1427(0x4) = CONST 
    0x1429: v1429 = ADD v1427(0x4), v141a
    0x142c: v142c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1441: v1441 = AND v142c(0xffffffffffffffffffffffffffffffffffffffff), v1416
    0x1442: v1442(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1457: v1457 = AND v1442(0xffffffffffffffffffffffffffffffffffffffff), v1441
    0x1459: MSTORE v1429, v1457
    0x145a: v145a(0x20) = CONST 
    0x145c: v145c = ADD v145a(0x20), v1429
    0x145f: MSTORE v145c, v67e
    0x1460: v1460(0x20) = CONST 
    0x1462: v1462 = ADD v1460(0x20), v145c
    0x1467: v1467(0x20) = CONST 
    0x1469: v1469(0x40) = CONST 
    0x146b: v146b = MLOAD v1469(0x40)
    0x146e: v146e = SUB v1462, v146b
    0x1470: v1470(0x0) = CONST 
    0x1474: v1474 = EXTCODESIZE v13ef
    0x1475: v1475 = ISZERO v1474
    0x1477: v1477 = ISZERO v1475
    0x1478: v1478(0x1480) = CONST 
    0x147b: JUMPI v1478(0x1480), v1477

    Begin block 0x147c
    prev=[0x13d8], succ=[]
    =================================
    0x147c: v147c(0x0) = CONST 
    0x147f: REVERT v147c(0x0), v147c(0x0)

    Begin block 0x1480
    prev=[0x13d8], succ=[0x148b, 0x1494]
    =================================
    0x1482: v1482 = GAS 
    0x1483: v1483 = CALL v1482, v13ef, v1470(0x0), v146b, v146e, v146b, v1467(0x20)
    0x1484: v1484 = ISZERO v1483
    0x1486: v1486 = ISZERO v1484
    0x1487: v1487(0x1494) = CONST 
    0x148a: JUMPI v1487(0x1494), v1486

    Begin block 0x148b
    prev=[0x1480], succ=[]
    =================================
    0x148b: v148b = RETURNDATASIZE 
    0x148c: v148c(0x0) = CONST 
    0x148f: RETURNDATACOPY v148c(0x0), v148c(0x0), v148b
    0x1490: v1490 = RETURNDATASIZE 
    0x1491: v1491(0x0) = CONST 
    0x1493: REVERT v1491(0x0), v1490

    Begin block 0x1494
    prev=[0x1480], succ=[0x14a6, 0x14aa]
    =================================
    0x1499: v1499(0x40) = CONST 
    0x149b: v149b = MLOAD v1499(0x40)
    0x149c: v149c = RETURNDATASIZE 
    0x149d: v149d(0x20) = CONST 
    0x14a0: v14a0 = LT v149c, v149d(0x20)
    0x14a1: v14a1 = ISZERO v14a0
    0x14a2: v14a2(0x14aa) = CONST 
    0x14a5: JUMPI v14a2(0x14aa), v14a1

    Begin block 0x14a6
    prev=[0x1494], succ=[]
    =================================
    0x14a6: v14a6(0x0) = CONST 
    0x14a9: REVERT v14a6(0x0), v14a6(0x0)

    Begin block 0x14aa
    prev=[0x1494], succ=[0x68e]
    =================================
    0x14ac: v14ac = ADD v149b, v149c
    0x14b0: v14b0 = MLOAD v149b
    0x14b2: v14b2(0x20) = CONST 
    0x14b4: v14b4 = ADD v14b2(0x20), v149b
    0x14c2: JUMP v643(0x68e)

    Begin block 0x68e
    prev=[0x14aa], succ=[]
    =================================
    0x68f: v68f(0x40) = CONST 
    0x691: v691 = MLOAD v68f(0x40)
    0x694: v694 = ISZERO v14b0
    0x695: v695 = ISZERO v694
    0x696: v696 = ISZERO v695
    0x697: v697 = ISZERO v696
    0x699: MSTORE v691, v697
    0x69a: v69a(0x20) = CONST 
    0x69c: v69c = ADD v69a(0x20), v691
    0x6a0: v6a0(0x40) = CONST 
    0x6a2: v6a2 = MLOAD v6a0(0x40)
    0x6a5: v6a5 = SUB v69c, v6a2
    0x6a7: RETURN v6a2, v6a5

}

function allowance(address,address)() public {
    Begin block 0x6a8
    prev=[], succ=[0x6b0, 0x6b4]
    =================================
    0x6a9: v6a9 = CALLVALUE 
    0x6ab: v6ab = ISZERO v6a9
    0x6ac: v6ac(0x6b4) = CONST 
    0x6af: JUMPI v6ac(0x6b4), v6ab

    Begin block 0x6b0
    prev=[0x6a8], succ=[]
    =================================
    0x6b0: v6b0(0x0) = CONST 
    0x6b3: REVERT v6b0(0x0), v6b0(0x0)

    Begin block 0x6b4
    prev=[0x6a8], succ=[0x6c7, 0x6cb]
    =================================
    0x6b6: v6b6(0x717) = CONST 
    0x6b9: v6b9(0x4) = CONST 
    0x6bc: v6bc = CALLDATASIZE 
    0x6bd: v6bd = SUB v6bc, v6b9(0x4)
    0x6be: v6be(0x40) = CONST 
    0x6c1: v6c1 = LT v6bd, v6be(0x40)
    0x6c2: v6c2 = ISZERO v6c1
    0x6c3: v6c3(0x6cb) = CONST 
    0x6c6: JUMPI v6c3(0x6cb), v6c2

    Begin block 0x6c7
    prev=[0x6b4], succ=[]
    =================================
    0x6c7: v6c7(0x0) = CONST 
    0x6ca: REVERT v6c7(0x0), v6c7(0x0)

    Begin block 0x6cb
    prev=[0x6b4], succ=[0x14c3]
    =================================
    0x6cd: v6cd = ADD v6b9(0x4), v6bd
    0x6d1: v6d1 = CALLDATALOAD v6b9(0x4)
    0x6d2: v6d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e7: v6e7 = AND v6d2(0xffffffffffffffffffffffffffffffffffffffff), v6d1
    0x6e9: v6e9(0x20) = CONST 
    0x6eb: v6eb = ADD v6e9(0x20), v6b9(0x4)
    0x6f1: v6f1 = CALLDATALOAD v6eb
    0x6f2: v6f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x707: v707 = AND v6f2(0xffffffffffffffffffffffffffffffffffffffff), v6f1
    0x709: v709(0x20) = CONST 
    0x70b: v70b = ADD v709(0x20), v6eb
    0x713: v713(0x14c3) = CONST 
    0x716: JUMP v713(0x14c3)

    Begin block 0x14c3
    prev=[0x6cb], succ=[0x717]
    =================================
    0x14c4: v14c4(0x0) = CONST 
    0x14c6: v14c6(0x7) = CONST 
    0x14c8: v14c8(0x0) = CONST 
    0x14cb: v14cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e0: v14e0 = AND v14cb(0xffffffffffffffffffffffffffffffffffffffff), v6e7
    0x14e1: v14e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f6: v14f6 = AND v14e1(0xffffffffffffffffffffffffffffffffffffffff), v14e0
    0x14f8: MSTORE v14c8(0x0), v14f6
    0x14f9: v14f9(0x20) = CONST 
    0x14fb: v14fb(0x20) = ADD v14f9(0x20), v14c8(0x0)
    0x14fe: MSTORE v14fb(0x20), v14c6(0x7)
    0x14ff: v14ff(0x20) = CONST 
    0x1501: v1501(0x40) = ADD v14ff(0x20), v14fb(0x20)
    0x1502: v1502(0x0) = CONST 
    0x1504: v1504 = SHA3 v1502(0x0), v1501(0x40)
    0x1505: v1505(0x0) = CONST 
    0x1508: v1508(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x151d: v151d = AND v1508(0xffffffffffffffffffffffffffffffffffffffff), v707
    0x151e: v151e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1533: v1533 = AND v151e(0xffffffffffffffffffffffffffffffffffffffff), v151d
    0x1535: MSTORE v1505(0x0), v1533
    0x1536: v1536(0x20) = CONST 
    0x1538: v1538(0x20) = ADD v1536(0x20), v1505(0x0)
    0x153b: MSTORE v1538(0x20), v1504
    0x153c: v153c(0x20) = CONST 
    0x153e: v153e(0x40) = ADD v153c(0x20), v1538(0x20)
    0x153f: v153f(0x0) = CONST 
    0x1541: v1541 = SHA3 v153f(0x0), v153e(0x40)
    0x1542: v1542 = SLOAD v1541
    0x1549: JUMP v6b6(0x717)

    Begin block 0x717
    prev=[0x14c3], succ=[]
    =================================
    0x718: v718(0x40) = CONST 
    0x71a: v71a = MLOAD v718(0x40)
    0x71e: MSTORE v71a, v1542
    0x71f: v71f(0x20) = CONST 
    0x721: v721 = ADD v71f(0x20), v71a
    0x725: v725(0x40) = CONST 
    0x727: v727 = MLOAD v725(0x40)
    0x72a: v72a = SUB v721, v727
    0x72c: RETURN v727, v72a

}

function transferOwnership(address)() public {
    Begin block 0x72d
    prev=[], succ=[0x735, 0x739]
    =================================
    0x72e: v72e = CALLVALUE 
    0x730: v730 = ISZERO v72e
    0x731: v731(0x739) = CONST 
    0x734: JUMPI v731(0x739), v730

    Begin block 0x735
    prev=[0x72d], succ=[]
    =================================
    0x735: v735(0x0) = CONST 
    0x738: REVERT v735(0x0), v735(0x0)

    Begin block 0x739
    prev=[0x72d], succ=[0x74c, 0x750]
    =================================
    0x73b: v73b(0x77c) = CONST 
    0x73e: v73e(0x4) = CONST 
    0x741: v741 = CALLDATASIZE 
    0x742: v742 = SUB v741, v73e(0x4)
    0x743: v743(0x20) = CONST 
    0x746: v746 = LT v742, v743(0x20)
    0x747: v747 = ISZERO v746
    0x748: v748(0x750) = CONST 
    0x74b: JUMPI v748(0x750), v747

    Begin block 0x74c
    prev=[0x739], succ=[]
    =================================
    0x74c: v74c(0x0) = CONST 
    0x74f: REVERT v74c(0x0), v74c(0x0)

    Begin block 0x750
    prev=[0x739], succ=[0x154a]
    =================================
    0x752: v752 = ADD v73e(0x4), v742
    0x756: v756 = CALLDATALOAD v73e(0x4)
    0x757: v757(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76c: v76c = AND v757(0xffffffffffffffffffffffffffffffffffffffff), v756
    0x76e: v76e(0x20) = CONST 
    0x770: v770 = ADD v76e(0x20), v73e(0x4)
    0x778: v778(0x154a) = CONST 
    0x77b: JUMP v778(0x154a)

    Begin block 0x154a
    prev=[0x750], succ=[0x159f, 0x15a3]
    =================================
    0x154b: v154b(0x0) = CONST 
    0x154f: v154f = SLOAD v154b(0x0)
    0x1551: v1551(0x100) = CONST 
    0x1554: v1554(0x1) = EXP v1551(0x100), v154b(0x0)
    0x1556: v1556 = DIV v154f, v1554(0x1)
    0x1557: v1557(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x156c: v156c = AND v1557(0xffffffffffffffffffffffffffffffffffffffff), v1556
    0x156d: v156d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1582: v1582 = AND v156d(0xffffffffffffffffffffffffffffffffffffffff), v156c
    0x1583: v1583 = CALLER 
    0x1584: v1584(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1599: v1599 = AND v1584(0xffffffffffffffffffffffffffffffffffffffff), v1583
    0x159a: v159a = EQ v1599, v1582
    0x159b: v159b(0x15a3) = CONST 
    0x159e: JUMPI v159b(0x15a3), v159a

    Begin block 0x159f
    prev=[0x154a], succ=[]
    =================================
    0x159f: v159f(0x0) = CONST 
    0x15a2: REVERT v159f(0x0), v159f(0x0)

    Begin block 0x15a3
    prev=[0x154a], succ=[0x77c]
    =================================
    0x15a5: v15a5(0x1) = CONST 
    0x15a7: v15a7(0x0) = CONST 
    0x15a9: v15a9(0x100) = CONST 
    0x15ac: v15ac(0x1) = EXP v15a9(0x100), v15a7(0x0)
    0x15ae: v15ae = SLOAD v15a5(0x1)
    0x15b0: v15b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15c5: v15c5(0xffffffffffffffffffffffffffffffffffffffff) = MUL v15b0(0xffffffffffffffffffffffffffffffffffffffff), v15ac(0x1)
    0x15c6: v15c6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v15c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x15c7: v15c7 = AND v15c6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v15ae
    0x15ca: v15ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15df: v15df = AND v15ca(0xffffffffffffffffffffffffffffffffffffffff), v76c
    0x15e0: v15e0 = MUL v15df, v15ac(0x1)
    0x15e1: v15e1 = OR v15e0, v15c7
    0x15e3: SSTORE v15a5(0x1), v15e1
    0x15e6: JUMP v73b(0x77c)

    Begin block 0x77c
    prev=[0x15a3], succ=[]
    =================================
    0x77d: STOP 

}

function 0x77e(v77earg0) private {
    Begin block 0x77e
    prev=[], succ=[0x7ce, 0x10d58]
    =================================
    0x77f: v77f(0x3) = CONST 
    0x782: v782 = SLOAD v77f(0x3)
    0x783: v783(0x1) = CONST 
    0x786: v786(0x1) = CONST 
    0x788: v788 = AND v786(0x1), v782
    0x789: v789 = ISZERO v788
    0x78a: v78a(0x100) = CONST 
    0x78d: v78d = MUL v78a(0x100), v789
    0x78e: v78e = SUB v78d, v783(0x1)
    0x78f: v78f = AND v78e, v782
    0x790: v790(0x2) = CONST 
    0x793: v793 = DIV v78f, v790(0x2)
    0x795: v795(0x1f) = CONST 
    0x797: v797 = ADD v795(0x1f), v793
    0x798: v798(0x20) = CONST 
    0x79c: v79c = DIV v797, v798(0x20)
    0x79d: v79d = MUL v79c, v798(0x20)
    0x79e: v79e(0x20) = CONST 
    0x7a0: v7a0 = ADD v79e(0x20), v79d
    0x7a1: v7a1(0x40) = CONST 
    0x7a3: v7a3 = MLOAD v7a1(0x40)
    0x7a6: v7a6 = ADD v7a3, v7a0
    0x7a7: v7a7(0x40) = CONST 
    0x7a9: MSTORE v7a7(0x40), v7a6
    0x7b0: MSTORE v7a3, v793
    0x7b1: v7b1(0x20) = CONST 
    0x7b3: v7b3 = ADD v7b1(0x20), v7a3
    0x7b6: v7b6 = SLOAD v77f(0x3)
    0x7b7: v7b7(0x1) = CONST 
    0x7ba: v7ba(0x1) = CONST 
    0x7bc: v7bc = AND v7ba(0x1), v7b6
    0x7bd: v7bd = ISZERO v7bc
    0x7be: v7be(0x100) = CONST 
    0x7c1: v7c1 = MUL v7be(0x100), v7bd
    0x7c2: v7c2 = SUB v7c1, v7b7(0x1)
    0x7c3: v7c3 = AND v7c2, v7b6
    0x7c4: v7c4(0x2) = CONST 
    0x7c7: v7c7 = DIV v7c3, v7c4(0x2)
    0x7c9: v7c9 = ISZERO v7c7
    0x7ca: v7ca(0x10d58) = CONST 
    0x7cd: JUMPI v7ca(0x10d58), v7c9

    Begin block 0x7ce
    prev=[0x77e], succ=[0x7d6, 0x7e9]
    =================================
    0x7cf: v7cf(0x1f) = CONST 
    0x7d1: v7d1 = LT v7cf(0x1f), v7c7
    0x7d2: v7d2(0x7e9) = CONST 
    0x7d5: JUMPI v7d2(0x7e9), v7d1

    Begin block 0x7d6
    prev=[0x7ce], succ=[0x10d7f]
    =================================
    0x7d6: v7d6(0x100) = CONST 
    0x7db: v7db = SLOAD v77f(0x3)
    0x7dc: v7dc = DIV v7db, v7d6(0x100)
    0x7dd: v7dd = MUL v7dc, v7d6(0x100)
    0x7df: MSTORE v7b3, v7dd
    0x7e1: v7e1(0x20) = CONST 
    0x7e3: v7e3 = ADD v7e1(0x20), v7b3
    0x7e5: v7e5(0x10d7f) = CONST 
    0x7e8: JUMP v7e5(0x10d7f)

    Begin block 0x10d7f
    prev=[0x7d6], succ=[]
    =================================
    0x10d86: RETURNPRIVATE v77earg0, v7a3, v77earg0

    Begin block 0x7e9
    prev=[0x7ce], succ=[0x7f7]
    =================================
    0x7eb: v7eb = ADD v7b3, v7c7
    0x7ee: v7ee(0x0) = CONST 
    0x7f0: MSTORE v7ee(0x0), v77f(0x3)
    0x7f1: v7f1(0x20) = CONST 
    0x7f3: v7f3(0x0) = CONST 
    0x7f5: v7f5 = SHA3 v7f3(0x0), v7f1(0x20)
    0x547c: v547c(0x7f7) = CONST 
    0x549c: JUMP v547c(0x7f7)

    Begin block 0x7f7
    prev=[0x7e9, 0x7f7], succ=[0x7f7, 0x80b]
    =================================
    0x7f7_0x0: v7f7_0 = PHI v7b3, v803
    0x7f7_0x1: v7f7_1 = PHI v7f5, v7ff
    0x7f9: v7f9 = SLOAD v7f7_1
    0x7fb: MSTORE v7f7_0, v7f9
    0x7fd: v7fd(0x1) = CONST 
    0x7ff: v7ff = ADD v7fd(0x1), v7f7_1
    0x801: v801(0x20) = CONST 
    0x803: v803 = ADD v801(0x20), v7f7_0
    0x806: v806 = GT v7eb, v803
    0x807: v807(0x7f7) = CONST 
    0x80a: JUMPI v807(0x7f7), v806

    Begin block 0x80b
    prev=[0x7f7], succ=[0x10df4]
    =================================
    0x80d: v80d = SUB v803, v7eb
    0x80e: v80e(0x1f) = CONST 
    0x810: v810 = AND v80e(0x1f), v80d
    0x812: v812 = ADD v7eb, v810
    0x5e7c: v5e7c(0x10df4) = CONST 
    0x5e9c: JUMP v5e7c(0x10df4)

    Begin block 0x10df4
    prev=[0x80b], succ=[]
    =================================
    0x10dfb: RETURNPRIVATE v77earg0, v7a3, v77earg0

    Begin block 0x10d58
    prev=[0x77e], succ=[]
    =================================
    0x10d5f: RETURNPRIVATE v77earg0, v7a3, v77earg0

}

function 0x90e(v90earg0) private {
    Begin block 0x90e
    prev=[], succ=[0x964]
    =================================
    0x90f: v90f(0x0) = CONST 
    0x911: v911(0x964) = CONST 
    0x914: v914(0x6) = CONST 
    0x916: v916(0x0) = CONST 
    0x919: v919(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92e: v92e(0x0) = AND v919(0xffffffffffffffffffffffffffffffffffffffff), v916(0x0)
    0x92f: v92f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x944: v944(0x0) = AND v92f(0xffffffffffffffffffffffffffffffffffffffff), v92e(0x0)
    0x946: MSTORE v916(0x0), v944(0x0)
    0x947: v947(0x20) = CONST 
    0x949: v949(0x20) = ADD v947(0x20), v916(0x0)
    0x94c: MSTORE v949(0x20), v914(0x6)
    0x94d: v94d(0x20) = CONST 
    0x94f: v94f(0x40) = ADD v94d(0x20), v949(0x20)
    0x950: v950(0x0) = CONST 
    0x952: v952 = SHA3 v950(0x0), v94f(0x40)
    0x953: v953 = SLOAD v952
    0x954: v954(0x5) = CONST 
    0x956: v956 = SLOAD v954(0x5)
    0x957: v957(0x15e7) = CONST 
    0x95d: v95d(0xffffffff) = CONST 
    0x962: v962(0x15e7) = AND v95d(0xffffffff), v957(0x15e7)
    0x963: v963_0 = CALLPRIVATE v962(0x15e7), v953, v956, v911(0x964)

    Begin block 0x964
    prev=[0x90e], succ=[]
    =================================
    0x968: RETURNPRIVATE v90earg0, v963_0

}

function 0xc27(vc27arg0) private {
    Begin block 0xc27
    prev=[], succ=[0xc7c, 0xc80]
    =================================
    0xc28: vc28(0x0) = CONST 
    0xc2c: vc2c = SLOAD vc28(0x0)
    0xc2e: vc2e(0x100) = CONST 
    0xc31: vc31(0x1) = EXP vc2e(0x100), vc28(0x0)
    0xc33: vc33 = DIV vc2c, vc31(0x1)
    0xc34: vc34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc49: vc49 = AND vc34(0xffffffffffffffffffffffffffffffffffffffff), vc33
    0xc4a: vc4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5f: vc5f = AND vc4a(0xffffffffffffffffffffffffffffffffffffffff), vc49
    0xc60: vc60 = CALLER 
    0xc61: vc61(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc76: vc76 = AND vc61(0xffffffffffffffffffffffffffffffffffffffff), vc60
    0xc77: vc77 = EQ vc76, vc5f
    0xc78: vc78(0xc80) = CONST 
    0xc7b: JUMPI vc78(0xc80), vc77

    Begin block 0xc7c
    prev=[0xc27], succ=[]
    =================================
    0xc7c: vc7c(0x0) = CONST 
    0xc7f: REVERT vc7c(0x0), vc7c(0x0)

    Begin block 0xc80
    prev=[0xc27], succ=[0xcd4, 0xcdd]
    =================================
    0xc81: vc81 = CALLER 
    0xc82: vc82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc97: vc97 = AND vc82(0xffffffffffffffffffffffffffffffffffffffff), vc81
    0xc98: vc98(0x8fc) = CONST 
    0xc9b: vc9b = ADDRESS 
    0xc9c: vc9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb1: vcb1 = AND vc9c(0xffffffffffffffffffffffffffffffffffffffff), vc9b
    0xcb2: vcb2 = BALANCE vcb1
    0xcb5: vcb5 = ISZERO vcb2
    0xcb6: vcb6 = MUL vcb5, vc98(0x8fc)
    0xcb8: vcb8(0x40) = CONST 
    0xcba: vcba = MLOAD vcb8(0x40)
    0xcbb: vcbb(0x0) = CONST 
    0xcbd: vcbd(0x40) = CONST 
    0xcbf: vcbf = MLOAD vcbd(0x40)
    0xcc2: vcc2 = SUB vcba, vcbf
    0xcc7: vcc7 = CALL vcb6, vc97, vcb2, vcbf, vcc2, vcbf, vcbb(0x0)
    0xccd: vccd = ISZERO vcc7
    0xccf: vccf = ISZERO vccd
    0xcd0: vcd0(0xcdd) = CONST 
    0xcd3: JUMPI vcd0(0xcdd), vccf

    Begin block 0xcd4
    prev=[0xc80], succ=[]
    =================================
    0xcd4: vcd4 = RETURNDATASIZE 
    0xcd5: vcd5(0x0) = CONST 
    0xcd8: RETURNDATACOPY vcd5(0x0), vcd5(0x0), vcd4
    0xcd9: vcd9 = RETURNDATASIZE 
    0xcda: vcda(0x0) = CONST 
    0xcdc: REVERT vcda(0x0), vcd9

    Begin block 0xcdd
    prev=[0xc80], succ=[]
    =================================
    0xcdf: RETURNPRIVATE vc27arg0

}

function 0xeeb(veebarg0) private {
    Begin block 0xeeb
    prev=[], succ=[0xf3b, 0x10da6]
    =================================
    0xeec: veec(0x2) = CONST 
    0xeef: veef = SLOAD veec(0x2)
    0xef0: vef0(0x1) = CONST 
    0xef3: vef3(0x1) = CONST 
    0xef5: vef5 = AND vef3(0x1), veef
    0xef6: vef6 = ISZERO vef5
    0xef7: vef7(0x100) = CONST 
    0xefa: vefa = MUL vef7(0x100), vef6
    0xefb: vefb = SUB vefa, vef0(0x1)
    0xefc: vefc = AND vefb, veef
    0xefd: vefd(0x2) = CONST 
    0xf00: vf00 = DIV vefc, vefd(0x2)
    0xf02: vf02(0x1f) = CONST 
    0xf04: vf04 = ADD vf02(0x1f), vf00
    0xf05: vf05(0x20) = CONST 
    0xf09: vf09 = DIV vf04, vf05(0x20)
    0xf0a: vf0a = MUL vf09, vf05(0x20)
    0xf0b: vf0b(0x20) = CONST 
    0xf0d: vf0d = ADD vf0b(0x20), vf0a
    0xf0e: vf0e(0x40) = CONST 
    0xf10: vf10 = MLOAD vf0e(0x40)
    0xf13: vf13 = ADD vf10, vf0d
    0xf14: vf14(0x40) = CONST 
    0xf16: MSTORE vf14(0x40), vf13
    0xf1d: MSTORE vf10, vf00
    0xf1e: vf1e(0x20) = CONST 
    0xf20: vf20 = ADD vf1e(0x20), vf10
    0xf23: vf23 = SLOAD veec(0x2)
    0xf24: vf24(0x1) = CONST 
    0xf27: vf27(0x1) = CONST 
    0xf29: vf29 = AND vf27(0x1), vf23
    0xf2a: vf2a = ISZERO vf29
    0xf2b: vf2b(0x100) = CONST 
    0xf2e: vf2e = MUL vf2b(0x100), vf2a
    0xf2f: vf2f = SUB vf2e, vf24(0x1)
    0xf30: vf30 = AND vf2f, vf23
    0xf31: vf31(0x2) = CONST 
    0xf34: vf34 = DIV vf30, vf31(0x2)
    0xf36: vf36 = ISZERO vf34
    0xf37: vf37(0x10da6) = CONST 
    0xf3a: JUMPI vf37(0x10da6), vf36

    Begin block 0xf3b
    prev=[0xeeb], succ=[0xf43, 0xf56]
    =================================
    0xf3c: vf3c(0x1f) = CONST 
    0xf3e: vf3e = LT vf3c(0x1f), vf34
    0xf3f: vf3f(0xf56) = CONST 
    0xf42: JUMPI vf3f(0xf56), vf3e

    Begin block 0xf43
    prev=[0xf3b], succ=[0x10dcd]
    =================================
    0xf43: vf43(0x100) = CONST 
    0xf48: vf48 = SLOAD veec(0x2)
    0xf49: vf49 = DIV vf48, vf43(0x100)
    0xf4a: vf4a = MUL vf49, vf43(0x100)
    0xf4c: MSTORE vf20, vf4a
    0xf4e: vf4e(0x20) = CONST 
    0xf50: vf50 = ADD vf4e(0x20), vf20
    0xf52: vf52(0x10dcd) = CONST 
    0xf55: JUMP vf52(0x10dcd)

    Begin block 0x10dcd
    prev=[0xf43], succ=[]
    =================================
    0x10dd4: RETURNPRIVATE veebarg0, vf10, veebarg0

    Begin block 0xf56
    prev=[0xf3b], succ=[0xf64]
    =================================
    0xf58: vf58 = ADD vf20, vf34
    0xf5b: vf5b(0x0) = CONST 
    0xf5d: MSTORE vf5b(0x0), veec(0x2)
    0xf5e: vf5e(0x20) = CONST 
    0xf60: vf60(0x0) = CONST 
    0xf62: vf62 = SHA3 vf60(0x0), vf5e(0x20)
    0x687c: v687c(0xf64) = CONST 
    0x689c: JUMP v687c(0xf64)

    Begin block 0xf64
    prev=[0xf56, 0xf64], succ=[0xf64, 0xf78]
    =================================
    0xf64_0x0: vf64_0 = PHI vf20, vf70
    0xf64_0x1: vf64_1 = PHI vf62, vf6c
    0xf66: vf66 = SLOAD vf64_1
    0xf68: MSTORE vf64_0, vf66
    0xf6a: vf6a(0x1) = CONST 
    0xf6c: vf6c = ADD vf6a(0x1), vf64_1
    0xf6e: vf6e(0x20) = CONST 
    0xf70: vf70 = ADD vf6e(0x20), vf64_0
    0xf73: vf73 = GT vf58, vf70
    0xf74: vf74(0xf64) = CONST 
    0xf77: JUMPI vf74(0xf64), vf73

    Begin block 0xf78
    prev=[0xf64], succ=[0x10e1b]
    =================================
    0xf7a: vf7a = SUB vf70, vf58
    0xf7b: vf7b(0x1f) = CONST 
    0xf7d: vf7d = AND vf7b(0x1f), vf7a
    0xf7f: vf7f = ADD vf58, vf7d
    0x727c: v727c(0x10e1b) = CONST 
    0x729c: JUMP v727c(0x10e1b)

    Begin block 0x10e1b
    prev=[0xf78], succ=[]
    =================================
    0x10e22: RETURNPRIVATE veebarg0, vf10, veebarg0

    Begin block 0x10da6
    prev=[0xeeb], succ=[]
    =================================
    0x10dad: RETURNPRIVATE veebarg0, vf10, veebarg0

}

function fallback()() public {
    Begin block 0xf3
    prev=[], succ=[]
    =================================
    0xf4: STOP 

}

function name()() public {
    Begin block 0xf5
    prev=[], succ=[0xfd, 0x101]
    =================================
    0xf6: vf6 = CALLVALUE 
    0xf8: vf8 = ISZERO vf6
    0xf9: vf9(0x101) = CONST 
    0xfc: JUMPI vf9(0x101), vf8

    Begin block 0xfd
    prev=[0xf5], succ=[]
    =================================
    0xfd: vfd(0x0) = CONST 
    0x100: REVERT vfd(0x0), vfd(0x0)

    Begin block 0x101
    prev=[0xf5], succ=[0x10a]
    =================================
    0x103: v103(0x10a) = CONST 
    0x106: v106(0x77e) = CONST 
    0x109: v109_0, v109_1 = CALLPRIVATE v106(0x77e), v103(0x10a)

    Begin block 0x10a
    prev=[0x101], succ=[0x12f]
    =================================
    0x10b: v10b(0x40) = CONST 
    0x10d: v10d = MLOAD v10b(0x40)
    0x110: v110(0x20) = CONST 
    0x112: v112 = ADD v110(0x20), v10d
    0x115: v115 = SUB v112, v10d
    0x117: MSTORE v10d, v115
    0x11b: v11b = MLOAD v109_0
    0x11d: MSTORE v112, v11b
    0x11e: v11e(0x20) = CONST 
    0x120: v120 = ADD v11e(0x20), v112
    0x124: v124 = MLOAD v109_0
    0x126: v126(0x20) = CONST 
    0x128: v128 = ADD v126(0x20), v109_0
    0x12d: v12d(0x0) = CONST 
    0x2c7c: v2c7c(0x12f) = CONST 
    0x2c9c: JUMP v2c7c(0x12f)

    Begin block 0x12f
    prev=[0x10a, 0x138], succ=[0x138, 0x14a]
    =================================
    0x12f_0x0: v12f_0 = PHI v12d(0x0), v143
    0x132: v132 = LT v12f_0, v124
    0x133: v133 = ISZERO v132
    0x134: v134(0x14a) = CONST 
    0x137: JUMPI v134(0x14a), v133

    Begin block 0x138
    prev=[0x12f], succ=[0x12f]
    =================================
    0x138_0x0: v138_0 = PHI v12d(0x0), v143
    0x13a: v13a = ADD v128, v138_0
    0x13b: v13b = MLOAD v13a
    0x13e: v13e = ADD v120, v138_0
    0x13f: MSTORE v13e, v13b
    0x140: v140(0x20) = CONST 
    0x143: v143 = ADD v138_0, v140(0x20)
    0x146: v146(0x12f) = CONST 
    0x149: JUMP v146(0x12f)

    Begin block 0x14a
    prev=[0x12f], succ=[0x15e, 0x177]
    =================================
    0x153: v153 = ADD v124, v120
    0x155: v155(0x1f) = CONST 
    0x157: v157 = AND v155(0x1f), v124
    0x159: v159 = ISZERO v157
    0x15a: v15a(0x177) = CONST 
    0x15d: JUMPI v15a(0x177), v159

    Begin block 0x15e
    prev=[0x14a], succ=[0x177]
    =================================
    0x160: v160 = SUB v153, v157
    0x162: v162 = MLOAD v160
    0x163: v163(0x1) = CONST 
    0x166: v166(0x20) = CONST 
    0x168: v168 = SUB v166(0x20), v157
    0x169: v169(0x100) = CONST 
    0x16c: v16c = EXP v169(0x100), v168
    0x16d: v16d = SUB v16c, v163(0x1)
    0x16e: v16e = NOT v16d
    0x16f: v16f = AND v16e, v162
    0x171: MSTORE v160, v16f
    0x172: v172(0x20) = CONST 
    0x174: v174 = ADD v172(0x20), v160
    0x367c: v367c(0x177) = CONST 
    0x369c: JUMP v367c(0x177)

    Begin block 0x177
    prev=[0x14a, 0x15e], succ=[]
    =================================
    0x177_0x1: v177_1 = PHI v153, v174
    0x17d: v17d(0x40) = CONST 
    0x17f: v17f = MLOAD v17d(0x40)
    0x182: v182 = SUB v177_1, v17f
    0x184: RETURN v17f, v182

}

