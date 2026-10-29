// ---- Gigahorse recovered facts ----
// Contract: b05_contract_175
// Public functions (22):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   blacklist(address)  [0xf9f92be4]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   distributionFinished()  [0xc108d542]
//   fallback()  [0x00000000]
//   fallback()  [0xaa6ca808]
//   finishDistribution()  [0x9b1cbccc]
//   getTokenBalance(address,address)  [0xc489744b]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalDistributed()  [0xefca2eed]
//   totalRemaining()  [0xd8a54360]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   value()  [0x3fa4f245]
//   withdraw()  [0x3ccfd60b]
//   withdrawForeignTokens(address)  [0xe58fc54c]
// Storage (9 entries):
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x9_0_0]
// Access-guarded functions (6):
//   burn(uint256) guarded by 0x2
//   burn(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   fallback() guarded by 0x4
//   finishDistribution() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x2
//   transferFrom(address,address,uint256) guarded by 0x3
//   withdrawForeignTokens(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x309e8]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x22de8: v22de8(0x309e8) = CONST 
    0x22e08: JUMPI v22de8(0x309e8), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x313e8]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x6fdde03) = CONST 
    0x22: v22 = EQ v1b, v1c(0x6fdde03)
    0x237e8: v237e8(0x313e8) = CONST 
    0x23808: JUMPI v237e8(0x313e8), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x31de8]
    =================================
    0x28: v28(0x95ea7b3) = CONST 
    0x2d: v2d = EQ v28(0x95ea7b3), v1b
    0x241e8: v241e8(0x31de8) = CONST 
    0x24208: JUMPI v241e8(0x31de8), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x327e8]
    =================================
    0x33: v33(0x18160ddd) = CONST 
    0x38: v38 = EQ v33(0x18160ddd), v1b
    0x24be8: v24be8(0x327e8) = CONST 
    0x24c08: JUMPI v24be8(0x327e8), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x331e8]
    =================================
    0x3e: v3e(0x23b872dd) = CONST 
    0x43: v43 = EQ v3e(0x23b872dd), v1b
    0x255e8: v255e8(0x331e8) = CONST 
    0x25608: JUMPI v255e8(0x331e8), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x33be8]
    =================================
    0x49: v49(0x313ce567) = CONST 
    0x4e: v4e = EQ v49(0x313ce567), v1b
    0x25fe8: v25fe8(0x33be8) = CONST 
    0x26008: JUMPI v25fe8(0x33be8), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x345e8]
    =================================
    0x54: v54(0x3ccfd60b) = CONST 
    0x59: v59 = EQ v54(0x3ccfd60b), v1b
    0x269e8: v269e8(0x345e8) = CONST 
    0x26a08: JUMPI v269e8(0x345e8), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x34fe8]
    =================================
    0x5f: v5f(0x3fa4f245) = CONST 
    0x64: v64 = EQ v5f(0x3fa4f245), v1b
    0x273e8: v273e8(0x34fe8) = CONST 
    0x27408: JUMPI v273e8(0x34fe8), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x359e8]
    =================================
    0x6a: v6a(0x42966c68) = CONST 
    0x6f: v6f = EQ v6a(0x42966c68), v1b
    0x27de8: v27de8(0x359e8) = CONST 
    0x27e08: JUMPI v27de8(0x359e8), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x363e8]
    =================================
    0x75: v75(0x70a08231) = CONST 
    0x7a: v7a = EQ v75(0x70a08231), v1b
    0x287e8: v287e8(0x363e8) = CONST 
    0x28808: JUMPI v287e8(0x363e8), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x36de8]
    =================================
    0x80: v80(0x95d89b41) = CONST 
    0x85: v85 = EQ v80(0x95d89b41), v1b
    0x291e8: v291e8(0x36de8) = CONST 
    0x29208: JUMPI v291e8(0x36de8), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x377e8]
    =================================
    0x8b: v8b(0x9b1cbccc) = CONST 
    0x90: v90 = EQ v8b(0x9b1cbccc), v1b
    0x29be8: v29be8(0x377e8) = CONST 
    0x29c08: JUMPI v29be8(0x377e8), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x381e8]
    =================================
    0x96: v96(0xa9059cbb) = CONST 
    0x9b: v9b = EQ v96(0xa9059cbb), v1b
    0x2a5e8: v2a5e8(0x381e8) = CONST 
    0x2a608: JUMPI v2a5e8(0x381e8), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x309e8]
    =================================
    0xa1: va1(0xaa6ca808) = CONST 
    0xa6: va6 = EQ va1(0xaa6ca808), v1b
    0x2afe8: v2afe8(0x309e8) = CONST 
    0x2b008: JUMPI v2afe8(0x309e8), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x38be8]
    =================================
    0xac: vac(0xc108d542) = CONST 
    0xb1: vb1 = EQ vac(0xc108d542), v1b
    0x2b9e8: v2b9e8(0x38be8) = CONST 
    0x2ba08: JUMPI v2b9e8(0x38be8), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x395e8]
    =================================
    0xb7: vb7(0xc489744b) = CONST 
    0xbc: vbc = EQ vb7(0xc489744b), v1b
    0x2c3e8: v2c3e8(0x395e8) = CONST 
    0x2c408: JUMPI v2c3e8(0x395e8), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x39fe8]
    =================================
    0xc2: vc2(0xd8a54360) = CONST 
    0xc7: vc7 = EQ vc2(0xd8a54360), v1b
    0x2cde8: v2cde8(0x39fe8) = CONST 
    0x2ce08: JUMPI v2cde8(0x39fe8), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0xd7, 0x3a9e8]
    =================================
    0xcd: vcd(0xdd62ed3e) = CONST 
    0xd2: vd2 = EQ vcd(0xdd62ed3e), v1b
    0x2d7e8: v2d7e8(0x3a9e8) = CONST 
    0x2d808: JUMPI v2d7e8(0x3a9e8), vd2

    Begin block 0xd7
    prev=[0xcc], succ=[0xe2, 0x3b3e8]
    =================================
    0xd8: vd8(0xe58fc54c) = CONST 
    0xdd: vdd = EQ vd8(0xe58fc54c), v1b
    0x2e1e8: v2e1e8(0x3b3e8) = CONST 
    0x2e208: JUMPI v2e1e8(0x3b3e8), vdd

    Begin block 0xe2
    prev=[0xd7], succ=[0xed, 0x3bde8]
    =================================
    0xe3: ve3(0xefca2eed) = CONST 
    0xe8: ve8 = EQ ve3(0xefca2eed), v1b
    0x2ebe8: v2ebe8(0x3bde8) = CONST 
    0x2ec08: JUMPI v2ebe8(0x3bde8), ve8

    Begin block 0xed
    prev=[0xe2], succ=[0xf8, 0x3c7e8]
    =================================
    0xee: vee(0xf2fde38b) = CONST 
    0xf3: vf3 = EQ vee(0xf2fde38b), v1b
    0x2f5e8: v2f5e8(0x3c7e8) = CONST 
    0x2f608: JUMPI v2f5e8(0x3c7e8), vf3

    Begin block 0xf8
    prev=[0xed], succ=[0x309e8, 0x3d1e8]
    =================================
    0xf9: vf9(0xf9f92be4) = CONST 
    0xfe: vfe = EQ vf9(0xf9f92be4), v1b
    0x2ffe8: v2ffe8(0x3d1e8) = CONST 
    0x30008: JUMPI v2ffe8(0x3d1e8), vfe

    Begin block 0x309e8
    prev=[0x0, 0xa0, 0xf8], succ=[]
    =================================
    0x30a08: v30a08(0x103) = CONST 
    0x30a28: CALLPRIVATE v30a08(0x103)

    Begin block 0x3d1e8
    prev=[0xf8], succ=[]
    =================================
    0x3d208: v3d208(0x3b5) = CONST 
    0x3d228: CALLPRIVATE v3d208(0x3b5)

    Begin block 0x3c7e8
    prev=[0xed], succ=[]
    =================================
    0x3c808: v3c808(0x394) = CONST 
    0x3c828: CALLPRIVATE v3c808(0x394)

    Begin block 0x3bde8
    prev=[0xe2], succ=[]
    =================================
    0x3be08: v3be08(0x37f) = CONST 
    0x3be28: CALLPRIVATE v3be08(0x37f)

    Begin block 0x3b3e8
    prev=[0xd7], succ=[]
    =================================
    0x3b408: v3b408(0x35e) = CONST 
    0x3b428: CALLPRIVATE v3b408(0x35e)

    Begin block 0x3a9e8
    prev=[0xcc], succ=[]
    =================================
    0x3aa08: v3aa08(0x337) = CONST 
    0x3aa28: CALLPRIVATE v3aa08(0x337)

    Begin block 0x39fe8
    prev=[0xc1], succ=[]
    =================================
    0x3a008: v3a008(0x322) = CONST 
    0x3a028: CALLPRIVATE v3a008(0x322)

    Begin block 0x395e8
    prev=[0xb6], succ=[]
    =================================
    0x39608: v39608(0x2fb) = CONST 
    0x39628: CALLPRIVATE v39608(0x2fb)

    Begin block 0x38be8
    prev=[0xab], succ=[]
    =================================
    0x38c08: v38c08(0x2e6) = CONST 
    0x38c28: CALLPRIVATE v38c08(0x2e6)

    Begin block 0x381e8
    prev=[0x95], succ=[]
    =================================
    0x38208: v38208(0x2c2) = CONST 
    0x38228: CALLPRIVATE v38208(0x2c2)

    Begin block 0x377e8
    prev=[0x8a], succ=[]
    =================================
    0x37808: v37808(0x2ad) = CONST 
    0x37828: CALLPRIVATE v37808(0x2ad)

    Begin block 0x36de8
    prev=[0x7f], succ=[]
    =================================
    0x36e08: v36e08(0x298) = CONST 
    0x36e28: CALLPRIVATE v36e08(0x298)

    Begin block 0x363e8
    prev=[0x74], succ=[]
    =================================
    0x36408: v36408(0x277) = CONST 
    0x36428: CALLPRIVATE v36408(0x277)

    Begin block 0x359e8
    prev=[0x69], succ=[]
    =================================
    0x35a08: v35a08(0x25f) = CONST 
    0x35a28: CALLPRIVATE v35a08(0x25f)

    Begin block 0x34fe8
    prev=[0x5e], succ=[]
    =================================
    0x35008: v35008(0x24a) = CONST 
    0x35028: CALLPRIVATE v35008(0x24a)

    Begin block 0x345e8
    prev=[0x53], succ=[]
    =================================
    0x34608: v34608(0x235) = CONST 
    0x34628: CALLPRIVATE v34608(0x235)

    Begin block 0x33be8
    prev=[0x48], succ=[]
    =================================
    0x33c08: v33c08(0x220) = CONST 
    0x33c28: CALLPRIVATE v33c08(0x220)

    Begin block 0x331e8
    prev=[0x3d], succ=[]
    =================================
    0x33208: v33208(0x1f6) = CONST 
    0x33228: CALLPRIVATE v33208(0x1f6)

    Begin block 0x327e8
    prev=[0x32], succ=[]
    =================================
    0x32808: v32808(0x1cf) = CONST 
    0x32828: CALLPRIVATE v32808(0x1cf)

    Begin block 0x31de8
    prev=[0x27], succ=[]
    =================================
    0x31e08: v31e08(0x197) = CONST 
    0x31e28: CALLPRIVATE v31e08(0x197)

    Begin block 0x313e8
    prev=[0xd], succ=[]
    =================================
    0x31408: v31408(0x10d) = CONST 
    0x31428: CALLPRIVATE v31408(0x10d)

}

function getTokens()() public {
    Begin block 0x103
    prev=[], succ=[0x3d6]
    =================================
    0x104: v104(0xda5c) = CONST 
    0x107: v107(0x3d6) = CONST 
    0x10a: JUMP v107(0x3d6)

    Begin block 0x3d6
    prev=[0x103], succ=[0x3e7, 0x3eb]
    =================================
    0x3d7: v3d7(0x9) = CONST 
    0x3d9: v3d9 = SLOAD v3d7(0x9)
    0x3da: v3da(0x0) = CONST 
    0x3df: v3df(0xff) = CONST 
    0x3e1: v3e1 = AND v3df(0xff), v3d9
    0x3e2: v3e2 = ISZERO v3e1
    0x3e3: v3e3(0x3eb) = CONST 
    0x3e6: JUMPI v3e3(0x3eb), v3e2

    Begin block 0x3e7
    prev=[0x3d6], succ=[]
    =================================
    0x3e7: v3e7(0x0) = CONST 
    0x3ea: REVERT v3e7(0x0), v3e7(0x0)

    Begin block 0x3eb
    prev=[0x3d6], succ=[0x40d, 0x411]
    =================================
    0x3ec: v3ec(0x1) = CONST 
    0x3ee: v3ee(0xa0) = CONST 
    0x3f0: v3f0(0x2) = CONST 
    0x3f2: v3f2(0x10000000000000000000000000000000000000000) = EXP v3f0(0x2), v3ee(0xa0)
    0x3f3: v3f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3f2(0x10000000000000000000000000000000000000000), v3ec(0x1)
    0x3f4: v3f4 = CALLER 
    0x3f5: v3f5 = AND v3f4, v3f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f6: v3f6(0x0) = CONST 
    0x3fa: MSTORE v3f6(0x0), v3f5
    0x3fb: v3fb(0x4) = CONST 
    0x3fd: v3fd(0x20) = CONST 
    0x3ff: MSTORE v3fd(0x20), v3fb(0x4)
    0x400: v400(0x40) = CONST 
    0x403: v403 = SHA3 v3f6(0x0), v400(0x40)
    0x404: v404 = SLOAD v403
    0x405: v405(0xff) = CONST 
    0x407: v407 = AND v405(0xff), v404
    0x408: v408 = ISZERO v407
    0x409: v409(0x411) = CONST 
    0x40c: JUMPI v409(0x411), v408

    Begin block 0x40d
    prev=[0x3eb], succ=[]
    =================================
    0x40d: v40d(0x0) = CONST 
    0x410: REVERT v40d(0x0), v40d(0x0)

    Begin block 0x411
    prev=[0x3eb], succ=[0x41e, 0x424]
    =================================
    0x412: v412(0x7) = CONST 
    0x414: v414 = SLOAD v412(0x7)
    0x415: v415(0x8) = CONST 
    0x417: v417 = SLOAD v415(0x8)
    0x418: v418 = GT v417, v414
    0x419: v419 = ISZERO v418
    0x41a: v41a(0x424) = CONST 
    0x41d: JUMPI v41a(0x424), v419

    Begin block 0x41e
    prev=[0x411], succ=[0x424]
    =================================
    0x41e: v41e(0x7) = CONST 
    0x420: v420 = SLOAD v41e(0x7)
    0x421: v421(0x8) = CONST 
    0x423: SSTORE v421(0x8), v420
    0x30fe: v30fe(0x424) = CONST 
    0x311e: JUMP v30fe(0x424)

    Begin block 0x424
    prev=[0x411, 0x41e], succ=[0x431, 0x435]
    =================================
    0x425: v425(0x7) = CONST 
    0x427: v427 = SLOAD v425(0x7)
    0x428: v428(0x8) = CONST 
    0x42a: v42a = SLOAD v428(0x8)
    0x42b: v42b = GT v42a, v427
    0x42c: v42c = ISZERO v42b
    0x42d: v42d(0x435) = CONST 
    0x430: JUMPI v42d(0x435), v42c

    Begin block 0x431
    prev=[0x424], succ=[]
    =================================
    0x431: v431(0x0) = CONST 
    0x434: REVERT v431(0x0), v431(0x0)

    Begin block 0x435
    prev=[0x424], succ=[0x446]
    =================================
    0x438: v438(0x8) = CONST 
    0x43a: v43a = SLOAD v438(0x8)
    0x43b: v43b = CALLER 
    0x43d: v43d(0x446) = CONST 
    0x442: v442(0xcea) = CONST 
    0x445: v445_0 = CALLPRIVATE v442(0xcea), v43a, v43b, v43d(0x446)

    Begin block 0x446
    prev=[0x435], succ=[0x451, 0x474]
    =================================
    0x448: v448(0x0) = CONST 
    0x44b: v44b = GT v43a, v448(0x0)
    0x44c: v44c = ISZERO v44b
    0x44d: v44d(0x474) = CONST 
    0x450: JUMPI v44d(0x474), v44c

    Begin block 0x451
    prev=[0x446], succ=[0x474]
    =================================
    0x451: v451(0x1) = CONST 
    0x453: v453(0xa0) = CONST 
    0x455: v455(0x2) = CONST 
    0x457: v457(0x10000000000000000000000000000000000000000) = EXP v455(0x2), v453(0xa0)
    0x458: v458(0xffffffffffffffffffffffffffffffffffffffff) = SUB v457(0x10000000000000000000000000000000000000000), v451(0x1)
    0x45a: v45a = AND v43b, v458(0xffffffffffffffffffffffffffffffffffffffff)
    0x45b: v45b(0x0) = CONST 
    0x45f: MSTORE v45b(0x0), v45a
    0x460: v460(0x4) = CONST 
    0x462: v462(0x20) = CONST 
    0x464: MSTORE v462(0x20), v460(0x4)
    0x465: v465(0x40) = CONST 
    0x468: v468 = SHA3 v45b(0x0), v465(0x40)
    0x46a: v46a = SLOAD v468
    0x46b: v46b(0xff) = CONST 
    0x46d: v46d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v46b(0xff)
    0x46e: v46e = AND v46d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v46a
    0x46f: v46f(0x1) = CONST 
    0x471: v471 = OR v46f(0x1), v46e
    0x473: SSTORE v468, v471
    0x3afe: v3afe(0x474) = CONST 
    0x3b1e: JUMP v3afe(0x474)

    Begin block 0x474
    prev=[0x446, 0x451], succ=[0x480, 0x48d]
    =================================
    0x475: v475(0x5) = CONST 
    0x477: v477 = SLOAD v475(0x5)
    0x478: v478(0x6) = CONST 
    0x47a: v47a = SLOAD v478(0x6)
    0x47b: v47b = LT v47a, v477
    0x47c: v47c(0x48d) = CONST 
    0x47f: JUMPI v47c(0x48d), v47b

    Begin block 0x480
    prev=[0x474], succ=[0x48d]
    =================================
    0x480: v480(0x9) = CONST 
    0x483: v483 = SLOAD v480(0x9)
    0x484: v484(0xff) = CONST 
    0x486: v486(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v484(0xff)
    0x487: v487 = AND v486(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v483
    0x488: v488(0x1) = CONST 
    0x48a: v48a = OR v488(0x1), v487
    0x48c: SSTORE v480(0x9), v48a
    0x44fe: v44fe(0x48d) = CONST 
    0x451e: JUMP v44fe(0x48d)

    Begin block 0x48d
    prev=[0x474, 0x480], succ=[0xded]
    =================================
    0x48e: v48e(0x4b8) = CONST 
    0x491: v491(0x1869f) = CONST 
    0x495: v495(0x4ac) = CONST 
    0x498: v498(0x186a0) = CONST 
    0x49c: v49c(0x8) = CONST 
    0x49e: v49e = SLOAD v49c(0x8)
    0x49f: v49f(0xded) = CONST 
    0x4a5: v4a5(0xffffffff) = CONST 
    0x4aa: v4aa(0xded) = AND v4a5(0xffffffff), v49f(0xded)
    0x4ab: JUMP v4aa(0xded)

    Begin block 0xded
    prev=[0x48d], succ=[0xdfa, 0xdfb]
    =================================
    0xdee: vdee(0x0) = CONST 
    0xdf4: vdf4 = ISZERO v498(0x186a0)
    0xdf5: vdf5 = ISZERO vdf4
    0xdf6: vdf6(0xdfb) = CONST 
    0xdf9: JUMPI vdf6(0xdfb), vdf5

    Begin block 0xdfa
    prev=[0xded], succ=[]
    =================================
    0xdfa: THROW 

    Begin block 0xdfb
    prev=[0xded], succ=[0x4ac]
    =================================
    0xdfc: vdfc = DIV v49e, v498(0x186a0)
    0xe03: JUMP v495(0x4ac)

    Begin block 0x4ac
    prev=[0xdfb], succ=[0x4b8]
    =================================
    0x4ae: v4ae(0xffffffff) = CONST 
    0x4b3: v4b3(0xe04) = CONST 
    0x4b6: v4b6(0xe04) = AND v4b3(0xe04), v4ae(0xffffffff)
    0x4b7: v4b7_0 = CALLPRIVATE v4b6(0xe04), v491(0x1869f), vdfc, v48e(0x4b8)

    Begin block 0x4b8
    prev=[0x4ac], succ=[0xda5c]
    =================================
    0x4b9: v4b9(0x8) = CONST 
    0x4bb: SSTORE v4b9(0x8), v4b7_0
    0x4be: JUMP v104(0xda5c)

    Begin block 0xda5c
    prev=[0x4b8], succ=[]
    =================================
    0xda5d: STOP 

}

function name()() public {
    Begin block 0x10d
    prev=[], succ=[0x115, 0x119]
    =================================
    0x10e: v10e = CALLVALUE 
    0x110: v110 = ISZERO v10e
    0x111: v111(0x119) = CONST 
    0x114: JUMPI v111(0x119), v110

    Begin block 0x115
    prev=[0x10d], succ=[]
    =================================
    0x115: v115(0x0) = CONST 
    0x118: REVERT v115(0x0), v115(0x0)

    Begin block 0x119
    prev=[0x10d], succ=[0x4bf]
    =================================
    0x11b: v11b(0xda7d) = CONST 
    0x11e: v11e(0x4bf) = CONST 
    0x121: JUMP v11e(0x4bf)

    Begin block 0x4bf
    prev=[0x119], succ=[0xda7d]
    =================================
    0x4c0: v4c0(0x40) = CONST 
    0x4c3: v4c3 = MLOAD v4c0(0x40)
    0x4c6: v4c6 = ADD v4c0(0x40), v4c3
    0x4c9: MSTORE v4c0(0x40), v4c6
    0x4ca: v4ca(0x8) = CONST 
    0x4cd: MSTORE v4c3, v4ca(0x8)
    0x4ce: v4ce(0x484468756e64756e000000000000000000000000000000000000000000000000) = CONST 
    0x4ef: v4ef(0x20) = CONST 
    0x4f2: v4f2 = ADD v4c3, v4ef(0x20)
    0x4f3: MSTORE v4f2, v4ce(0x484468756e64756e000000000000000000000000000000000000000000000000)
    0x4f5: JUMP v11b(0xda7d)

    Begin block 0xda7d
    prev=[0x4bf], succ=[0x1440x10d]
    =================================
    0xda7e: vda7e(0x40) = CONST 
    0xda81: vda81 = MLOAD vda7e(0x40)
    0xda82: vda82(0x20) = CONST 
    0xda86: MSTORE vda81, vda82(0x20)
    0xda88: vda88 = MLOAD v4c3
    0xda8b: vda8b = ADD vda81, vda82(0x20)
    0xda8c: MSTORE vda8b, vda88
    0xda8e: vda8e = MLOAD v4c3
    0xda95: vda95 = ADD vda81, vda7e(0x40)
    0xda98: vda98 = ADD v4c3, vda82(0x20)
    0xda9d: vda9d(0x0) = CONST 
    0xf659: vf659(0x144) = CONST 
    0xf679: JUMP vf659(0x144)

    Begin block 0x1440x10d
    prev=[0xda7d, 0x14d0x10d], succ=[0x14d0x10d, 0x15c0x10d]
    =================================
    0x1440x10d_0x0: v14410d_0 = PHI vda9d(0x0), v10d157
    0x1470x10d: v10d147 = LT v14410d_0, vda8e
    0x1480x10d: v10d148 = ISZERO v10d147
    0x1490x10d: v10d149(0x15c) = CONST 
    0x14c0x10d: JUMPI v10d149(0x15c), v10d148

    Begin block 0x14d0x10d
    prev=[0x1440x10d], succ=[0x1440x10d]
    =================================
    0x14d0x10d_0x0: v14d10d_0 = PHI vda9d(0x0), v10d157
    0x14f0x10d: v10d14f = ADD v14d10d_0, vda98
    0x1500x10d: v10d150 = MLOAD v10d14f
    0x1530x10d: v10d153 = ADD v14d10d_0, vda95
    0x1540x10d: MSTORE v10d153, v10d150
    0x1550x10d: v10d155(0x20) = CONST 
    0x1570x10d: v10d157 = ADD v10d155(0x20), v14d10d_0
    0x1580x10d: v10d158(0x144) = CONST 
    0x15b0x10d: JUMP v10d158(0x144)

    Begin block 0x15c0x10d
    prev=[0x1440x10d], succ=[0x1700x10d, 0x1890x10d]
    =================================
    0x1650x10d: v10d165 = ADD vda8e, vda95
    0x1670x10d: v10d167(0x1f) = CONST 
    0x1690x10d: v10d169 = AND v10d167(0x1f), vda8e
    0x16b0x10d: v10d16b = ISZERO v10d169
    0x16c0x10d: v10d16c(0x189) = CONST 
    0x16f0x10d: JUMPI v10d16c(0x189), v10d16b

    Begin block 0x1700x10d
    prev=[0x15c0x10d], succ=[0x1890x10d]
    =================================
    0x1720x10d: v10d172 = SUB v10d165, v10d169
    0x1740x10d: v10d174 = MLOAD v10d172
    0x1750x10d: v10d175(0x1) = CONST 
    0x1780x10d: v10d178(0x20) = CONST 
    0x17a0x10d: v10d17a = SUB v10d178(0x20), v10d169
    0x17b0x10d: v10d17b(0x100) = CONST 
    0x17e0x10d: v10d17e = EXP v10d17b(0x100), v10d17a
    0x17f0x10d: v10d17f = SUB v10d17e, v10d175(0x1)
    0x1800x10d: v10d180 = NOT v10d17f
    0x1810x10d: v10d181 = AND v10d180, v10d174
    0x1830x10d: MSTORE v10d172, v10d181
    0x1840x10d: v10d184(0x20) = CONST 
    0x1860x10d: v10d186 = ADD v10d184(0x20), v10d172
    0x26fe0x10d: v10d26fe(0x189) = CONST 
    0x271e0x10d: JUMP v10d26fe(0x189)

    Begin block 0x1890x10d
    prev=[0x15c0x10d, 0x1700x10d], succ=[]
    =================================
    0x1890x10d_0x1: v18910d_1 = PHI v10d186, v10d165
    0x18f0x10d: v10d18f(0x40) = CONST 
    0x1910x10d: v10d191 = MLOAD v10d18f(0x40)
    0x1940x10d: v10d194 = SUB v18910d_1, v10d191
    0x1960x10d: RETURN v10d191, v10d194

}

function approve(address,uint256)() public {
    Begin block 0x197
    prev=[], succ=[0x19f, 0x1a3]
    =================================
    0x198: v198 = CALLVALUE 
    0x19a: v19a = ISZERO v198
    0x19b: v19b(0x1a3) = CONST 
    0x19e: JUMPI v19b(0x1a3), v19a

    Begin block 0x19f
    prev=[0x197], succ=[]
    =================================
    0x19f: v19f(0x0) = CONST 
    0x1a2: REVERT v19f(0x0), v19f(0x0)

    Begin block 0x1a3
    prev=[0x197], succ=[0xf699]
    =================================
    0x1a5: v1a5(0xf699) = CONST 
    0x1a8: v1a8(0x1) = CONST 
    0x1aa: v1aa(0xa0) = CONST 
    0x1ac: v1ac(0x2) = CONST 
    0x1ae: v1ae(0x10000000000000000000000000000000000000000) = EXP v1ac(0x2), v1aa(0xa0)
    0x1af: v1af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ae(0x10000000000000000000000000000000000000000), v1a8(0x1)
    0x1b0: v1b0(0x4) = CONST 
    0x1b2: v1b2 = CALLDATALOAD v1b0(0x4)
    0x1b3: v1b3 = AND v1b2, v1af(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b4: v1b4(0x24) = CONST 
    0x1b6: v1b6 = CALLDATALOAD v1b4(0x24)
    0x1b7: v1b7(0x4f6) = CONST 
    0x1ba: v1ba_0 = CALLPRIVATE v1b7(0x4f6), v1b6, v1b3, v1a5(0xf699)

    Begin block 0xf699
    prev=[0x1a3], succ=[]
    =================================
    0xf69a: vf69a(0x40) = CONST 
    0xf69d: vf69d = MLOAD vf69a(0x40)
    0xf69f: vf69f = ISZERO v1ba_0
    0xf6a0: vf6a0 = ISZERO vf69f
    0xf6a2: MSTORE vf69d, vf6a0
    0xf6a3: vf6a3 = MLOAD vf69a(0x40)
    0xf6a7: vf6a7 = SUB vf69d, vf6a3
    0xf6a8: vf6a8(0x20) = CONST 
    0xf6aa: vf6aa = ADD vf6a8(0x20), vf6a7
    0xf6ac: RETURN vf6a3, vf6aa

}

function totalSupply()() public {
    Begin block 0x1cf
    prev=[], succ=[0x1d7, 0x1db]
    =================================
    0x1d0: v1d0 = CALLVALUE 
    0x1d2: v1d2 = ISZERO v1d0
    0x1d3: v1d3(0x1db) = CONST 
    0x1d6: JUMPI v1d3(0x1db), v1d2

    Begin block 0x1d7
    prev=[0x1cf], succ=[]
    =================================
    0x1d7: v1d7(0x0) = CONST 
    0x1da: REVERT v1d7(0x0), v1d7(0x0)

    Begin block 0x1db
    prev=[0x1cf], succ=[0x59f]
    =================================
    0x1dd: v1dd(0xf6cc) = CONST 
    0x1e0: v1e0(0x59f) = CONST 
    0x1e3: JUMP v1e0(0x59f)

    Begin block 0x59f
    prev=[0x1db], succ=[0xf6cc]
    =================================
    0x5a0: v5a0(0x5) = CONST 
    0x5a2: v5a2 = SLOAD v5a0(0x5)
    0x5a4: JUMP v1dd(0xf6cc)

    Begin block 0xf6cc
    prev=[0x59f], succ=[]
    =================================
    0xf6cd: vf6cd(0x40) = CONST 
    0xf6d0: vf6d0 = MLOAD vf6cd(0x40)
    0xf6d3: MSTORE vf6d0, v5a2
    0xf6d4: vf6d4 = MLOAD vf6cd(0x40)
    0xf6d8: vf6d8 = SUB vf6d0, vf6d4
    0xf6d9: vf6d9(0x20) = CONST 
    0xf6db: vf6db = ADD vf6d9(0x20), vf6d8
    0xf6dd: RETURN vf6d4, vf6db

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1f6
    prev=[], succ=[0x1fe, 0x202]
    =================================
    0x1f7: v1f7 = CALLVALUE 
    0x1f9: v1f9 = ISZERO v1f7
    0x1fa: v1fa(0x202) = CONST 
    0x1fd: JUMPI v1fa(0x202), v1f9

    Begin block 0x1fe
    prev=[0x1f6], succ=[]
    =================================
    0x1fe: v1fe(0x0) = CONST 
    0x201: REVERT v1fe(0x0), v1fe(0x0)

    Begin block 0x202
    prev=[0x1f6], succ=[0x5a5]
    =================================
    0x204: v204(0xf6fd) = CONST 
    0x207: v207(0x1) = CONST 
    0x209: v209(0xa0) = CONST 
    0x20b: v20b(0x2) = CONST 
    0x20d: v20d(0x10000000000000000000000000000000000000000) = EXP v20b(0x2), v209(0xa0)
    0x20e: v20e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v20d(0x10000000000000000000000000000000000000000), v207(0x1)
    0x20f: v20f(0x4) = CONST 
    0x211: v211 = CALLDATALOAD v20f(0x4)
    0x213: v213 = AND v20e(0xffffffffffffffffffffffffffffffffffffffff), v211
    0x215: v215(0x24) = CONST 
    0x217: v217 = CALLDATALOAD v215(0x24)
    0x218: v218 = AND v217, v20e(0xffffffffffffffffffffffffffffffffffffffff)
    0x219: v219(0x44) = CONST 
    0x21b: v21b = CALLDATALOAD v219(0x44)
    0x21c: v21c(0x5a5) = CONST 
    0x21f: JUMP v21c(0x5a5)

    Begin block 0x5a5
    prev=[0x202], succ=[0x5b3, 0x5b4]
    =================================
    0x5a6: v5a6(0x0) = CONST 
    0x5a8: v5a8(0x60) = CONST 
    0x5aa: v5aa(0x64) = CONST 
    0x5ac: v5ac = CALLDATASIZE 
    0x5ad: v5ad = LT v5ac, v5aa(0x64)
    0x5ae: v5ae = ISZERO v5ad
    0x5af: v5af(0x5b4) = CONST 
    0x5b2: JUMPI v5af(0x5b4), v5ae

    Begin block 0x5b3
    prev=[0x5a5], succ=[]
    =================================
    0x5b3: THROW 

    Begin block 0x5b4
    prev=[0x5a5], succ=[0x5c5, 0x5c9]
    =================================
    0x5b5: v5b5(0x1) = CONST 
    0x5b7: v5b7(0xa0) = CONST 
    0x5b9: v5b9(0x2) = CONST 
    0x5bb: v5bb(0x10000000000000000000000000000000000000000) = EXP v5b9(0x2), v5b7(0xa0)
    0x5bc: v5bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5bb(0x10000000000000000000000000000000000000000), v5b5(0x1)
    0x5be: v5be = AND v218, v5bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x5bf: v5bf = ISZERO v5be
    0x5c0: v5c0 = ISZERO v5bf
    0x5c1: v5c1(0x5c9) = CONST 
    0x5c4: JUMPI v5c1(0x5c9), v5c0

    Begin block 0x5c5
    prev=[0x5b4], succ=[]
    =================================
    0x5c5: v5c5(0x0) = CONST 
    0x5c8: REVERT v5c5(0x0), v5c5(0x0)

    Begin block 0x5c9
    prev=[0x5b4], succ=[0x5ea, 0x5ee]
    =================================
    0x5ca: v5ca(0x1) = CONST 
    0x5cc: v5cc(0xa0) = CONST 
    0x5ce: v5ce(0x2) = CONST 
    0x5d0: v5d0(0x10000000000000000000000000000000000000000) = EXP v5ce(0x2), v5cc(0xa0)
    0x5d1: v5d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d0(0x10000000000000000000000000000000000000000), v5ca(0x1)
    0x5d3: v5d3 = AND v213, v5d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d4: v5d4(0x0) = CONST 
    0x5d8: MSTORE v5d4(0x0), v5d3
    0x5d9: v5d9(0x2) = CONST 
    0x5db: v5db(0x20) = CONST 
    0x5dd: MSTORE v5db(0x20), v5d9(0x2)
    0x5de: v5de(0x40) = CONST 
    0x5e1: v5e1 = SHA3 v5d4(0x0), v5de(0x40)
    0x5e2: v5e2 = SLOAD v5e1
    0x5e4: v5e4 = GT v21b, v5e2
    0x5e5: v5e5 = ISZERO v5e4
    0x5e6: v5e6(0x5ee) = CONST 
    0x5e9: JUMPI v5e6(0x5ee), v5e5

    Begin block 0x5ea
    prev=[0x5c9], succ=[]
    =================================
    0x5ea: v5ea(0x0) = CONST 
    0x5ed: REVERT v5ea(0x0), v5ea(0x0)

    Begin block 0x5ee
    prev=[0x5c9], succ=[0x61d, 0x621]
    =================================
    0x5ef: v5ef(0x1) = CONST 
    0x5f1: v5f1(0xa0) = CONST 
    0x5f3: v5f3(0x2) = CONST 
    0x5f5: v5f5(0x10000000000000000000000000000000000000000) = EXP v5f3(0x2), v5f1(0xa0)
    0x5f6: v5f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f5(0x10000000000000000000000000000000000000000), v5ef(0x1)
    0x5f9: v5f9 = AND v213, v5f6(0xffffffffffffffffffffffffffffffffffffffff)
    0x5fa: v5fa(0x0) = CONST 
    0x5fe: MSTORE v5fa(0x0), v5f9
    0x5ff: v5ff(0x3) = CONST 
    0x601: v601(0x20) = CONST 
    0x605: MSTORE v601(0x20), v5ff(0x3)
    0x606: v606(0x40) = CONST 
    0x60a: v60a = SHA3 v5fa(0x0), v606(0x40)
    0x60b: v60b = CALLER 
    0x60e: v60e = AND v5f6(0xffffffffffffffffffffffffffffffffffffffff), v60b
    0x610: MSTORE v5fa(0x0), v60e
    0x613: MSTORE v601(0x20), v60a
    0x614: v614 = SHA3 v5fa(0x0), v606(0x40)
    0x615: v615 = SLOAD v614
    0x617: v617 = GT v21b, v615
    0x618: v618 = ISZERO v617
    0x619: v619(0x621) = CONST 
    0x61c: JUMPI v619(0x621), v618

    Begin block 0x61d
    prev=[0x5ee], succ=[]
    =================================
    0x61d: v61d(0x0) = CONST 
    0x620: REVERT v61d(0x0), v61d(0x0)

    Begin block 0x621
    prev=[0x5ee], succ=[0x64a]
    =================================
    0x622: v622(0x1) = CONST 
    0x624: v624(0xa0) = CONST 
    0x626: v626(0x2) = CONST 
    0x628: v628(0x10000000000000000000000000000000000000000) = EXP v626(0x2), v624(0xa0)
    0x629: v629(0xffffffffffffffffffffffffffffffffffffffff) = SUB v628(0x10000000000000000000000000000000000000000), v622(0x1)
    0x62b: v62b = AND v213, v629(0xffffffffffffffffffffffffffffffffffffffff)
    0x62c: v62c(0x0) = CONST 
    0x630: MSTORE v62c(0x0), v62b
    0x631: v631(0x2) = CONST 
    0x633: v633(0x20) = CONST 
    0x635: MSTORE v633(0x20), v631(0x2)
    0x636: v636(0x40) = CONST 
    0x639: v639 = SHA3 v62c(0x0), v636(0x40)
    0x63a: v63a = SLOAD v639
    0x63b: v63b(0x64a) = CONST 
    0x640: v640(0xffffffff) = CONST 
    0x645: v645(0xe2f) = CONST 
    0x648: v648(0xe2f) = AND v645(0xe2f), v640(0xffffffff)
    0x649: v649_0 = CALLPRIVATE v648(0xe2f), v21b, v63a, v63b(0x64a)

    Begin block 0x64a
    prev=[0x621], succ=[0x68d]
    =================================
    0x64b: v64b(0x1) = CONST 
    0x64d: v64d(0xa0) = CONST 
    0x64f: v64f(0x2) = CONST 
    0x651: v651(0x10000000000000000000000000000000000000000) = EXP v64f(0x2), v64d(0xa0)
    0x652: v652(0xffffffffffffffffffffffffffffffffffffffff) = SUB v651(0x10000000000000000000000000000000000000000), v64b(0x1)
    0x655: v655 = AND v213, v652(0xffffffffffffffffffffffffffffffffffffffff)
    0x656: v656(0x0) = CONST 
    0x65a: MSTORE v656(0x0), v655
    0x65b: v65b(0x2) = CONST 
    0x65d: v65d(0x20) = CONST 
    0x661: MSTORE v65d(0x20), v65b(0x2)
    0x662: v662(0x40) = CONST 
    0x666: v666 = SHA3 v656(0x0), v662(0x40)
    0x66a: SSTORE v666, v649_0
    0x66b: v66b(0x3) = CONST 
    0x66e: MSTORE v65d(0x20), v66b(0x3)
    0x671: v671 = SHA3 v656(0x0), v662(0x40)
    0x672: v672 = CALLER 
    0x675: v675 = AND v652(0xffffffffffffffffffffffffffffffffffffffff), v672
    0x677: MSTORE v656(0x0), v675
    0x67b: MSTORE v65d(0x20), v671
    0x67c: v67c = SHA3 v656(0x0), v662(0x40)
    0x67d: v67d = SLOAD v67c
    0x67e: v67e(0x68d) = CONST 
    0x683: v683(0xffffffff) = CONST 
    0x688: v688(0xe2f) = CONST 
    0x68b: v68b(0xe2f) = AND v688(0xe2f), v683(0xffffffff)
    0x68c: v68c_0 = CALLPRIVATE v68b(0xe2f), v21b, v67d, v67e(0x68d)

    Begin block 0x68d
    prev=[0x64a], succ=[0x6d3]
    =================================
    0x68e: v68e(0x1) = CONST 
    0x690: v690(0xa0) = CONST 
    0x692: v692(0x2) = CONST 
    0x694: v694(0x10000000000000000000000000000000000000000) = EXP v692(0x2), v690(0xa0)
    0x695: v695(0xffffffffffffffffffffffffffffffffffffffff) = SUB v694(0x10000000000000000000000000000000000000000), v68e(0x1)
    0x698: v698 = AND v213, v695(0xffffffffffffffffffffffffffffffffffffffff)
    0x699: v699(0x0) = CONST 
    0x69d: MSTORE v699(0x0), v698
    0x69e: v69e(0x3) = CONST 
    0x6a0: v6a0(0x20) = CONST 
    0x6a4: MSTORE v6a0(0x20), v69e(0x3)
    0x6a5: v6a5(0x40) = CONST 
    0x6a9: v6a9 = SHA3 v699(0x0), v6a5(0x40)
    0x6aa: v6aa = CALLER 
    0x6ac: v6ac = AND v695(0xffffffffffffffffffffffffffffffffffffffff), v6aa
    0x6ae: MSTORE v699(0x0), v6ac
    0x6b0: MSTORE v6a0(0x20), v6a9
    0x6b3: v6b3 = SHA3 v699(0x0), v6a5(0x40)
    0x6b7: SSTORE v6b3, v68c_0
    0x6ba: v6ba = AND v218, v695(0xffffffffffffffffffffffffffffffffffffffff)
    0x6bc: MSTORE v699(0x0), v6ba
    0x6bd: v6bd(0x2) = CONST 
    0x6c1: MSTORE v6a0(0x20), v6bd(0x2)
    0x6c2: v6c2 = SHA3 v699(0x0), v6a5(0x40)
    0x6c3: v6c3 = SLOAD v6c2
    0x6c4: v6c4(0x6d3) = CONST 
    0x6c9: v6c9(0xffffffff) = CONST 
    0x6ce: v6ce(0xe41) = CONST 
    0x6d1: v6d1(0xe41) = AND v6ce(0xe41), v6c9(0xffffffff)
    0x6d2: v6d2_0 = CALLPRIVATE v6d1(0xe41), v21b, v6c3, v6c4(0x6d3)

    Begin block 0x6d3
    prev=[0x68d], succ=[0xf6fd]
    =================================
    0x6d4: v6d4(0x1) = CONST 
    0x6d6: v6d6(0xa0) = CONST 
    0x6d8: v6d8(0x2) = CONST 
    0x6da: v6da(0x10000000000000000000000000000000000000000) = EXP v6d8(0x2), v6d6(0xa0)
    0x6db: v6db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6da(0x10000000000000000000000000000000000000000), v6d4(0x1)
    0x6de: v6de = AND v218, v6db(0xffffffffffffffffffffffffffffffffffffffff)
    0x6df: v6df(0x0) = CONST 
    0x6e3: MSTORE v6df(0x0), v6de
    0x6e4: v6e4(0x2) = CONST 
    0x6e6: v6e6(0x20) = CONST 
    0x6ea: MSTORE v6e6(0x20), v6e4(0x2)
    0x6eb: v6eb(0x40) = CONST 
    0x6f0: v6f0 = SHA3 v6df(0x0), v6eb(0x40)
    0x6f4: SSTORE v6f0, v6d2_0
    0x6f6: v6f6 = MLOAD v6eb(0x40)
    0x6f9: MSTORE v6f6, v21b
    0x6fb: v6fb = MLOAD v6eb(0x40)
    0x700: v700 = AND v213, v6db(0xffffffffffffffffffffffffffffffffffffffff)
    0x702: v702(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x727: v727 = SUB v6f6, v6fb
    0x728: v728 = ADD v727, v6e6(0x20)
    0x72a: LOG3 v6fb, v728, v702(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v700, v6de
    0x72c: v72c(0x1) = CONST 
    0x734: JUMP v204(0xf6fd)

    Begin block 0xf6fd
    prev=[0x6d3], succ=[]
    =================================
    0xf6fe: vf6fe(0x40) = CONST 
    0xf701: vf701 = MLOAD vf6fe(0x40)
    0xf703: vf703 = ISZERO v72c(0x1)
    0xf704: vf704 = ISZERO vf703
    0xf706: MSTORE vf701, vf704
    0xf707: vf707 = MLOAD vf6fe(0x40)
    0xf70b: vf70b = SUB vf701, vf707
    0xf70c: vf70c(0x20) = CONST 
    0xf70e: vf70e = ADD vf70c(0x20), vf70b
    0xf710: RETURN vf707, vf70e

}

function decimals()() public {
    Begin block 0x220
    prev=[], succ=[0x228, 0x22c]
    =================================
    0x221: v221 = CALLVALUE 
    0x223: v223 = ISZERO v221
    0x224: v224(0x22c) = CONST 
    0x227: JUMPI v224(0x22c), v223

    Begin block 0x228
    prev=[0x220], succ=[]
    =================================
    0x228: v228(0x0) = CONST 
    0x22b: REVERT v228(0x0), v228(0x0)

    Begin block 0x22c
    prev=[0x220], succ=[0x735]
    =================================
    0x22e: v22e(0xf730) = CONST 
    0x231: v231(0x735) = CONST 
    0x234: JUMP v231(0x735)

    Begin block 0x735
    prev=[0x22c], succ=[0xf730]
    =================================
    0x736: v736(0x12) = CONST 
    0x739: JUMP v22e(0xf730)

    Begin block 0xf730
    prev=[0x735], succ=[]
    =================================
    0xf731: vf731(0x40) = CONST 
    0xf734: vf734 = MLOAD vf731(0x40)
    0xf737: MSTORE vf734, v736(0x12)
    0xf738: vf738 = MLOAD vf731(0x40)
    0xf73c: vf73c = SUB vf734, vf738
    0xf73d: vf73d(0x20) = CONST 
    0xf73f: vf73f = ADD vf73d(0x20), vf73c
    0xf741: RETURN vf738, vf73f

}

function withdraw()() public {
    Begin block 0x235
    prev=[], succ=[0x23d, 0x241]
    =================================
    0x236: v236 = CALLVALUE 
    0x238: v238 = ISZERO v236
    0x239: v239(0x241) = CONST 
    0x23c: JUMPI v239(0x241), v238

    Begin block 0x23d
    prev=[0x235], succ=[]
    =================================
    0x23d: v23d(0x0) = CONST 
    0x240: REVERT v23d(0x0), v23d(0x0)

    Begin block 0x241
    prev=[0x235], succ=[0xf761]
    =================================
    0x243: v243(0xf761) = CONST 
    0x246: v246(0x73a) = CONST 
    0x249: CALLPRIVATE v246(0x73a), v243(0xf761)

    Begin block 0xf761
    prev=[0x241], succ=[]
    =================================
    0xf762: STOP 

}

function value()() public {
    Begin block 0x24a
    prev=[], succ=[0x252, 0x256]
    =================================
    0x24b: v24b = CALLVALUE 
    0x24d: v24d = ISZERO v24b
    0x24e: v24e(0x256) = CONST 
    0x251: JUMPI v24e(0x256), v24d

    Begin block 0x252
    prev=[0x24a], succ=[]
    =================================
    0x252: v252(0x0) = CONST 
    0x255: REVERT v252(0x0), v252(0x0)

    Begin block 0x256
    prev=[0x24a], succ=[0x79a]
    =================================
    0x258: v258(0xf782) = CONST 
    0x25b: v25b(0x79a) = CONST 
    0x25e: JUMP v25b(0x79a)

    Begin block 0x79a
    prev=[0x256], succ=[0xf782]
    =================================
    0x79b: v79b(0x8) = CONST 
    0x79d: v79d = SLOAD v79b(0x8)
    0x79f: JUMP v258(0xf782)

    Begin block 0xf782
    prev=[0x79a], succ=[]
    =================================
    0xf783: vf783(0x40) = CONST 
    0xf786: vf786 = MLOAD vf783(0x40)
    0xf789: MSTORE vf786, v79d
    0xf78a: vf78a = MLOAD vf783(0x40)
    0xf78e: vf78e = SUB vf786, vf78a
    0xf78f: vf78f(0x20) = CONST 
    0xf791: vf791 = ADD vf78f(0x20), vf78e
    0xf793: RETURN vf78a, vf791

}

function burn(uint256)() public {
    Begin block 0x25f
    prev=[], succ=[0x267, 0x26b]
    =================================
    0x260: v260 = CALLVALUE 
    0x262: v262 = ISZERO v260
    0x263: v263(0x26b) = CONST 
    0x266: JUMPI v263(0x26b), v262

    Begin block 0x267
    prev=[0x25f], succ=[]
    =================================
    0x267: v267(0x0) = CONST 
    0x26a: REVERT v267(0x0), v267(0x0)

    Begin block 0x26b
    prev=[0x25f], succ=[0x7a0]
    =================================
    0x26d: v26d(0xf7b3) = CONST 
    0x270: v270(0x4) = CONST 
    0x272: v272 = CALLDATALOAD v270(0x4)
    0x273: v273(0x7a0) = CONST 
    0x276: JUMP v273(0x7a0)

    Begin block 0x7a0
    prev=[0x26b], succ=[0x7ba, 0x7be]
    =================================
    0x7a1: v7a1(0x1) = CONST 
    0x7a3: v7a3 = SLOAD v7a1(0x1)
    0x7a4: v7a4(0x0) = CONST 
    0x7a7: v7a7 = CALLER 
    0x7a8: v7a8(0x1) = CONST 
    0x7aa: v7aa(0xa0) = CONST 
    0x7ac: v7ac(0x2) = CONST 
    0x7ae: v7ae(0x10000000000000000000000000000000000000000) = EXP v7ac(0x2), v7aa(0xa0)
    0x7af: v7af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ae(0x10000000000000000000000000000000000000000), v7a8(0x1)
    0x7b2: v7b2 = AND v7af(0xffffffffffffffffffffffffffffffffffffffff), v7a7
    0x7b4: v7b4 = AND v7a3, v7af(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b5: v7b5 = EQ v7b4, v7b2
    0x7b6: v7b6(0x7be) = CONST 
    0x7b9: JUMPI v7b6(0x7be), v7b5

    Begin block 0x7ba
    prev=[0x7a0], succ=[]
    =================================
    0x7ba: v7ba(0x0) = CONST 
    0x7bd: REVERT v7ba(0x0), v7ba(0x0)

    Begin block 0x7be
    prev=[0x7a0], succ=[0x7df, 0x7e3]
    =================================
    0x7bf: v7bf(0x1) = CONST 
    0x7c1: v7c1(0xa0) = CONST 
    0x7c3: v7c3(0x2) = CONST 
    0x7c5: v7c5(0x10000000000000000000000000000000000000000) = EXP v7c3(0x2), v7c1(0xa0)
    0x7c6: v7c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7c5(0x10000000000000000000000000000000000000000), v7bf(0x1)
    0x7c7: v7c7 = CALLER 
    0x7c8: v7c8 = AND v7c7, v7c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x7c9: v7c9(0x0) = CONST 
    0x7cd: MSTORE v7c9(0x0), v7c8
    0x7ce: v7ce(0x2) = CONST 
    0x7d0: v7d0(0x20) = CONST 
    0x7d2: MSTORE v7d0(0x20), v7ce(0x2)
    0x7d3: v7d3(0x40) = CONST 
    0x7d6: v7d6 = SHA3 v7c9(0x0), v7d3(0x40)
    0x7d7: v7d7 = SLOAD v7d6
    0x7d9: v7d9 = GT v272, v7d7
    0x7da: v7da = ISZERO v7d9
    0x7db: v7db(0x7e3) = CONST 
    0x7de: JUMPI v7db(0x7e3), v7da

    Begin block 0x7df
    prev=[0x7be], succ=[]
    =================================
    0x7df: v7df(0x0) = CONST 
    0x7e2: REVERT v7df(0x0), v7df(0x0)

    Begin block 0x7e3
    prev=[0x7be], succ=[0x808]
    =================================
    0x7e5: v7e5 = CALLER 
    0x7e6: v7e6(0x1) = CONST 
    0x7e8: v7e8(0xa0) = CONST 
    0x7ea: v7ea(0x2) = CONST 
    0x7ec: v7ec(0x10000000000000000000000000000000000000000) = EXP v7ea(0x2), v7e8(0xa0)
    0x7ed: v7ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ec(0x10000000000000000000000000000000000000000), v7e6(0x1)
    0x7ef: v7ef = AND v7e5, v7ed(0xffffffffffffffffffffffffffffffffffffffff)
    0x7f0: v7f0(0x0) = CONST 
    0x7f4: MSTORE v7f0(0x0), v7ef
    0x7f5: v7f5(0x2) = CONST 
    0x7f7: v7f7(0x20) = CONST 
    0x7f9: MSTORE v7f7(0x20), v7f5(0x2)
    0x7fa: v7fa(0x40) = CONST 
    0x7fd: v7fd = SHA3 v7f0(0x0), v7fa(0x40)
    0x7fe: v7fe = SLOAD v7fd
    0x7ff: v7ff(0x808) = CONST 
    0x804: v804(0xe2f) = CONST 
    0x807: v807_0 = CALLPRIVATE v804(0xe2f), v272, v7fe, v7ff(0x808)

    Begin block 0x808
    prev=[0x7e3], succ=[0x834]
    =================================
    0x809: v809(0x1) = CONST 
    0x80b: v80b(0xa0) = CONST 
    0x80d: v80d(0x2) = CONST 
    0x80f: v80f(0x10000000000000000000000000000000000000000) = EXP v80d(0x2), v80b(0xa0)
    0x810: v810(0xffffffffffffffffffffffffffffffffffffffff) = SUB v80f(0x10000000000000000000000000000000000000000), v809(0x1)
    0x812: v812 = AND v7e5, v810(0xffffffffffffffffffffffffffffffffffffffff)
    0x813: v813(0x0) = CONST 
    0x817: MSTORE v813(0x0), v812
    0x818: v818(0x2) = CONST 
    0x81a: v81a(0x20) = CONST 
    0x81c: MSTORE v81a(0x20), v818(0x2)
    0x81d: v81d(0x40) = CONST 
    0x820: v820 = SHA3 v813(0x0), v81d(0x40)
    0x821: SSTORE v820, v807_0
    0x822: v822(0x5) = CONST 
    0x824: v824 = SLOAD v822(0x5)
    0x825: v825(0x834) = CONST 
    0x82a: v82a(0xffffffff) = CONST 
    0x82f: v82f(0xe2f) = CONST 
    0x832: v832(0xe2f) = AND v82f(0xe2f), v82a(0xffffffff)
    0x833: v833_0 = CALLPRIVATE v832(0xe2f), v272, v824, v825(0x834)

    Begin block 0x834
    prev=[0x808], succ=[0x84a]
    =================================
    0x835: v835(0x5) = CONST 
    0x837: SSTORE v835(0x5), v833_0
    0x838: v838(0x6) = CONST 
    0x83a: v83a = SLOAD v838(0x6)
    0x83b: v83b(0x84a) = CONST 
    0x840: v840(0xffffffff) = CONST 
    0x845: v845(0xe2f) = CONST 
    0x848: v848(0xe2f) = AND v845(0xe2f), v840(0xffffffff)
    0x849: v849_0 = CALLPRIVATE v848(0xe2f), v272, v83a, v83b(0x84a)

    Begin block 0x84a
    prev=[0x834], succ=[0xf7b3]
    =================================
    0x84b: v84b(0x6) = CONST 
    0x84d: SSTORE v84b(0x6), v849_0
    0x84e: v84e(0x40) = CONST 
    0x851: v851 = MLOAD v84e(0x40)
    0x854: MSTORE v851, v272
    0x856: v856 = MLOAD v84e(0x40)
    0x857: v857(0x1) = CONST 
    0x859: v859(0xa0) = CONST 
    0x85b: v85b(0x2) = CONST 
    0x85d: v85d(0x10000000000000000000000000000000000000000) = EXP v85b(0x2), v859(0xa0)
    0x85e: v85e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v85d(0x10000000000000000000000000000000000000000), v857(0x1)
    0x860: v860 = AND v7e5, v85e(0xffffffffffffffffffffffffffffffffffffffff)
    0x862: v862(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x887: v887 = SUB v851, v856
    0x888: v888(0x20) = CONST 
    0x88a: v88a = ADD v888(0x20), v887
    0x88c: LOG2 v856, v88a, v862(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v860
    0x88f: JUMP v26d(0xf7b3)

    Begin block 0xf7b3
    prev=[0x84a], succ=[]
    =================================
    0xf7b4: STOP 

}

function balanceOf(address)() public {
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
    prev=[0x277], succ=[0x890]
    =================================
    0x285: v285(0xf7d4) = CONST 
    0x288: v288(0x1) = CONST 
    0x28a: v28a(0xa0) = CONST 
    0x28c: v28c(0x2) = CONST 
    0x28e: v28e(0x10000000000000000000000000000000000000000) = EXP v28c(0x2), v28a(0xa0)
    0x28f: v28f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v28e(0x10000000000000000000000000000000000000000), v288(0x1)
    0x290: v290(0x4) = CONST 
    0x292: v292 = CALLDATALOAD v290(0x4)
    0x293: v293 = AND v292, v28f(0xffffffffffffffffffffffffffffffffffffffff)
    0x294: v294(0x890) = CONST 
    0x297: JUMP v294(0x890)

    Begin block 0x890
    prev=[0x283], succ=[0xf7d4]
    =================================
    0x891: v891(0x1) = CONST 
    0x893: v893(0xa0) = CONST 
    0x895: v895(0x2) = CONST 
    0x897: v897(0x10000000000000000000000000000000000000000) = EXP v895(0x2), v893(0xa0)
    0x898: v898(0xffffffffffffffffffffffffffffffffffffffff) = SUB v897(0x10000000000000000000000000000000000000000), v891(0x1)
    0x899: v899 = AND v898(0xffffffffffffffffffffffffffffffffffffffff), v293
    0x89a: v89a(0x0) = CONST 
    0x89e: MSTORE v89a(0x0), v899
    0x89f: v89f(0x2) = CONST 
    0x8a1: v8a1(0x20) = CONST 
    0x8a3: MSTORE v8a1(0x20), v89f(0x2)
    0x8a4: v8a4(0x40) = CONST 
    0x8a7: v8a7 = SHA3 v89a(0x0), v8a4(0x40)
    0x8a8: v8a8 = SLOAD v8a7
    0x8aa: JUMP v285(0xf7d4)

    Begin block 0xf7d4
    prev=[0x890], succ=[]
    =================================
    0xf7d5: vf7d5(0x40) = CONST 
    0xf7d8: vf7d8 = MLOAD vf7d5(0x40)
    0xf7db: MSTORE vf7d8, v8a8
    0xf7dc: vf7dc = MLOAD vf7d5(0x40)
    0xf7e0: vf7e0 = SUB vf7d8, vf7dc
    0xf7e1: vf7e1(0x20) = CONST 
    0xf7e3: vf7e3 = ADD vf7e1(0x20), vf7e0
    0xf7e5: RETURN vf7dc, vf7e3

}

function symbol()() public {
    Begin block 0x298
    prev=[], succ=[0x2a0, 0x2a4]
    =================================
    0x299: v299 = CALLVALUE 
    0x29b: v29b = ISZERO v299
    0x29c: v29c(0x2a4) = CONST 
    0x29f: JUMPI v29c(0x2a4), v29b

    Begin block 0x2a0
    prev=[0x298], succ=[]
    =================================
    0x2a0: v2a0(0x0) = CONST 
    0x2a3: REVERT v2a0(0x0), v2a0(0x0)

    Begin block 0x2a4
    prev=[0x298], succ=[0x8ab]
    =================================
    0x2a6: v2a6(0xf805) = CONST 
    0x2a9: v2a9(0x8ab) = CONST 
    0x2ac: JUMP v2a9(0x8ab)

    Begin block 0x8ab
    prev=[0x2a4], succ=[0xf805]
    =================================
    0x8ac: v8ac(0x40) = CONST 
    0x8af: v8af = MLOAD v8ac(0x40)
    0x8b2: v8b2 = ADD v8ac(0x40), v8af
    0x8b5: MSTORE v8ac(0x40), v8b2
    0x8b6: v8b6(0x2) = CONST 
    0x8b9: MSTORE v8af, v8b6(0x2)
    0x8ba: v8ba(0x4844000000000000000000000000000000000000000000000000000000000000) = CONST 
    0x8db: v8db(0x20) = CONST 
    0x8de: v8de = ADD v8af, v8db(0x20)
    0x8df: MSTORE v8de, v8ba(0x4844000000000000000000000000000000000000000000000000000000000000)
    0x8e1: JUMP v2a6(0xf805)

    Begin block 0xf805
    prev=[0x8ab], succ=[0x1440x298]
    =================================
    0xf806: vf806(0x40) = CONST 
    0xf809: vf809 = MLOAD vf806(0x40)
    0xf80a: vf80a(0x20) = CONST 
    0xf80e: MSTORE vf809, vf80a(0x20)
    0xf810: vf810 = MLOAD v8af
    0xf813: vf813 = ADD vf809, vf80a(0x20)
    0xf814: MSTORE vf813, vf810
    0xf816: vf816 = MLOAD v8af
    0xf81d: vf81d = ADD vf809, vf806(0x40)
    0xf820: vf820 = ADD v8af, vf80a(0x20)
    0xf825: vf825(0x0) = CONST 
    0x113e1: v113e1(0x144) = CONST 
    0x11401: JUMP v113e1(0x144)

    Begin block 0x1440x298
    prev=[0xf805, 0x14d0x298], succ=[0x15c0x298, 0x14d0x298]
    =================================
    0x1440x298_0x0: v144298_0 = PHI vf825(0x0), v298157
    0x1470x298: v298147 = LT v144298_0, vf816
    0x1480x298: v298148 = ISZERO v298147
    0x1490x298: v298149(0x15c) = CONST 
    0x14c0x298: JUMPI v298149(0x15c), v298148

    Begin block 0x15c0x298
    prev=[0x1440x298], succ=[0x1890x298, 0x1700x298]
    =================================
    0x1650x298: v298165 = ADD vf816, vf81d
    0x1670x298: v298167(0x1f) = CONST 
    0x1690x298: v298169 = AND v298167(0x1f), vf816
    0x16b0x298: v29816b = ISZERO v298169
    0x16c0x298: v29816c(0x189) = CONST 
    0x16f0x298: JUMPI v29816c(0x189), v29816b

    Begin block 0x1890x298
    prev=[0x15c0x298, 0x1700x298], succ=[]
    =================================
    0x1890x298_0x1: v189298_1 = PHI v298186, v298165
    0x18f0x298: v29818f(0x40) = CONST 
    0x1910x298: v298191 = MLOAD v29818f(0x40)
    0x1940x298: v298194 = SUB v189298_1, v298191
    0x1960x298: RETURN v298191, v298194

    Begin block 0x1700x298
    prev=[0x15c0x298], succ=[0x1890x298]
    =================================
    0x1720x298: v298172 = SUB v298165, v298169
    0x1740x298: v298174 = MLOAD v298172
    0x1750x298: v298175(0x1) = CONST 
    0x1780x298: v298178(0x20) = CONST 
    0x17a0x298: v29817a = SUB v298178(0x20), v298169
    0x17b0x298: v29817b(0x100) = CONST 
    0x17e0x298: v29817e = EXP v29817b(0x100), v29817a
    0x17f0x298: v29817f = SUB v29817e, v298175(0x1)
    0x1800x298: v298180 = NOT v29817f
    0x1810x298: v298181 = AND v298180, v298174
    0x1830x298: MSTORE v298172, v298181
    0x1840x298: v298184(0x20) = CONST 
    0x1860x298: v298186 = ADD v298184(0x20), v298172
    0x26fe0x298: v29826fe(0x189) = CONST 
    0x271e0x298: JUMP v29826fe(0x189)

    Begin block 0x14d0x298
    prev=[0x1440x298], succ=[0x1440x298]
    =================================
    0x14d0x298_0x0: v14d298_0 = PHI vf825(0x0), v298157
    0x14f0x298: v29814f = ADD v14d298_0, vf820
    0x1500x298: v298150 = MLOAD v29814f
    0x1530x298: v298153 = ADD v14d298_0, vf81d
    0x1540x298: MSTORE v298153, v298150
    0x1550x298: v298155(0x20) = CONST 
    0x1570x298: v298157 = ADD v298155(0x20), v14d298_0
    0x1580x298: v298158(0x144) = CONST 
    0x15b0x298: JUMP v298158(0x144)

}

function finishDistribution()() public {
    Begin block 0x2ad
    prev=[], succ=[0x2b5, 0x2b9]
    =================================
    0x2ae: v2ae = CALLVALUE 
    0x2b0: v2b0 = ISZERO v2ae
    0x2b1: v2b1(0x2b9) = CONST 
    0x2b4: JUMPI v2b1(0x2b9), v2b0

    Begin block 0x2b5
    prev=[0x2ad], succ=[]
    =================================
    0x2b5: v2b5(0x0) = CONST 
    0x2b8: REVERT v2b5(0x0), v2b5(0x0)

    Begin block 0x2b9
    prev=[0x2ad], succ=[0x8e2]
    =================================
    0x2bb: v2bb(0x11421) = CONST 
    0x2be: v2be(0x8e2) = CONST 
    0x2c1: JUMP v2be(0x8e2)

    Begin block 0x8e2
    prev=[0x2b9], succ=[0x8fc, 0x900]
    =================================
    0x8e3: v8e3(0x1) = CONST 
    0x8e5: v8e5 = SLOAD v8e3(0x1)
    0x8e6: v8e6(0x0) = CONST 
    0x8e9: v8e9 = CALLER 
    0x8ea: v8ea(0x1) = CONST 
    0x8ec: v8ec(0xa0) = CONST 
    0x8ee: v8ee(0x2) = CONST 
    0x8f0: v8f0(0x10000000000000000000000000000000000000000) = EXP v8ee(0x2), v8ec(0xa0)
    0x8f1: v8f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8f0(0x10000000000000000000000000000000000000000), v8ea(0x1)
    0x8f4: v8f4 = AND v8f1(0xffffffffffffffffffffffffffffffffffffffff), v8e9
    0x8f6: v8f6 = AND v8e5, v8f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x8f7: v8f7 = EQ v8f6, v8f4
    0x8f8: v8f8(0x900) = CONST 
    0x8fb: JUMPI v8f8(0x900), v8f7

    Begin block 0x8fc
    prev=[0x8e2], succ=[]
    =================================
    0x8fc: v8fc(0x0) = CONST 
    0x8ff: REVERT v8fc(0x0), v8fc(0x0)

    Begin block 0x900
    prev=[0x8e2], succ=[0x90c, 0x910]
    =================================
    0x901: v901(0x9) = CONST 
    0x903: v903 = SLOAD v901(0x9)
    0x904: v904(0xff) = CONST 
    0x906: v906 = AND v904(0xff), v903
    0x907: v907 = ISZERO v906
    0x908: v908(0x910) = CONST 
    0x90b: JUMPI v908(0x910), v907

    Begin block 0x90c
    prev=[0x900], succ=[]
    =================================
    0x90c: v90c(0x0) = CONST 
    0x90f: REVERT v90c(0x0), v90c(0x0)

    Begin block 0x910
    prev=[0x900], succ=[0x11421]
    =================================
    0x911: v911(0x9) = CONST 
    0x914: v914 = SLOAD v911(0x9)
    0x915: v915(0xff) = CONST 
    0x917: v917(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v915(0xff)
    0x918: v918 = AND v917(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v914
    0x919: v919(0x1) = CONST 
    0x91b: v91b = OR v919(0x1), v918
    0x91d: SSTORE v911(0x9), v91b
    0x91e: v91e(0x40) = CONST 
    0x920: v920 = MLOAD v91e(0x40)
    0x921: v921(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc) = CONST 
    0x943: v943(0x0) = CONST 
    0x946: LOG1 v920, v943(0x0), v921(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc)
    0x948: v948(0x1) = CONST 
    0x94b: JUMP v2bb(0x11421)

    Begin block 0x11421
    prev=[0x910], succ=[]
    =================================
    0x11422: v11422(0x40) = CONST 
    0x11425: v11425 = MLOAD v11422(0x40)
    0x11427: v11427 = ISZERO v948(0x1)
    0x11428: v11428 = ISZERO v11427
    0x1142a: MSTORE v11425, v11428
    0x1142b: v1142b = MLOAD v11422(0x40)
    0x1142f: v1142f = SUB v11425, v1142b
    0x11430: v11430(0x20) = CONST 
    0x11432: v11432 = ADD v11430(0x20), v1142f
    0x11434: RETURN v1142b, v11432

}

function transfer(address,uint256)() public {
    Begin block 0x2c2
    prev=[], succ=[0x2ca, 0x2ce]
    =================================
    0x2c3: v2c3 = CALLVALUE 
    0x2c5: v2c5 = ISZERO v2c3
    0x2c6: v2c6(0x2ce) = CONST 
    0x2c9: JUMPI v2c6(0x2ce), v2c5

    Begin block 0x2ca
    prev=[0x2c2], succ=[]
    =================================
    0x2ca: v2ca(0x0) = CONST 
    0x2cd: REVERT v2ca(0x0), v2ca(0x0)

    Begin block 0x2ce
    prev=[0x2c2], succ=[0x94c]
    =================================
    0x2d0: v2d0(0x11454) = CONST 
    0x2d3: v2d3(0x1) = CONST 
    0x2d5: v2d5(0xa0) = CONST 
    0x2d7: v2d7(0x2) = CONST 
    0x2d9: v2d9(0x10000000000000000000000000000000000000000) = EXP v2d7(0x2), v2d5(0xa0)
    0x2da: v2da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d9(0x10000000000000000000000000000000000000000), v2d3(0x1)
    0x2db: v2db(0x4) = CONST 
    0x2dd: v2dd = CALLDATALOAD v2db(0x4)
    0x2de: v2de = AND v2dd, v2da(0xffffffffffffffffffffffffffffffffffffffff)
    0x2df: v2df(0x24) = CONST 
    0x2e1: v2e1 = CALLDATALOAD v2df(0x24)
    0x2e2: v2e2(0x94c) = CONST 
    0x2e5: JUMP v2e2(0x94c)

    Begin block 0x94c
    prev=[0x2ce], succ=[0x95a, 0x95b]
    =================================
    0x94d: v94d(0x0) = CONST 
    0x94f: v94f(0x40) = CONST 
    0x951: v951(0x44) = CONST 
    0x953: v953 = CALLDATASIZE 
    0x954: v954 = LT v953, v951(0x44)
    0x955: v955 = ISZERO v954
    0x956: v956(0x95b) = CONST 
    0x959: JUMPI v956(0x95b), v955

    Begin block 0x95a
    prev=[0x94c], succ=[]
    =================================
    0x95a: THROW 

    Begin block 0x95b
    prev=[0x94c], succ=[0x96c, 0x970]
    =================================
    0x95c: v95c(0x1) = CONST 
    0x95e: v95e(0xa0) = CONST 
    0x960: v960(0x2) = CONST 
    0x962: v962(0x10000000000000000000000000000000000000000) = EXP v960(0x2), v95e(0xa0)
    0x963: v963(0xffffffffffffffffffffffffffffffffffffffff) = SUB v962(0x10000000000000000000000000000000000000000), v95c(0x1)
    0x965: v965 = AND v2de, v963(0xffffffffffffffffffffffffffffffffffffffff)
    0x966: v966 = ISZERO v965
    0x967: v967 = ISZERO v966
    0x968: v968(0x970) = CONST 
    0x96b: JUMPI v968(0x970), v967

    Begin block 0x96c
    prev=[0x95b], succ=[]
    =================================
    0x96c: v96c(0x0) = CONST 
    0x96f: REVERT v96c(0x0), v96c(0x0)

    Begin block 0x970
    prev=[0x95b], succ=[0x991, 0x995]
    =================================
    0x971: v971(0x1) = CONST 
    0x973: v973(0xa0) = CONST 
    0x975: v975(0x2) = CONST 
    0x977: v977(0x10000000000000000000000000000000000000000) = EXP v975(0x2), v973(0xa0)
    0x978: v978(0xffffffffffffffffffffffffffffffffffffffff) = SUB v977(0x10000000000000000000000000000000000000000), v971(0x1)
    0x979: v979 = CALLER 
    0x97a: v97a = AND v979, v978(0xffffffffffffffffffffffffffffffffffffffff)
    0x97b: v97b(0x0) = CONST 
    0x97f: MSTORE v97b(0x0), v97a
    0x980: v980(0x2) = CONST 
    0x982: v982(0x20) = CONST 
    0x984: MSTORE v982(0x20), v980(0x2)
    0x985: v985(0x40) = CONST 
    0x988: v988 = SHA3 v97b(0x0), v985(0x40)
    0x989: v989 = SLOAD v988
    0x98b: v98b = GT v2e1, v989
    0x98c: v98c = ISZERO v98b
    0x98d: v98d(0x995) = CONST 
    0x990: JUMPI v98d(0x995), v98c

    Begin block 0x991
    prev=[0x970], succ=[]
    =================================
    0x991: v991(0x0) = CONST 
    0x994: REVERT v991(0x0), v991(0x0)

    Begin block 0x995
    prev=[0x970], succ=[0x9be]
    =================================
    0x996: v996(0x1) = CONST 
    0x998: v998(0xa0) = CONST 
    0x99a: v99a(0x2) = CONST 
    0x99c: v99c(0x10000000000000000000000000000000000000000) = EXP v99a(0x2), v998(0xa0)
    0x99d: v99d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v99c(0x10000000000000000000000000000000000000000), v996(0x1)
    0x99e: v99e = CALLER 
    0x99f: v99f = AND v99e, v99d(0xffffffffffffffffffffffffffffffffffffffff)
    0x9a0: v9a0(0x0) = CONST 
    0x9a4: MSTORE v9a0(0x0), v99f
    0x9a5: v9a5(0x2) = CONST 
    0x9a7: v9a7(0x20) = CONST 
    0x9a9: MSTORE v9a7(0x20), v9a5(0x2)
    0x9aa: v9aa(0x40) = CONST 
    0x9ad: v9ad = SHA3 v9a0(0x0), v9aa(0x40)
    0x9ae: v9ae = SLOAD v9ad
    0x9af: v9af(0x9be) = CONST 
    0x9b4: v9b4(0xffffffff) = CONST 
    0x9b9: v9b9(0xe2f) = CONST 
    0x9bc: v9bc(0xe2f) = AND v9b9(0xe2f), v9b4(0xffffffff)
    0x9bd: v9bd_0 = CALLPRIVATE v9bc(0xe2f), v2e1, v9ae, v9af(0x9be)

    Begin block 0x9be
    prev=[0x995], succ=[0x9f3]
    =================================
    0x9bf: v9bf(0x1) = CONST 
    0x9c1: v9c1(0xa0) = CONST 
    0x9c3: v9c3(0x2) = CONST 
    0x9c5: v9c5(0x10000000000000000000000000000000000000000) = EXP v9c3(0x2), v9c1(0xa0)
    0x9c6: v9c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9c5(0x10000000000000000000000000000000000000000), v9bf(0x1)
    0x9c7: v9c7 = CALLER 
    0x9c9: v9c9 = AND v9c6(0xffffffffffffffffffffffffffffffffffffffff), v9c7
    0x9ca: v9ca(0x0) = CONST 
    0x9ce: MSTORE v9ca(0x0), v9c9
    0x9cf: v9cf(0x2) = CONST 
    0x9d1: v9d1(0x20) = CONST 
    0x9d3: MSTORE v9d1(0x20), v9cf(0x2)
    0x9d4: v9d4(0x40) = CONST 
    0x9d8: v9d8 = SHA3 v9ca(0x0), v9d4(0x40)
    0x9dc: SSTORE v9d8, v9bd_0
    0x9df: v9df = AND v2de, v9c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x9e1: MSTORE v9ca(0x0), v9df
    0x9e2: v9e2 = SHA3 v9ca(0x0), v9d4(0x40)
    0x9e3: v9e3 = SLOAD v9e2
    0x9e4: v9e4(0x9f3) = CONST 
    0x9e9: v9e9(0xffffffff) = CONST 
    0x9ee: v9ee(0xe41) = CONST 
    0x9f1: v9f1(0xe41) = AND v9ee(0xe41), v9e9(0xffffffff)
    0x9f2: v9f2_0 = CALLPRIVATE v9f1(0xe41), v2e1, v9e3, v9e4(0x9f3)

    Begin block 0x9f3
    prev=[0x9be], succ=[0x11454]
    =================================
    0x9f4: v9f4(0x1) = CONST 
    0x9f6: v9f6(0xa0) = CONST 
    0x9f8: v9f8(0x2) = CONST 
    0x9fa: v9fa(0x10000000000000000000000000000000000000000) = EXP v9f8(0x2), v9f6(0xa0)
    0x9fb: v9fb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9fa(0x10000000000000000000000000000000000000000), v9f4(0x1)
    0x9fe: v9fe = AND v2de, v9fb(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ff: v9ff(0x0) = CONST 
    0xa03: MSTORE v9ff(0x0), v9fe
    0xa04: va04(0x2) = CONST 
    0xa06: va06(0x20) = CONST 
    0xa0a: MSTORE va06(0x20), va04(0x2)
    0xa0b: va0b(0x40) = CONST 
    0xa10: va10 = SHA3 v9ff(0x0), va0b(0x40)
    0xa14: SSTORE va10, v9f2_0
    0xa16: va16 = MLOAD va0b(0x40)
    0xa19: MSTORE va16, v2e1
    0xa1b: va1b = MLOAD va0b(0x40)
    0xa1e: va1e = CALLER 
    0xa21: va21 = AND v9fb(0xffffffffffffffffffffffffffffffffffffffff), va1e
    0xa23: va23(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa48: va48 = SUB va16, va1b
    0xa49: va49 = ADD va48, va06(0x20)
    0xa4b: LOG3 va1b, va49, va23(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va21, v9fe
    0xa4d: va4d(0x1) = CONST 
    0xa54: JUMP v2d0(0x11454)

    Begin block 0x11454
    prev=[0x9f3], succ=[]
    =================================
    0x11455: v11455(0x40) = CONST 
    0x11458: v11458 = MLOAD v11455(0x40)
    0x1145a: v1145a = ISZERO va4d(0x1)
    0x1145b: v1145b = ISZERO v1145a
    0x1145d: MSTORE v11458, v1145b
    0x1145e: v1145e = MLOAD v11455(0x40)
    0x11462: v11462 = SUB v11458, v1145e
    0x11463: v11463(0x20) = CONST 
    0x11465: v11465 = ADD v11463(0x20), v11462
    0x11467: RETURN v1145e, v11465

}

function distributionFinished()() public {
    Begin block 0x2e6
    prev=[], succ=[0x2ee, 0x2f2]
    =================================
    0x2e7: v2e7 = CALLVALUE 
    0x2e9: v2e9 = ISZERO v2e7
    0x2ea: v2ea(0x2f2) = CONST 
    0x2ed: JUMPI v2ea(0x2f2), v2e9

    Begin block 0x2ee
    prev=[0x2e6], succ=[]
    =================================
    0x2ee: v2ee(0x0) = CONST 
    0x2f1: REVERT v2ee(0x0), v2ee(0x0)

    Begin block 0x2f2
    prev=[0x2e6], succ=[0xa55]
    =================================
    0x2f4: v2f4(0x11487) = CONST 
    0x2f7: v2f7(0xa55) = CONST 
    0x2fa: JUMP v2f7(0xa55)

    Begin block 0xa55
    prev=[0x2f2], succ=[0x11487]
    =================================
    0xa56: va56(0x9) = CONST 
    0xa58: va58 = SLOAD va56(0x9)
    0xa59: va59(0xff) = CONST 
    0xa5b: va5b = AND va59(0xff), va58
    0xa5d: JUMP v2f4(0x11487)

    Begin block 0x11487
    prev=[0xa55], succ=[]
    =================================
    0x11488: v11488(0x40) = CONST 
    0x1148b: v1148b = MLOAD v11488(0x40)
    0x1148d: v1148d = ISZERO va5b
    0x1148e: v1148e = ISZERO v1148d
    0x11490: MSTORE v1148b, v1148e
    0x11491: v11491 = MLOAD v11488(0x40)
    0x11495: v11495 = SUB v1148b, v11491
    0x11496: v11496(0x20) = CONST 
    0x11498: v11498 = ADD v11496(0x20), v11495
    0x1149a: RETURN v11491, v11498

}

function getTokenBalance(address,address)() public {
    Begin block 0x2fb
    prev=[], succ=[0x303, 0x307]
    =================================
    0x2fc: v2fc = CALLVALUE 
    0x2fe: v2fe = ISZERO v2fc
    0x2ff: v2ff(0x307) = CONST 
    0x302: JUMPI v2ff(0x307), v2fe

    Begin block 0x303
    prev=[0x2fb], succ=[]
    =================================
    0x303: v303(0x0) = CONST 
    0x306: REVERT v303(0x0), v303(0x0)

    Begin block 0x307
    prev=[0x2fb], succ=[0xa5e]
    =================================
    0x309: v309(0x114ba) = CONST 
    0x30c: v30c(0x1) = CONST 
    0x30e: v30e(0xa0) = CONST 
    0x310: v310(0x2) = CONST 
    0x312: v312(0x10000000000000000000000000000000000000000) = EXP v310(0x2), v30e(0xa0)
    0x313: v313(0xffffffffffffffffffffffffffffffffffffffff) = SUB v312(0x10000000000000000000000000000000000000000), v30c(0x1)
    0x314: v314(0x4) = CONST 
    0x316: v316 = CALLDATALOAD v314(0x4)
    0x318: v318 = AND v313(0xffffffffffffffffffffffffffffffffffffffff), v316
    0x31a: v31a(0x24) = CONST 
    0x31c: v31c = CALLDATALOAD v31a(0x24)
    0x31d: v31d = AND v31c, v313(0xffffffffffffffffffffffffffffffffffffffff)
    0x31e: v31e(0xa5e) = CONST 
    0x321: JUMP v31e(0xa5e)

    Begin block 0xa5e
    prev=[0x307], succ=[0xabd, 0xac1]
    =================================
    0xa5f: va5f(0x0) = CONST 
    0xa62: va62(0x0) = CONST 
    0xa68: va68(0x1) = CONST 
    0xa6a: va6a(0xa0) = CONST 
    0xa6c: va6c(0x2) = CONST 
    0xa6e: va6e(0x10000000000000000000000000000000000000000) = EXP va6c(0x2), va6a(0xa0)
    0xa6f: va6f(0xffffffffffffffffffffffffffffffffffffffff) = SUB va6e(0x10000000000000000000000000000000000000000), va68(0x1)
    0xa70: va70 = AND va6f(0xffffffffffffffffffffffffffffffffffffffff), v318
    0xa71: va71(0x70a08231) = CONST 
    0xa77: va77(0x40) = CONST 
    0xa79: va79 = MLOAD va77(0x40)
    0xa7b: va7b(0xffffffff) = CONST 
    0xa80: va80(0x70a08231) = AND va7b(0xffffffff), va71(0x70a08231)
    0xa81: va81(0xe0) = CONST 
    0xa83: va83(0x2) = CONST 
    0xa85: va85(0x100000000000000000000000000000000000000000000000000000000) = EXP va83(0x2), va81(0xe0)
    0xa86: va86(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL va85(0x100000000000000000000000000000000000000000000000000000000), va80(0x70a08231)
    0xa88: MSTORE va79, va86(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xa89: va89(0x4) = CONST 
    0xa8b: va8b = ADD va89(0x4), va79
    0xa8e: va8e(0x1) = CONST 
    0xa90: va90(0xa0) = CONST 
    0xa92: va92(0x2) = CONST 
    0xa94: va94(0x10000000000000000000000000000000000000000) = EXP va92(0x2), va90(0xa0)
    0xa95: va95(0xffffffffffffffffffffffffffffffffffffffff) = SUB va94(0x10000000000000000000000000000000000000000), va8e(0x1)
    0xa96: va96 = AND va95(0xffffffffffffffffffffffffffffffffffffffff), v31d
    0xa97: va97(0x1) = CONST 
    0xa99: va99(0xa0) = CONST 
    0xa9b: va9b(0x2) = CONST 
    0xa9d: va9d(0x10000000000000000000000000000000000000000) = EXP va9b(0x2), va99(0xa0)
    0xa9e: va9e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va9d(0x10000000000000000000000000000000000000000), va97(0x1)
    0xa9f: va9f = AND va9e(0xffffffffffffffffffffffffffffffffffffffff), va96
    0xaa1: MSTORE va8b, va9f
    0xaa2: vaa2(0x20) = CONST 
    0xaa4: vaa4 = ADD vaa2(0x20), va8b
    0xaa8: vaa8(0x20) = CONST 
    0xaaa: vaaa(0x40) = CONST 
    0xaac: vaac = MLOAD vaaa(0x40)
    0xaaf: vaaf = SUB vaa4, vaac
    0xab1: vab1(0x0) = CONST 
    0xab5: vab5 = EXTCODESIZE va70
    0xab6: vab6 = ISZERO vab5
    0xab8: vab8 = ISZERO vab6
    0xab9: vab9(0xac1) = CONST 
    0xabc: JUMPI vab9(0xac1), vab8

    Begin block 0xabd
    prev=[0xa5e], succ=[]
    =================================
    0xabd: vabd(0x0) = CONST 
    0xac0: REVERT vabd(0x0), vabd(0x0)

    Begin block 0xac1
    prev=[0xa5e], succ=[0xacc, 0xad5]
    =================================
    0xac3: vac3 = GAS 
    0xac4: vac4 = CALL vac3, va70, vab1(0x0), vaac, vaaf, vaac, vaa8(0x20)
    0xac5: vac5 = ISZERO vac4
    0xac7: vac7 = ISZERO vac5
    0xac8: vac8(0xad5) = CONST 
    0xacb: JUMPI vac8(0xad5), vac7

    Begin block 0xacc
    prev=[0xac1], succ=[]
    =================================
    0xacc: vacc = RETURNDATASIZE 
    0xacd: vacd(0x0) = CONST 
    0xad0: RETURNDATACOPY vacd(0x0), vacd(0x0), vacc
    0xad1: vad1 = RETURNDATASIZE 
    0xad2: vad2(0x0) = CONST 
    0xad4: REVERT vad2(0x0), vad1

    Begin block 0xad5
    prev=[0xac1], succ=[0xae7, 0xaeb]
    =================================
    0xada: vada(0x40) = CONST 
    0xadc: vadc = MLOAD vada(0x40)
    0xadd: vadd = RETURNDATASIZE 
    0xade: vade(0x20) = CONST 
    0xae1: vae1 = LT vadd, vade(0x20)
    0xae2: vae2 = ISZERO vae1
    0xae3: vae3(0xaeb) = CONST 
    0xae6: JUMPI vae3(0xaeb), vae2

    Begin block 0xae7
    prev=[0xad5], succ=[]
    =================================
    0xae7: vae7(0x0) = CONST 
    0xaea: REVERT vae7(0x0), vae7(0x0)

    Begin block 0xaeb
    prev=[0xad5], succ=[0x114ba]
    =================================
    0xaed: vaed = MLOAD vadc
    0xaf5: JUMP v309(0x114ba)

    Begin block 0x114ba
    prev=[0xaeb], succ=[]
    =================================
    0x114bb: v114bb(0x40) = CONST 
    0x114be: v114be = MLOAD v114bb(0x40)
    0x114c1: MSTORE v114be, vaed
    0x114c2: v114c2 = MLOAD v114bb(0x40)
    0x114c6: v114c6 = SUB v114be, v114c2
    0x114c7: v114c7(0x20) = CONST 
    0x114c9: v114c9 = ADD v114c7(0x20), v114c6
    0x114cb: RETURN v114c2, v114c9

}

function totalRemaining()() public {
    Begin block 0x322
    prev=[], succ=[0x32a, 0x32e]
    =================================
    0x323: v323 = CALLVALUE 
    0x325: v325 = ISZERO v323
    0x326: v326(0x32e) = CONST 
    0x329: JUMPI v326(0x32e), v325

    Begin block 0x32a
    prev=[0x322], succ=[]
    =================================
    0x32a: v32a(0x0) = CONST 
    0x32d: REVERT v32a(0x0), v32a(0x0)

    Begin block 0x32e
    prev=[0x322], succ=[0xaf6]
    =================================
    0x330: v330(0x114eb) = CONST 
    0x333: v333(0xaf6) = CONST 
    0x336: JUMP v333(0xaf6)

    Begin block 0xaf6
    prev=[0x32e], succ=[0x114eb]
    =================================
    0xaf7: vaf7(0x7) = CONST 
    0xaf9: vaf9 = SLOAD vaf7(0x7)
    0xafb: JUMP v330(0x114eb)

    Begin block 0x114eb
    prev=[0xaf6], succ=[]
    =================================
    0x114ec: v114ec(0x40) = CONST 
    0x114ef: v114ef = MLOAD v114ec(0x40)
    0x114f2: MSTORE v114ef, vaf9
    0x114f3: v114f3 = MLOAD v114ec(0x40)
    0x114f7: v114f7 = SUB v114ef, v114f3
    0x114f8: v114f8(0x20) = CONST 
    0x114fa: v114fa = ADD v114f8(0x20), v114f7
    0x114fc: RETURN v114f3, v114fa

}

function allowance(address,address)() public {
    Begin block 0x337
    prev=[], succ=[0x33f, 0x343]
    =================================
    0x338: v338 = CALLVALUE 
    0x33a: v33a = ISZERO v338
    0x33b: v33b(0x343) = CONST 
    0x33e: JUMPI v33b(0x343), v33a

    Begin block 0x33f
    prev=[0x337], succ=[]
    =================================
    0x33f: v33f(0x0) = CONST 
    0x342: REVERT v33f(0x0), v33f(0x0)

    Begin block 0x343
    prev=[0x337], succ=[0xafc]
    =================================
    0x345: v345(0x1151c) = CONST 
    0x348: v348(0x1) = CONST 
    0x34a: v34a(0xa0) = CONST 
    0x34c: v34c(0x2) = CONST 
    0x34e: v34e(0x10000000000000000000000000000000000000000) = EXP v34c(0x2), v34a(0xa0)
    0x34f: v34f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34e(0x10000000000000000000000000000000000000000), v348(0x1)
    0x350: v350(0x4) = CONST 
    0x352: v352 = CALLDATALOAD v350(0x4)
    0x354: v354 = AND v34f(0xffffffffffffffffffffffffffffffffffffffff), v352
    0x356: v356(0x24) = CONST 
    0x358: v358 = CALLDATALOAD v356(0x24)
    0x359: v359 = AND v358, v34f(0xffffffffffffffffffffffffffffffffffffffff)
    0x35a: v35a(0xafc) = CONST 
    0x35d: JUMP v35a(0xafc)

    Begin block 0xafc
    prev=[0x343], succ=[0x1151c]
    =================================
    0xafd: vafd(0x1) = CONST 
    0xaff: vaff(0xa0) = CONST 
    0xb01: vb01(0x2) = CONST 
    0xb03: vb03(0x10000000000000000000000000000000000000000) = EXP vb01(0x2), vaff(0xa0)
    0xb04: vb04(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb03(0x10000000000000000000000000000000000000000), vafd(0x1)
    0xb07: vb07 = AND vb04(0xffffffffffffffffffffffffffffffffffffffff), v354
    0xb08: vb08(0x0) = CONST 
    0xb0c: MSTORE vb08(0x0), vb07
    0xb0d: vb0d(0x3) = CONST 
    0xb0f: vb0f(0x20) = CONST 
    0xb13: MSTORE vb0f(0x20), vb0d(0x3)
    0xb14: vb14(0x40) = CONST 
    0xb18: vb18 = SHA3 vb08(0x0), vb14(0x40)
    0xb1c: vb1c = AND vb04(0xffffffffffffffffffffffffffffffffffffffff), v359
    0xb1e: MSTORE vb08(0x0), vb1c
    0xb22: MSTORE vb0f(0x20), vb18
    0xb23: vb23 = SHA3 vb08(0x0), vb14(0x40)
    0xb24: vb24 = SLOAD vb23
    0xb26: JUMP v345(0x1151c)

    Begin block 0x1151c
    prev=[0xafc], succ=[]
    =================================
    0x1151d: v1151d(0x40) = CONST 
    0x11520: v11520 = MLOAD v1151d(0x40)
    0x11523: MSTORE v11520, vb24
    0x11524: v11524 = MLOAD v1151d(0x40)
    0x11528: v11528 = SUB v11520, v11524
    0x11529: v11529(0x20) = CONST 
    0x1152b: v1152b = ADD v11529(0x20), v11528
    0x1152d: RETURN v11524, v1152b

}

function withdrawForeignTokens(address)() public {
    Begin block 0x35e
    prev=[], succ=[0x366, 0x36a]
    =================================
    0x35f: v35f = CALLVALUE 
    0x361: v361 = ISZERO v35f
    0x362: v362(0x36a) = CONST 
    0x365: JUMPI v362(0x36a), v361

    Begin block 0x366
    prev=[0x35e], succ=[]
    =================================
    0x366: v366(0x0) = CONST 
    0x369: REVERT v366(0x0), v366(0x0)

    Begin block 0x36a
    prev=[0x35e], succ=[0xb27]
    =================================
    0x36c: v36c(0x1154d) = CONST 
    0x36f: v36f(0x1) = CONST 
    0x371: v371(0xa0) = CONST 
    0x373: v373(0x2) = CONST 
    0x375: v375(0x10000000000000000000000000000000000000000) = EXP v373(0x2), v371(0xa0)
    0x376: v376(0xffffffffffffffffffffffffffffffffffffffff) = SUB v375(0x10000000000000000000000000000000000000000), v36f(0x1)
    0x377: v377(0x4) = CONST 
    0x379: v379 = CALLDATALOAD v377(0x4)
    0x37a: v37a = AND v379, v376(0xffffffffffffffffffffffffffffffffffffffff)
    0x37b: v37b(0xb27) = CONST 
    0x37e: JUMP v37b(0xb27)

    Begin block 0xb27
    prev=[0x36a], succ=[0xb45, 0xb49]
    =================================
    0xb28: vb28(0x1) = CONST 
    0xb2a: vb2a = SLOAD vb28(0x1)
    0xb2b: vb2b(0x0) = CONST 
    0xb32: vb32 = CALLER 
    0xb33: vb33(0x1) = CONST 
    0xb35: vb35(0xa0) = CONST 
    0xb37: vb37(0x2) = CONST 
    0xb39: vb39(0x10000000000000000000000000000000000000000) = EXP vb37(0x2), vb35(0xa0)
    0xb3a: vb3a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb39(0x10000000000000000000000000000000000000000), vb33(0x1)
    0xb3d: vb3d = AND vb3a(0xffffffffffffffffffffffffffffffffffffffff), vb32
    0xb3f: vb3f = AND vb2a, vb3a(0xffffffffffffffffffffffffffffffffffffffff)
    0xb40: vb40 = EQ vb3f, vb3d
    0xb41: vb41(0xb49) = CONST 
    0xb44: JUMPI vb41(0xb49), vb40

    Begin block 0xb45
    prev=[0xb27], succ=[]
    =================================
    0xb45: vb45(0x0) = CONST 
    0xb48: REVERT vb45(0x0), vb45(0x0)

    Begin block 0xb49
    prev=[0xb27], succ=[0xba3, 0xba7]
    =================================
    0xb4e: vb4e(0x1) = CONST 
    0xb50: vb50(0xa0) = CONST 
    0xb52: vb52(0x2) = CONST 
    0xb54: vb54(0x10000000000000000000000000000000000000000) = EXP vb52(0x2), vb50(0xa0)
    0xb55: vb55(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb54(0x10000000000000000000000000000000000000000), vb4e(0x1)
    0xb56: vb56 = AND vb55(0xffffffffffffffffffffffffffffffffffffffff), v37a
    0xb57: vb57(0x70a08231) = CONST 
    0xb5c: vb5c = ADDRESS 
    0xb5d: vb5d(0x40) = CONST 
    0xb5f: vb5f = MLOAD vb5d(0x40)
    0xb61: vb61(0xffffffff) = CONST 
    0xb66: vb66(0x70a08231) = AND vb61(0xffffffff), vb57(0x70a08231)
    0xb67: vb67(0xe0) = CONST 
    0xb69: vb69(0x2) = CONST 
    0xb6b: vb6b(0x100000000000000000000000000000000000000000000000000000000) = EXP vb69(0x2), vb67(0xe0)
    0xb6c: vb6c(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vb6b(0x100000000000000000000000000000000000000000000000000000000), vb66(0x70a08231)
    0xb6e: MSTORE vb5f, vb6c(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xb6f: vb6f(0x4) = CONST 
    0xb71: vb71 = ADD vb6f(0x4), vb5f
    0xb74: vb74(0x1) = CONST 
    0xb76: vb76(0xa0) = CONST 
    0xb78: vb78(0x2) = CONST 
    0xb7a: vb7a(0x10000000000000000000000000000000000000000) = EXP vb78(0x2), vb76(0xa0)
    0xb7b: vb7b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb7a(0x10000000000000000000000000000000000000000), vb74(0x1)
    0xb7c: vb7c = AND vb7b(0xffffffffffffffffffffffffffffffffffffffff), vb5c
    0xb7d: vb7d(0x1) = CONST 
    0xb7f: vb7f(0xa0) = CONST 
    0xb81: vb81(0x2) = CONST 
    0xb83: vb83(0x10000000000000000000000000000000000000000) = EXP vb81(0x2), vb7f(0xa0)
    0xb84: vb84(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb83(0x10000000000000000000000000000000000000000), vb7d(0x1)
    0xb85: vb85 = AND vb84(0xffffffffffffffffffffffffffffffffffffffff), vb7c
    0xb87: MSTORE vb71, vb85
    0xb88: vb88(0x20) = CONST 
    0xb8a: vb8a = ADD vb88(0x20), vb71
    0xb8e: vb8e(0x20) = CONST 
    0xb90: vb90(0x40) = CONST 
    0xb92: vb92 = MLOAD vb90(0x40)
    0xb95: vb95 = SUB vb8a, vb92
    0xb97: vb97(0x0) = CONST 
    0xb9b: vb9b = EXTCODESIZE vb56
    0xb9c: vb9c = ISZERO vb9b
    0xb9e: vb9e = ISZERO vb9c
    0xb9f: vb9f(0xba7) = CONST 
    0xba2: JUMPI vb9f(0xba7), vb9e

    Begin block 0xba3
    prev=[0xb49], succ=[]
    =================================
    0xba3: vba3(0x0) = CONST 
    0xba6: REVERT vba3(0x0), vba3(0x0)

    Begin block 0xba7
    prev=[0xb49], succ=[0xbb2, 0xbbb]
    =================================
    0xba9: vba9 = GAS 
    0xbaa: vbaa = CALL vba9, vb56, vb97(0x0), vb92, vb95, vb92, vb8e(0x20)
    0xbab: vbab = ISZERO vbaa
    0xbad: vbad = ISZERO vbab
    0xbae: vbae(0xbbb) = CONST 
    0xbb1: JUMPI vbae(0xbbb), vbad

    Begin block 0xbb2
    prev=[0xba7], succ=[]
    =================================
    0xbb2: vbb2 = RETURNDATASIZE 
    0xbb3: vbb3(0x0) = CONST 
    0xbb6: RETURNDATACOPY vbb3(0x0), vbb3(0x0), vbb2
    0xbb7: vbb7 = RETURNDATASIZE 
    0xbb8: vbb8(0x0) = CONST 
    0xbba: REVERT vbb8(0x0), vbb7

    Begin block 0xbbb
    prev=[0xba7], succ=[0xbcd, 0xbd1]
    =================================
    0xbc0: vbc0(0x40) = CONST 
    0xbc2: vbc2 = MLOAD vbc0(0x40)
    0xbc3: vbc3 = RETURNDATASIZE 
    0xbc4: vbc4(0x20) = CONST 
    0xbc7: vbc7 = LT vbc3, vbc4(0x20)
    0xbc8: vbc8 = ISZERO vbc7
    0xbc9: vbc9(0xbd1) = CONST 
    0xbcc: JUMPI vbc9(0xbd1), vbc8

    Begin block 0xbcd
    prev=[0xbbb], succ=[]
    =================================
    0xbcd: vbcd(0x0) = CONST 
    0xbd0: REVERT vbcd(0x0), vbcd(0x0)

    Begin block 0xbd1
    prev=[0xbbb], succ=[0xc41, 0xc45]
    =================================
    0xbd3: vbd3 = MLOAD vbc2
    0xbd4: vbd4(0x1) = CONST 
    0xbd6: vbd6 = SLOAD vbd4(0x1)
    0xbd7: vbd7(0x40) = CONST 
    0xbda: vbda = MLOAD vbd7(0x40)
    0xbdb: vbdb(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0xbfd: MSTORE vbda, vbdb(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xbfe: vbfe(0x1) = CONST 
    0xc00: vc00(0xa0) = CONST 
    0xc02: vc02(0x2) = CONST 
    0xc04: vc04(0x10000000000000000000000000000000000000000) = EXP vc02(0x2), vc00(0xa0)
    0xc05: vc05(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc04(0x10000000000000000000000000000000000000000), vbfe(0x1)
    0xc08: vc08 = AND vc05(0xffffffffffffffffffffffffffffffffffffffff), vbd6
    0xc09: vc09(0x4) = CONST 
    0xc0c: vc0c = ADD vbda, vc09(0x4)
    0xc0d: MSTORE vc0c, vc08
    0xc0e: vc0e(0x24) = CONST 
    0xc11: vc11 = ADD vbda, vc0e(0x24)
    0xc14: MSTORE vc11, vbd3
    0xc16: vc16 = MLOAD vbd7(0x40)
    0xc1c: vc1c = AND v37a, vc05(0xffffffffffffffffffffffffffffffffffffffff)
    0xc1e: vc1e(0xa9059cbb) = CONST 
    0xc24: vc24(0x44) = CONST 
    0xc28: vc28 = ADD vbda, vc24(0x44)
    0xc2a: vc2a(0x20) = CONST 
    0xc32: vc32 = SUB vbda, vc16
    0xc33: vc33 = ADD vc32, vc24(0x44)
    0xc35: vc35(0x0) = CONST 
    0xc39: vc39 = EXTCODESIZE vc1c
    0xc3a: vc3a = ISZERO vc39
    0xc3c: vc3c = ISZERO vc3a
    0xc3d: vc3d(0xc45) = CONST 
    0xc40: JUMPI vc3d(0xc45), vc3c

    Begin block 0xc41
    prev=[0xbd1], succ=[]
    =================================
    0xc41: vc41(0x0) = CONST 
    0xc44: REVERT vc41(0x0), vc41(0x0)

    Begin block 0xc45
    prev=[0xbd1], succ=[0xc50, 0xc59]
    =================================
    0xc47: vc47 = GAS 
    0xc48: vc48 = CALL vc47, vc1c, vc35(0x0), vc16, vc33, vc16, vc2a(0x20)
    0xc49: vc49 = ISZERO vc48
    0xc4b: vc4b = ISZERO vc49
    0xc4c: vc4c(0xc59) = CONST 
    0xc4f: JUMPI vc4c(0xc59), vc4b

    Begin block 0xc50
    prev=[0xc45], succ=[]
    =================================
    0xc50: vc50 = RETURNDATASIZE 
    0xc51: vc51(0x0) = CONST 
    0xc54: RETURNDATACOPY vc51(0x0), vc51(0x0), vc50
    0xc55: vc55 = RETURNDATASIZE 
    0xc56: vc56(0x0) = CONST 
    0xc58: REVERT vc56(0x0), vc55

    Begin block 0xc59
    prev=[0xc45], succ=[0xc6b, 0xc6f]
    =================================
    0xc5e: vc5e(0x40) = CONST 
    0xc60: vc60 = MLOAD vc5e(0x40)
    0xc61: vc61 = RETURNDATASIZE 
    0xc62: vc62(0x20) = CONST 
    0xc65: vc65 = LT vc61, vc62(0x20)
    0xc66: vc66 = ISZERO vc65
    0xc67: vc67(0xc6f) = CONST 
    0xc6a: JUMPI vc67(0xc6f), vc66

    Begin block 0xc6b
    prev=[0xc59], succ=[]
    =================================
    0xc6b: vc6b(0x0) = CONST 
    0xc6e: REVERT vc6b(0x0), vc6b(0x0)

    Begin block 0xc6f
    prev=[0xc59], succ=[0x1154d]
    =================================
    0xc71: vc71 = MLOAD vc60
    0xc78: JUMP v36c(0x1154d)

    Begin block 0x1154d
    prev=[0xc6f], succ=[]
    =================================
    0x1154e: v1154e(0x40) = CONST 
    0x11551: v11551 = MLOAD v1154e(0x40)
    0x11553: v11553 = ISZERO vc71
    0x11554: v11554 = ISZERO v11553
    0x11556: MSTORE v11551, v11554
    0x11557: v11557 = MLOAD v1154e(0x40)
    0x1155b: v1155b = SUB v11551, v11557
    0x1155c: v1155c(0x20) = CONST 
    0x1155e: v1155e = ADD v1155c(0x20), v1155b
    0x11560: RETURN v11557, v1155e

}

function totalDistributed()() public {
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
    prev=[0x37f], succ=[0xc79]
    =================================
    0x38d: v38d(0x11580) = CONST 
    0x390: v390(0xc79) = CONST 
    0x393: JUMP v390(0xc79)

    Begin block 0xc79
    prev=[0x38b], succ=[0x11580]
    =================================
    0xc7a: vc7a(0x6) = CONST 
    0xc7c: vc7c = SLOAD vc7a(0x6)
    0xc7e: JUMP v38d(0x11580)

    Begin block 0x11580
    prev=[0xc79], succ=[]
    =================================
    0x11581: v11581(0x40) = CONST 
    0x11584: v11584 = MLOAD v11581(0x40)
    0x11587: MSTORE v11584, vc7c
    0x11588: v11588 = MLOAD v11581(0x40)
    0x1158c: v1158c = SUB v11584, v11588
    0x1158d: v1158d(0x20) = CONST 
    0x1158f: v1158f = ADD v1158d(0x20), v1158c
    0x11591: RETURN v11588, v1158f

}

function transferOwnership(address)() public {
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
    prev=[0x394], succ=[0x115b1]
    =================================
    0x3a2: v3a2(0x115b1) = CONST 
    0x3a5: v3a5(0x1) = CONST 
    0x3a7: v3a7(0xa0) = CONST 
    0x3a9: v3a9(0x2) = CONST 
    0x3ab: v3ab(0x10000000000000000000000000000000000000000) = EXP v3a9(0x2), v3a7(0xa0)
    0x3ac: v3ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ab(0x10000000000000000000000000000000000000000), v3a5(0x1)
    0x3ad: v3ad(0x4) = CONST 
    0x3af: v3af = CALLDATALOAD v3ad(0x4)
    0x3b0: v3b0 = AND v3af, v3ac(0xffffffffffffffffffffffffffffffffffffffff)
    0x3b1: v3b1(0xc7f) = CONST 
    0x3b4: CALLPRIVATE v3b1(0xc7f), v3b0, v3a2(0x115b1)

    Begin block 0x115b1
    prev=[0x3a0], succ=[]
    =================================
    0x115b2: STOP 

}

function blacklist(address)() public {
    Begin block 0x3b5
    prev=[], succ=[0x3bd, 0x3c1]
    =================================
    0x3b6: v3b6 = CALLVALUE 
    0x3b8: v3b8 = ISZERO v3b6
    0x3b9: v3b9(0x3c1) = CONST 
    0x3bc: JUMPI v3b9(0x3c1), v3b8

    Begin block 0x3bd
    prev=[0x3b5], succ=[]
    =================================
    0x3bd: v3bd(0x0) = CONST 
    0x3c0: REVERT v3bd(0x0), v3bd(0x0)

    Begin block 0x3c1
    prev=[0x3b5], succ=[0xcd5]
    =================================
    0x3c3: v3c3(0x115d2) = CONST 
    0x3c6: v3c6(0x1) = CONST 
    0x3c8: v3c8(0xa0) = CONST 
    0x3ca: v3ca(0x2) = CONST 
    0x3cc: v3cc(0x10000000000000000000000000000000000000000) = EXP v3ca(0x2), v3c8(0xa0)
    0x3cd: v3cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cc(0x10000000000000000000000000000000000000000), v3c6(0x1)
    0x3ce: v3ce(0x4) = CONST 
    0x3d0: v3d0 = CALLDATALOAD v3ce(0x4)
    0x3d1: v3d1 = AND v3d0, v3cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d2: v3d2(0xcd5) = CONST 
    0x3d5: JUMP v3d2(0xcd5)

    Begin block 0xcd5
    prev=[0x3c1], succ=[0x115d2]
    =================================
    0xcd6: vcd6(0x4) = CONST 
    0xcd8: vcd8(0x20) = CONST 
    0xcda: MSTORE vcd8(0x20), vcd6(0x4)
    0xcdb: vcdb(0x0) = CONST 
    0xcdf: MSTORE vcdb(0x0), v3d1
    0xce0: vce0(0x40) = CONST 
    0xce3: vce3 = SHA3 vcdb(0x0), vce0(0x40)
    0xce4: vce4 = SLOAD vce3
    0xce5: vce5(0xff) = CONST 
    0xce7: vce7 = AND vce5(0xff), vce4
    0xce9: JUMP v3c3(0x115d2)

    Begin block 0x115d2
    prev=[0xcd5], succ=[]
    =================================
    0x115d3: v115d3(0x40) = CONST 
    0x115d6: v115d6 = MLOAD v115d3(0x40)
    0x115d8: v115d8 = ISZERO vce7
    0x115d9: v115d9 = ISZERO v115d8
    0x115db: MSTORE v115d6, v115d9
    0x115dc: v115dc = MLOAD v115d3(0x40)
    0x115e0: v115e0 = SUB v115d6, v115dc
    0x115e1: v115e1(0x20) = CONST 
    0x115e3: v115e3 = ADD v115e1(0x20), v115e0
    0x115e5: RETURN v115dc, v115e3

}

function 0x4f6(v4f6arg0, v4f6arg1, v4f6arg2) private {
    Begin block 0x4f6
    prev=[], succ=[0x502, 0x52b]
    =================================
    0x4f7: v4f7(0x0) = CONST 
    0x4fa: v4fa = ISZERO v4f6arg0
    0x4fc: v4fc = ISZERO v4fa
    0x4fe: v4fe(0x52b) = CONST 
    0x501: JUMPI v4fe(0x52b), v4fa

    Begin block 0x502
    prev=[0x4f6], succ=[0x52b]
    =================================
    0x503: v503(0x1) = CONST 
    0x505: v505(0xa0) = CONST 
    0x507: v507(0x2) = CONST 
    0x509: v509(0x10000000000000000000000000000000000000000) = EXP v507(0x2), v505(0xa0)
    0x50a: v50a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v509(0x10000000000000000000000000000000000000000), v503(0x1)
    0x50b: v50b = CALLER 
    0x50d: v50d = AND v50a(0xffffffffffffffffffffffffffffffffffffffff), v50b
    0x50e: v50e(0x0) = CONST 
    0x512: MSTORE v50e(0x0), v50d
    0x513: v513(0x3) = CONST 
    0x515: v515(0x20) = CONST 
    0x519: MSTORE v515(0x20), v513(0x3)
    0x51a: v51a(0x40) = CONST 
    0x51e: v51e = SHA3 v50e(0x0), v51a(0x40)
    0x521: v521 = AND v4f6arg1, v50a(0xffffffffffffffffffffffffffffffffffffffff)
    0x523: MSTORE v50e(0x0), v521
    0x526: MSTORE v515(0x20), v51e
    0x527: v527 = SHA3 v50e(0x0), v51a(0x40)
    0x528: v528 = SLOAD v527
    0x529: v529 = ISZERO v528
    0x52a: v52a = ISZERO v529
    0x4efe: v4efe(0x52b) = CONST 
    0x4f1e: JUMP v4efe(0x52b)

    Begin block 0x52b
    prev=[0x4f6, 0x502], succ=[0x531, 0x538]
    =================================
    0x52b_0x0: v52b_0 = PHI v4fc, v52a
    0x52c: v52c = ISZERO v52b_0
    0x52d: v52d(0x538) = CONST 
    0x530: JUMPI v52d(0x538), v52c

    Begin block 0x531
    prev=[0x52b], succ=[0x11605]
    =================================
    0x532: v532(0x0) = CONST 
    0x534: v534(0x11605) = CONST 
    0x537: JUMP v534(0x11605)

    Begin block 0x11605
    prev=[0x531], succ=[]
    =================================
    0x1160a: RETURNPRIVATE v4f6arg2, v532(0x0)

    Begin block 0x538
    prev=[0x52b], succ=[0x116bd]
    =================================
    0x539: v539(0x1) = CONST 
    0x53b: v53b(0xa0) = CONST 
    0x53d: v53d(0x2) = CONST 
    0x53f: v53f(0x10000000000000000000000000000000000000000) = EXP v53d(0x2), v53b(0xa0)
    0x540: v540(0xffffffffffffffffffffffffffffffffffffffff) = SUB v53f(0x10000000000000000000000000000000000000000), v539(0x1)
    0x541: v541 = CALLER 
    0x543: v543 = AND v540(0xffffffffffffffffffffffffffffffffffffffff), v541
    0x544: v544(0x0) = CONST 
    0x548: MSTORE v544(0x0), v543
    0x549: v549(0x3) = CONST 
    0x54b: v54b(0x20) = CONST 
    0x54f: MSTORE v54b(0x20), v549(0x3)
    0x550: v550(0x40) = CONST 
    0x554: v554 = SHA3 v544(0x0), v550(0x40)
    0x557: v557 = AND v4f6arg1, v540(0xffffffffffffffffffffffffffffffffffffffff)
    0x55a: MSTORE v544(0x0), v557
    0x55d: MSTORE v54b(0x20), v554
    0x561: v561 = SHA3 v544(0x0), v550(0x40)
    0x564: SSTORE v561, v4f6arg0
    0x566: v566 = MLOAD v550(0x40)
    0x569: MSTORE v566, v4f6arg0
    0x56b: v56b = MLOAD v550(0x40)
    0x56c: v56c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x590: v590 = SUB v566, v56b
    0x593: v593 = ADD v54b(0x20), v590
    0x595: LOG3 v56b, v593, v56c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v543, v557
    0x597: v597(0x1) = CONST 
    0x58fe: v58fe(0x116bd) = CONST 
    0x591e: JUMP v58fe(0x116bd)

    Begin block 0x116bd
    prev=[0x538], succ=[]
    =================================
    0x116c2: RETURNPRIVATE v4f6arg2, v597(0x1)

}

function 0x73a(v73aarg0) private {
    Begin block 0x73a
    prev=[], succ=[0x754, 0x758]
    =================================
    0x73b: v73b(0x1) = CONST 
    0x73d: v73d = SLOAD v73b(0x1)
    0x73e: v73e(0x0) = CONST 
    0x741: v741 = CALLER 
    0x742: v742(0x1) = CONST 
    0x744: v744(0xa0) = CONST 
    0x746: v746(0x2) = CONST 
    0x748: v748(0x10000000000000000000000000000000000000000) = EXP v746(0x2), v744(0xa0)
    0x749: v749(0xffffffffffffffffffffffffffffffffffffffff) = SUB v748(0x10000000000000000000000000000000000000000), v742(0x1)
    0x74c: v74c = AND v749(0xffffffffffffffffffffffffffffffffffffffff), v741
    0x74e: v74e = AND v73d, v749(0xffffffffffffffffffffffffffffffffffffffff)
    0x74f: v74f = EQ v74e, v74c
    0x750: v750(0x758) = CONST 
    0x753: JUMPI v750(0x758), v74f

    Begin block 0x754
    prev=[0x73a], succ=[]
    =================================
    0x754: v754(0x0) = CONST 
    0x757: REVERT v754(0x0), v754(0x0)

    Begin block 0x758
    prev=[0x73a], succ=[0x78d, 0x796]
    =================================
    0x75a: v75a(0x1) = CONST 
    0x75c: v75c = SLOAD v75a(0x1)
    0x75d: v75d(0x40) = CONST 
    0x75f: v75f = MLOAD v75d(0x40)
    0x760: v760(0x1) = CONST 
    0x762: v762(0xa0) = CONST 
    0x764: v764(0x2) = CONST 
    0x766: v766(0x10000000000000000000000000000000000000000) = EXP v764(0x2), v762(0xa0)
    0x767: v767(0xffffffffffffffffffffffffffffffffffffffff) = SUB v766(0x10000000000000000000000000000000000000000), v760(0x1)
    0x768: v768 = ADDRESS 
    0x76a: v76a = AND v767(0xffffffffffffffffffffffffffffffffffffffff), v768
    0x76b: v76b = BALANCE v76a
    0x76d: v76d = AND v75c, v767(0xffffffffffffffffffffffffffffffffffffffff)
    0x770: v770 = ISZERO v76b
    0x771: v771(0x8fc) = CONST 
    0x774: v774 = MUL v771(0x8fc), v770
    0x778: v778(0x0) = CONST 
    0x780: v780 = CALL v774, v76d, v76b, v75f, v778(0x0), v75f, v778(0x0)
    0x786: v786 = ISZERO v780
    0x788: v788 = ISZERO v786
    0x789: v789(0x796) = CONST 
    0x78c: JUMPI v789(0x796), v788

    Begin block 0x78d
    prev=[0x758], succ=[]
    =================================
    0x78d: v78d = RETURNDATASIZE 
    0x78e: v78e(0x0) = CONST 
    0x791: RETURNDATACOPY v78e(0x0), v78e(0x0), v78d
    0x792: v792 = RETURNDATASIZE 
    0x793: v793(0x0) = CONST 
    0x795: REVERT v793(0x0), v792

    Begin block 0x796
    prev=[0x758], succ=[]
    =================================
    0x799: RETURNPRIVATE v73aarg0

}

function 0xc7f(vc7farg0, vc7farg1) private {
    Begin block 0xc7f
    prev=[], succ=[0xc96, 0xc9a]
    =================================
    0xc80: vc80(0x1) = CONST 
    0xc82: vc82 = SLOAD vc80(0x1)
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
    prev=[0xc7f], succ=[0xcaa, 0x1162a]
    =================================
    0xc9b: vc9b(0x1) = CONST 
    0xc9d: vc9d(0xa0) = CONST 
    0xc9f: vc9f(0x2) = CONST 
    0xca1: vca1(0x10000000000000000000000000000000000000000) = EXP vc9f(0x2), vc9d(0xa0)
    0xca2: vca2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca1(0x10000000000000000000000000000000000000000), vc9b(0x1)
    0xca4: vca4 = AND vc7farg0, vca2(0xffffffffffffffffffffffffffffffffffffffff)
    0xca5: vca5 = ISZERO vca4
    0xca6: vca6(0x1162a) = CONST 
    0xca9: JUMPI vca6(0x1162a), vca5

    Begin block 0xcaa
    prev=[0xc9a], succ=[0x116e2]
    =================================
    0xcaa: vcaa(0x1) = CONST 
    0xcad: vcad = SLOAD vcaa(0x1)
    0xcae: vcae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc3: vcc3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vcae(0xffffffffffffffffffffffffffffffffffffffff)
    0xcc4: vcc4 = AND vcc3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vcad
    0xcc5: vcc5(0x1) = CONST 
    0xcc7: vcc7(0xa0) = CONST 
    0xcc9: vcc9(0x2) = CONST 
    0xccb: vccb(0x10000000000000000000000000000000000000000) = EXP vcc9(0x2), vcc7(0xa0)
    0xccc: vccc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vccb(0x10000000000000000000000000000000000000000), vcc5(0x1)
    0xcce: vcce = AND vc7farg0, vccc(0xffffffffffffffffffffffffffffffffffffffff)
    0xccf: vccf = OR vcce, vcc4
    0xcd1: SSTORE vcaa(0x1), vccf
    0x62fe: v62fe(0x116e2) = CONST 
    0x631e: JUMP v62fe(0x116e2)

    Begin block 0x116e2
    prev=[0xcaa], succ=[]
    =================================
    0x116e4: RETURNPRIVATE vc7farg1

    Begin block 0x1162a
    prev=[0xc9a], succ=[]
    =================================
    0x1162c: RETURNPRIVATE vc7farg1

}

function 0xcea(vceaarg0, vceaarg1, vceaarg2) private {
    Begin block 0xcea
    prev=[], succ=[0xcf9, 0xcfd]
    =================================
    0xceb: vceb(0x9) = CONST 
    0xced: vced = SLOAD vceb(0x9)
    0xcee: vcee(0x0) = CONST 
    0xcf1: vcf1(0xff) = CONST 
    0xcf3: vcf3 = AND vcf1(0xff), vced
    0xcf4: vcf4 = ISZERO vcf3
    0xcf5: vcf5(0xcfd) = CONST 
    0xcf8: JUMPI vcf5(0xcfd), vcf4

    Begin block 0xcf9
    prev=[0xcea], succ=[]
    =================================
    0xcf9: vcf9(0x0) = CONST 
    0xcfc: REVERT vcf9(0x0), vcf9(0x0)

    Begin block 0xcfd
    prev=[0xcea], succ=[0xd10]
    =================================
    0xcfe: vcfe(0x6) = CONST 
    0xd00: vd00 = SLOAD vcfe(0x6)
    0xd01: vd01(0xd10) = CONST 
    0xd06: vd06(0xffffffff) = CONST 
    0xd0b: vd0b(0xe41) = CONST 
    0xd0e: vd0e(0xe41) = AND vd0b(0xe41), vd06(0xffffffff)
    0xd0f: vd0f_0 = CALLPRIVATE vd0e(0xe41), vceaarg0, vd00, vd01(0xd10)

    Begin block 0xd10
    prev=[0xcfd], succ=[0xd26]
    =================================
    0xd11: vd11(0x6) = CONST 
    0xd13: SSTORE vd11(0x6), vd0f_0
    0xd14: vd14(0x7) = CONST 
    0xd16: vd16 = SLOAD vd14(0x7)
    0xd17: vd17(0xd26) = CONST 
    0xd1c: vd1c(0xffffffff) = CONST 
    0xd21: vd21(0xe2f) = CONST 
    0xd24: vd24(0xe2f) = AND vd21(0xe2f), vd1c(0xffffffff)
    0xd25: vd25_0 = CALLPRIVATE vd24(0xe2f), vceaarg0, vd16, vd17(0xd26)

    Begin block 0xd26
    prev=[0xd10], succ=[0xd52]
    =================================
    0xd27: vd27(0x7) = CONST 
    0xd29: SSTORE vd27(0x7), vd25_0
    0xd2a: vd2a(0x1) = CONST 
    0xd2c: vd2c(0xa0) = CONST 
    0xd2e: vd2e(0x2) = CONST 
    0xd30: vd30(0x10000000000000000000000000000000000000000) = EXP vd2e(0x2), vd2c(0xa0)
    0xd31: vd31(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd30(0x10000000000000000000000000000000000000000), vd2a(0x1)
    0xd33: vd33 = AND vceaarg1, vd31(0xffffffffffffffffffffffffffffffffffffffff)
    0xd34: vd34(0x0) = CONST 
    0xd38: MSTORE vd34(0x0), vd33
    0xd39: vd39(0x2) = CONST 
    0xd3b: vd3b(0x20) = CONST 
    0xd3d: MSTORE vd3b(0x20), vd39(0x2)
    0xd3e: vd3e(0x40) = CONST 
    0xd41: vd41 = SHA3 vd34(0x0), vd3e(0x40)
    0xd42: vd42 = SLOAD vd41
    0xd43: vd43(0xd52) = CONST 
    0xd48: vd48(0xffffffff) = CONST 
    0xd4d: vd4d(0xe41) = CONST 
    0xd50: vd50(0xe41) = AND vd4d(0xe41), vd48(0xffffffff)
    0xd51: vd51_0 = CALLPRIVATE vd50(0xe41), vceaarg0, vd42, vd43(0xd52)

    Begin block 0xd52
    prev=[0xd26], succ=[0x1164c]
    =================================
    0xd53: vd53(0x1) = CONST 
    0xd55: vd55(0xa0) = CONST 
    0xd57: vd57(0x2) = CONST 
    0xd59: vd59(0x10000000000000000000000000000000000000000) = EXP vd57(0x2), vd55(0xa0)
    0xd5a: vd5a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd59(0x10000000000000000000000000000000000000000), vd53(0x1)
    0xd5c: vd5c = AND vceaarg1, vd5a(0xffffffffffffffffffffffffffffffffffffffff)
    0xd5d: vd5d(0x0) = CONST 
    0xd61: MSTORE vd5d(0x0), vd5c
    0xd62: vd62(0x2) = CONST 
    0xd64: vd64(0x20) = CONST 
    0xd68: MSTORE vd64(0x20), vd62(0x2)
    0xd69: vd69(0x40) = CONST 
    0xd6e: vd6e = SHA3 vd5d(0x0), vd69(0x40)
    0xd72: SSTORE vd6e, vd51_0
    0xd74: vd74 = MLOAD vd69(0x40)
    0xd77: MSTORE vd74, vceaarg0
    0xd79: vd79 = MLOAD vd69(0x40)
    0xd7c: vd7c(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77) = CONST 
    0xda1: vda1 = SUB vd74, vd79
    0xda2: vda2 = ADD vda1, vd64(0x20)
    0xda4: LOG2 vd79, vda2, vd7c(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77), vd5c
    0xda5: vda5(0x40) = CONST 
    0xda8: vda8 = MLOAD vda5(0x40)
    0xdab: MSTORE vda8, vceaarg0
    0xdad: vdad = MLOAD vda5(0x40)
    0xdae: vdae(0x1) = CONST 
    0xdb0: vdb0(0xa0) = CONST 
    0xdb2: vdb2(0x2) = CONST 
    0xdb4: vdb4(0x10000000000000000000000000000000000000000) = EXP vdb2(0x2), vdb0(0xa0)
    0xdb5: vdb5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdb4(0x10000000000000000000000000000000000000000), vdae(0x1)
    0xdb7: vdb7 = AND vceaarg1, vdb5(0xffffffffffffffffffffffffffffffffffffffff)
    0xdb9: vdb9(0x0) = CONST 
    0xdbc: vdbc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xde0: vde0 = SUB vda8, vdad
    0xde1: vde1(0x20) = CONST 
    0xde3: vde3 = ADD vde1(0x20), vde0
    0xde5: LOG3 vdad, vde3, vdbc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vdb9(0x0), vdb7
    0xde7: vde7(0x1) = CONST 
    0xde9: vde9(0x1164c) = CONST 
    0xdec: JUMP vde9(0x1164c)

    Begin block 0x1164c
    prev=[0xd52], succ=[]
    =================================
    0x11651: RETURNPRIVATE vceaarg2, vde7(0x1)

}

function 0xe04(ve04arg0, ve04arg1, ve04arg2) private {
    Begin block 0xe04
    prev=[], succ=[0xe11, 0xe20]
    =================================
    0xe05: ve05(0x0) = CONST 
    0xe09: ve09 = MUL ve04arg0, ve04arg1
    0xe0b: ve0b = ISZERO ve04arg1
    0xe0d: ve0d(0xe20) = CONST 
    0xe10: JUMPI ve0d(0xe20), ve0b

    Begin block 0xe11
    prev=[0xe04], succ=[0xe1c, 0xe1d]
    =================================
    0xe16: ve16 = ISZERO ve04arg1
    0xe17: ve17 = ISZERO ve16
    0xe18: ve18(0xe1d) = CONST 
    0xe1b: JUMPI ve18(0xe1d), ve17

    Begin block 0xe1c
    prev=[0xe11], succ=[]
    =================================
    0xe1c: THROW 

    Begin block 0xe1d
    prev=[0xe11], succ=[0xe20]
    =================================
    0xe1e: ve1e = DIV ve09, ve04arg1
    0xe1f: ve1f = EQ ve1e, ve04arg0
    0x6cfe: v6cfe(0xe20) = CONST 
    0x6d1e: JUMP v6cfe(0xe20)

    Begin block 0xe20
    prev=[0xe04, 0xe1d], succ=[0xe27, 0x11671]
    =================================
    0xe20_0x0: ve20_0 = PHI ve0b, ve1f
    0xe21: ve21 = ISZERO ve20_0
    0xe22: ve22 = ISZERO ve21
    0xe23: ve23(0x11671) = CONST 
    0xe26: JUMPI ve23(0x11671), ve22

    Begin block 0xe27
    prev=[0xe20], succ=[]
    =================================
    0xe27: THROW 

    Begin block 0x11671
    prev=[0xe20], succ=[]
    =================================
    0x11677: RETURNPRIVATE ve04arg2, ve09

}

function 0xe2f(ve2farg0, ve2farg1, ve2farg2) private {
    Begin block 0xe2f
    prev=[], succ=[0xe3a, 0xe3b]
    =================================
    0xe30: ve30(0x0) = CONST 
    0xe34: ve34 = GT ve2farg0, ve2farg1
    0xe35: ve35 = ISZERO ve34
    0xe36: ve36(0xe3b) = CONST 
    0xe39: JUMPI ve36(0xe3b), ve35

    Begin block 0xe3a
    prev=[0xe2f], succ=[]
    =================================
    0xe3a: THROW 

    Begin block 0xe3b
    prev=[0xe2f], succ=[]
    =================================
    0xe3e: ve3e = SUB ve2farg1, ve2farg0
    0xe40: RETURNPRIVATE ve2farg2, ve3e

}

function 0xe41(ve41arg0, ve41arg1, ve41arg2) private {
    Begin block 0xe41
    prev=[], succ=[0xe4f, 0x11697]
    =================================
    0xe42: ve42(0x0) = CONST 
    0xe46: ve46 = ADD ve41arg0, ve41arg1
    0xe49: ve49 = LT ve46, ve41arg1
    0xe4a: ve4a = ISZERO ve49
    0xe4b: ve4b(0x11697) = CONST 
    0xe4e: JUMPI ve4b(0x11697), ve4a

    Begin block 0xe4f
    prev=[0xe41], succ=[]
    =================================
    0xe4f: THROW 

    Begin block 0x11697
    prev=[0xe41], succ=[]
    =================================
    0x1169d: RETURNPRIVATE ve41arg2, ve46

}

