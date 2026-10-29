// ---- Gigahorse recovered facts ----
// Contract: b05_contract_071
// Public functions (15):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   fundsWallet()  [0x2194f3a2]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalEthInWei()  [0x933ba413]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   unitsOneEthCanBuy()  [0x65f2bc2e]
//   version()  [0x54fd4d50]
// Storage (10 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x42e82]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x39882: v39882(0x42e82) = CONST 
    0x398a2: JUMPI v39882(0x42e82), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x43882]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x3a282: v3a282(0x43882) = CONST 
    0x3a2a2: JUMPI v3a282(0x43882), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x44282]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x3ac82: v3ac82(0x44282) = CONST 
    0x3aca2: JUMPI v3ac82(0x44282), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x44c82]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x3b682: v3b682(0x44c82) = CONST 
    0x3b6a2: JUMPI v3b682(0x44c82), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x45682]
    =================================
    0x58: v58(0x2194f3a2) = CONST 
    0x5d: v5d = EQ v58(0x2194f3a2), v35
    0x3c082: v3c082(0x45682) = CONST 
    0x3c0a2: JUMPI v3c082(0x45682), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x46082]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x3ca82: v3ca82(0x46082) = CONST 
    0x3caa2: JUMPI v3ca82(0x46082), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x46a82]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x3d482: v3d482(0x46a82) = CONST 
    0x3d4a2: JUMPI v3d482(0x46a82), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x47482]
    =================================
    0x79: v79(0x54fd4d50) = CONST 
    0x7e: v7e = EQ v79(0x54fd4d50), v35
    0x3de82: v3de82(0x47482) = CONST 
    0x3dea2: JUMPI v3de82(0x47482), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x47e82]
    =================================
    0x84: v84(0x65f2bc2e) = CONST 
    0x89: v89 = EQ v84(0x65f2bc2e), v35
    0x3e882: v3e882(0x47e82) = CONST 
    0x3e8a2: JUMPI v3e882(0x47e82), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x48882]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x3f282: v3f282(0x48882) = CONST 
    0x3f2a2: JUMPI v3f282(0x48882), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x49282]
    =================================
    0x9a: v9a(0x933ba413) = CONST 
    0x9f: v9f = EQ v9a(0x933ba413), v35
    0x3fc82: v3fc82(0x49282) = CONST 
    0x3fca2: JUMPI v3fc82(0x49282), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x49c82]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x40682: v40682(0x49c82) = CONST 
    0x406a2: JUMPI v40682(0x49c82), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x4a682]
    =================================
    0xb0: vb0(0xa9059cbb) = CONST 
    0xb5: vb5 = EQ vb0(0xa9059cbb), v35
    0x41082: v41082(0x4a682) = CONST 
    0x410a2: JUMPI v41082(0x4a682), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x4b082]
    =================================
    0xbb: vbb(0xcae9ca51) = CONST 
    0xc0: vc0 = EQ vbb(0xcae9ca51), v35
    0x41a82: v41a82(0x4b082) = CONST 
    0x41aa2: JUMPI v41a82(0x4b082), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0x42e82, 0x4ba82]
    =================================
    0xc6: vc6(0xdd62ed3e) = CONST 
    0xcb: vcb = EQ vc6(0xdd62ed3e), v35
    0x42482: v42482(0x4ba82) = CONST 
    0x424a2: JUMPI v42482(0x4ba82), vcb

    Begin block 0x42e82
    prev=[0x0, 0xc5], succ=[]
    =================================
    0x42ea2: v42ea2(0xd0) = CONST 
    0x42ec2: CALLPRIVATE v42ea2(0xd0)

    Begin block 0x4ba82
    prev=[0xc5], succ=[]
    =================================
    0x4baa2: v4baa2(0x878) = CONST 
    0x4bac2: CALLPRIVATE v4baa2(0x878)

    Begin block 0x4b082
    prev=[0xba], succ=[]
    =================================
    0x4b0a2: v4b0a2(0x7cf) = CONST 
    0x4b0c2: CALLPRIVATE v4b0a2(0x7cf)

    Begin block 0x4a682
    prev=[0xaf], succ=[]
    =================================
    0x4a6a2: v4a6a2(0x76c) = CONST 
    0x4a6c2: CALLPRIVATE v4a6a2(0x76c)

    Begin block 0x49c82
    prev=[0xa4], succ=[]
    =================================
    0x49ca2: v49ca2(0x6de) = CONST 
    0x49cc2: CALLPRIVATE v49ca2(0x6de)

    Begin block 0x49282
    prev=[0x99], succ=[]
    =================================
    0x492a2: v492a2(0x6b5) = CONST 
    0x492c2: CALLPRIVATE v492a2(0x6b5)

    Begin block 0x48882
    prev=[0x8e], succ=[]
    =================================
    0x488a2: v488a2(0x660) = CONST 
    0x488c2: CALLPRIVATE v488a2(0x660)

    Begin block 0x47e82
    prev=[0x83], succ=[]
    =================================
    0x47ea2: v47ea2(0x637) = CONST 
    0x47ec2: CALLPRIVATE v47ea2(0x637)

    Begin block 0x47482
    prev=[0x78], succ=[]
    =================================
    0x474a2: v474a2(0x5a9) = CONST 
    0x474c2: CALLPRIVATE v474a2(0x5a9)

    Begin block 0x46a82
    prev=[0x6d], succ=[]
    =================================
    0x46aa2: v46aa2(0x57a) = CONST 
    0x46ac2: CALLPRIVATE v46aa2(0x57a)

    Begin block 0x46082
    prev=[0x62], succ=[]
    =================================
    0x460a2: v460a2(0x4f7) = CONST 
    0x460c2: CALLPRIVATE v460a2(0x4f7)

    Begin block 0x45682
    prev=[0x57], succ=[]
    =================================
    0x456a2: v456a2(0x4a2) = CONST 
    0x456c2: CALLPRIVATE v456a2(0x4a2)

    Begin block 0x44c82
    prev=[0x4c], succ=[]
    =================================
    0x44ca2: v44ca2(0x479) = CONST 
    0x44cc2: CALLPRIVATE v44ca2(0x479)

    Begin block 0x44282
    prev=[0x41], succ=[]
    =================================
    0x442a2: v442a2(0x416) = CONST 
    0x442c2: CALLPRIVATE v442a2(0x416)

    Begin block 0x43882
    prev=[0xd], succ=[]
    =================================
    0x438a2: v438a2(0x388) = CONST 
    0x438c2: CALLPRIVATE v438a2(0x388)

}

function name()() public {
    Begin block 0x388
    prev=[], succ=[0x38f, 0x393]
    =================================
    0x389: v389 = CALLVALUE 
    0x38a: v38a = ISZERO v389
    0x38b: v38b(0x393) = CONST 
    0x38e: JUMPI v38b(0x393), v38a

    Begin block 0x38f
    prev=[0x388], succ=[]
    =================================
    0x38f: v38f(0x0) = CONST 
    0x392: REVERT v38f(0x0), v38f(0x0)

    Begin block 0x393
    prev=[0x388], succ=[0x39b]
    =================================
    0x394: v394(0x39b) = CONST 
    0x397: v397(0x8ed) = CONST 
    0x39a: v39a_0, v39a_1 = CALLPRIVATE v397(0x8ed), v394(0x39b)

    Begin block 0x39b
    prev=[0x393], succ=[0x3c0]
    =================================
    0x39c: v39c(0x40) = CONST 
    0x39e: v39e = MLOAD v39c(0x40)
    0x3a1: v3a1(0x20) = CONST 
    0x3a3: v3a3 = ADD v3a1(0x20), v39e
    0x3a6: v3a6 = SUB v3a3, v39e
    0x3a8: MSTORE v39e, v3a6
    0x3ac: v3ac = MLOAD v39a_0
    0x3ae: MSTORE v3a3, v3ac
    0x3af: v3af(0x20) = CONST 
    0x3b1: v3b1 = ADD v3af(0x20), v3a3
    0x3b5: v3b5 = MLOAD v39a_0
    0x3b7: v3b7(0x20) = CONST 
    0x3b9: v3b9 = ADD v3b7(0x20), v39a_0
    0x3be: v3be(0x0) = CONST 
    0x30fe: v30fe(0x3c0) = CONST 
    0x311e: JUMP v30fe(0x3c0)

    Begin block 0x3c0
    prev=[0x39b, 0x3c9], succ=[0x3c9, 0x3db]
    =================================
    0x3c0_0x0: v3c0_0 = PHI v3be(0x0), v3d4
    0x3c3: v3c3 = LT v3c0_0, v3b5
    0x3c4: v3c4 = ISZERO v3c3
    0x3c5: v3c5(0x3db) = CONST 
    0x3c8: JUMPI v3c5(0x3db), v3c4

    Begin block 0x3c9
    prev=[0x3c0], succ=[0x3c0]
    =================================
    0x3c9_0x0: v3c9_0 = PHI v3be(0x0), v3d4
    0x3cb: v3cb = ADD v3b9, v3c9_0
    0x3cc: v3cc = MLOAD v3cb
    0x3cf: v3cf = ADD v3b1, v3c9_0
    0x3d0: MSTORE v3cf, v3cc
    0x3d1: v3d1(0x20) = CONST 
    0x3d4: v3d4 = ADD v3c9_0, v3d1(0x20)
    0x3d7: v3d7(0x3c0) = CONST 
    0x3da: JUMP v3d7(0x3c0)

    Begin block 0x3db
    prev=[0x3c0], succ=[0x3ef, 0x408]
    =================================
    0x3e4: v3e4 = ADD v3b5, v3b1
    0x3e6: v3e6(0x1f) = CONST 
    0x3e8: v3e8 = AND v3e6(0x1f), v3b5
    0x3ea: v3ea = ISZERO v3e8
    0x3eb: v3eb(0x408) = CONST 
    0x3ee: JUMPI v3eb(0x408), v3ea

    Begin block 0x3ef
    prev=[0x3db], succ=[0x408]
    =================================
    0x3f1: v3f1 = SUB v3e4, v3e8
    0x3f3: v3f3 = MLOAD v3f1
    0x3f4: v3f4(0x1) = CONST 
    0x3f7: v3f7(0x20) = CONST 
    0x3f9: v3f9 = SUB v3f7(0x20), v3e8
    0x3fa: v3fa(0x100) = CONST 
    0x3fd: v3fd = EXP v3fa(0x100), v3f9
    0x3fe: v3fe = SUB v3fd, v3f4(0x1)
    0x3ff: v3ff = NOT v3fe
    0x400: v400 = AND v3ff, v3f3
    0x402: MSTORE v3f1, v400
    0x403: v403(0x20) = CONST 
    0x405: v405 = ADD v403(0x20), v3f1
    0x3afe: v3afe(0x408) = CONST 
    0x3b1e: JUMP v3afe(0x408)

    Begin block 0x408
    prev=[0x3db, 0x3ef], succ=[]
    =================================
    0x408_0x1: v408_1 = PHI v3e4, v405
    0x40e: v40e(0x40) = CONST 
    0x410: v410 = MLOAD v40e(0x40)
    0x413: v413 = SUB v408_1, v410
    0x415: RETURN v410, v413

}

function approve(address,uint256)() public {
    Begin block 0x416
    prev=[], succ=[0x41d, 0x421]
    =================================
    0x417: v417 = CALLVALUE 
    0x418: v418 = ISZERO v417
    0x419: v419(0x421) = CONST 
    0x41c: JUMPI v419(0x421), v418

    Begin block 0x41d
    prev=[0x416], succ=[]
    =================================
    0x41d: v41d(0x0) = CONST 
    0x420: REVERT v41d(0x0), v41d(0x0)

    Begin block 0x421
    prev=[0x416], succ=[0x98b]
    =================================
    0x422: v422(0x45f) = CONST 
    0x425: v425(0x4) = CONST 
    0x428: v428 = CALLDATASIZE 
    0x429: v429 = SUB v428, v425(0x4)
    0x42b: v42b = ADD v425(0x4), v429
    0x42f: v42f = CALLDATALOAD v425(0x4)
    0x430: v430(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x445: v445 = AND v430(0xffffffffffffffffffffffffffffffffffffffff), v42f
    0x447: v447(0x20) = CONST 
    0x449: v449(0x24) = ADD v447(0x20), v425(0x4)
    0x44f: v44f = CALLDATALOAD v449(0x24)
    0x451: v451(0x20) = CONST 
    0x453: v453(0x44) = ADD v451(0x20), v449(0x24)
    0x45b: v45b(0x98b) = CONST 
    0x45e: JUMP v45b(0x98b)

    Begin block 0x98b
    prev=[0x421], succ=[0x45f]
    =================================
    0x98c: v98c(0x0) = CONST 
    0x98f: v98f(0x1) = CONST 
    0x991: v991(0x0) = CONST 
    0x993: v993 = CALLER 
    0x994: v994(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a9: v9a9 = AND v994(0xffffffffffffffffffffffffffffffffffffffff), v993
    0x9aa: v9aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9bf: v9bf = AND v9aa(0xffffffffffffffffffffffffffffffffffffffff), v9a9
    0x9c1: MSTORE v991(0x0), v9bf
    0x9c2: v9c2(0x20) = CONST 
    0x9c4: v9c4(0x20) = ADD v9c2(0x20), v991(0x0)
    0x9c7: MSTORE v9c4(0x20), v98f(0x1)
    0x9c8: v9c8(0x20) = CONST 
    0x9ca: v9ca(0x40) = ADD v9c8(0x20), v9c4(0x20)
    0x9cb: v9cb(0x0) = CONST 
    0x9cd: v9cd = SHA3 v9cb(0x0), v9ca(0x40)
    0x9ce: v9ce(0x0) = CONST 
    0x9d1: v9d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e6: v9e6 = AND v9d1(0xffffffffffffffffffffffffffffffffffffffff), v445
    0x9e7: v9e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fc: v9fc = AND v9e7(0xffffffffffffffffffffffffffffffffffffffff), v9e6
    0x9fe: MSTORE v9ce(0x0), v9fc
    0x9ff: v9ff(0x20) = CONST 
    0xa01: va01(0x20) = ADD v9ff(0x20), v9ce(0x0)
    0xa04: MSTORE va01(0x20), v9cd
    0xa05: va05(0x20) = CONST 
    0xa07: va07(0x40) = ADD va05(0x20), va01(0x20)
    0xa08: va08(0x0) = CONST 
    0xa0a: va0a = SHA3 va08(0x0), va07(0x40)
    0xa0d: SSTORE va0a, v44f
    0xa10: va10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa25: va25 = AND va10(0xffffffffffffffffffffffffffffffffffffffff), v445
    0xa26: va26 = CALLER 
    0xa27: va27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3c: va3c = AND va27(0xffffffffffffffffffffffffffffffffffffffff), va26
    0xa3d: va3d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa5f: va5f(0x40) = CONST 
    0xa61: va61 = MLOAD va5f(0x40)
    0xa65: MSTORE va61, v44f
    0xa66: va66(0x20) = CONST 
    0xa68: va68 = ADD va66(0x20), va61
    0xa6c: va6c(0x40) = CONST 
    0xa6e: va6e = MLOAD va6c(0x40)
    0xa71: va71 = SUB va68, va6e
    0xa73: LOG3 va6e, va71, va3d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va3c, va25
    0xa74: va74(0x1) = CONST 
    0xa7c: JUMP v422(0x45f)

    Begin block 0x45f
    prev=[0x98b], succ=[]
    =================================
    0x460: v460(0x40) = CONST 
    0x462: v462 = MLOAD v460(0x40)
    0x465: v465 = ISZERO va74(0x1)
    0x466: v466 = ISZERO v465
    0x467: v467 = ISZERO v466
    0x468: v468 = ISZERO v467
    0x46a: MSTORE v462, v468
    0x46b: v46b(0x20) = CONST 
    0x46d: v46d = ADD v46b(0x20), v462
    0x471: v471(0x40) = CONST 
    0x473: v473 = MLOAD v471(0x40)
    0x476: v476 = SUB v46d, v473
    0x478: RETURN v473, v476

}

function totalSupply()() public {
    Begin block 0x479
    prev=[], succ=[0x480, 0x484]
    =================================
    0x47a: v47a = CALLVALUE 
    0x47b: v47b = ISZERO v47a
    0x47c: v47c(0x484) = CONST 
    0x47f: JUMPI v47c(0x484), v47b

    Begin block 0x480
    prev=[0x479], succ=[]
    =================================
    0x480: v480(0x0) = CONST 
    0x483: REVERT v480(0x0), v480(0x0)

    Begin block 0x484
    prev=[0x479], succ=[0xa7d]
    =================================
    0x485: v485(0x48c) = CONST 
    0x488: v488(0xa7d) = CONST 
    0x48b: JUMP v488(0xa7d)

    Begin block 0xa7d
    prev=[0x484], succ=[0x48c]
    =================================
    0xa7e: va7e(0x2) = CONST 
    0xa80: va80 = SLOAD va7e(0x2)
    0xa82: JUMP v485(0x48c)

    Begin block 0x48c
    prev=[0xa7d], succ=[]
    =================================
    0x48d: v48d(0x40) = CONST 
    0x48f: v48f = MLOAD v48d(0x40)
    0x493: MSTORE v48f, va80
    0x494: v494(0x20) = CONST 
    0x496: v496 = ADD v494(0x20), v48f
    0x49a: v49a(0x40) = CONST 
    0x49c: v49c = MLOAD v49a(0x40)
    0x49f: v49f = SUB v496, v49c
    0x4a1: RETURN v49c, v49f

}

function fundsWallet()() public {
    Begin block 0x4a2
    prev=[], succ=[0x4a9, 0x4ad]
    =================================
    0x4a3: v4a3 = CALLVALUE 
    0x4a4: v4a4 = ISZERO v4a3
    0x4a5: v4a5(0x4ad) = CONST 
    0x4a8: JUMPI v4a5(0x4ad), v4a4

    Begin block 0x4a9
    prev=[0x4a2], succ=[]
    =================================
    0x4a9: v4a9(0x0) = CONST 
    0x4ac: REVERT v4a9(0x0), v4a9(0x0)

    Begin block 0x4ad
    prev=[0x4a2], succ=[0xa83]
    =================================
    0x4ae: v4ae(0x4b5) = CONST 
    0x4b1: v4b1(0xa83) = CONST 
    0x4b4: JUMP v4b1(0xa83)

    Begin block 0xa83
    prev=[0x4ad], succ=[0x4b5]
    =================================
    0xa84: va84(0x9) = CONST 
    0xa86: va86(0x0) = CONST 
    0xa89: va89 = SLOAD va84(0x9)
    0xa8b: va8b(0x100) = CONST 
    0xa8e: va8e(0x1) = EXP va8b(0x100), va86(0x0)
    0xa90: va90 = DIV va89, va8e(0x1)
    0xa91: va91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa6: vaa6 = AND va91(0xffffffffffffffffffffffffffffffffffffffff), va90
    0xaa8: JUMP v4ae(0x4b5)

    Begin block 0x4b5
    prev=[0xa83], succ=[]
    =================================
    0x4b6: v4b6(0x40) = CONST 
    0x4b8: v4b8 = MLOAD v4b6(0x40)
    0x4bb: v4bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d0: v4d0 = AND v4bb(0xffffffffffffffffffffffffffffffffffffffff), vaa6
    0x4d1: v4d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e6: v4e6 = AND v4d1(0xffffffffffffffffffffffffffffffffffffffff), v4d0
    0x4e8: MSTORE v4b8, v4e6
    0x4e9: v4e9(0x20) = CONST 
    0x4eb: v4eb = ADD v4e9(0x20), v4b8
    0x4ef: v4ef(0x40) = CONST 
    0x4f1: v4f1 = MLOAD v4ef(0x40)
    0x4f4: v4f4 = SUB v4eb, v4f1
    0x4f6: RETURN v4f1, v4f4

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x4f7
    prev=[], succ=[0x4fe, 0x502]
    =================================
    0x4f8: v4f8 = CALLVALUE 
    0x4f9: v4f9 = ISZERO v4f8
    0x4fa: v4fa(0x502) = CONST 
    0x4fd: JUMPI v4fa(0x502), v4f9

    Begin block 0x4fe
    prev=[0x4f7], succ=[]
    =================================
    0x4fe: v4fe(0x0) = CONST 
    0x501: REVERT v4fe(0x0), v4fe(0x0)

    Begin block 0x502
    prev=[0x4f7], succ=[0x560]
    =================================
    0x503: v503(0x560) = CONST 
    0x506: v506(0x4) = CONST 
    0x509: v509 = CALLDATASIZE 
    0x50a: v50a = SUB v509, v506(0x4)
    0x50c: v50c = ADD v506(0x4), v50a
    0x510: v510 = CALLDATALOAD v506(0x4)
    0x511: v511(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x526: v526 = AND v511(0xffffffffffffffffffffffffffffffffffffffff), v510
    0x528: v528(0x20) = CONST 
    0x52a: v52a(0x24) = ADD v528(0x20), v506(0x4)
    0x530: v530 = CALLDATALOAD v52a(0x24)
    0x531: v531(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x546: v546 = AND v531(0xffffffffffffffffffffffffffffffffffffffff), v530
    0x548: v548(0x20) = CONST 
    0x54a: v54a(0x44) = ADD v548(0x20), v52a(0x24)
    0x550: v550 = CALLDATALOAD v54a(0x44)
    0x552: v552(0x20) = CONST 
    0x554: v554(0x64) = ADD v552(0x20), v54a(0x44)
    0x55c: v55c(0xaa9) = CONST 
    0x55f: v55f_0 = CALLPRIVATE v55c(0xaa9), v550, v546, v526, v503(0x560)

    Begin block 0x560
    prev=[0x502], succ=[]
    =================================
    0x561: v561(0x40) = CONST 
    0x563: v563 = MLOAD v561(0x40)
    0x566: v566 = ISZERO v55f_0
    0x567: v567 = ISZERO v566
    0x568: v568 = ISZERO v567
    0x569: v569 = ISZERO v568
    0x56b: MSTORE v563, v569
    0x56c: v56c(0x20) = CONST 
    0x56e: v56e = ADD v56c(0x20), v563
    0x572: v572(0x40) = CONST 
    0x574: v574 = MLOAD v572(0x40)
    0x577: v577 = SUB v56e, v574
    0x579: RETURN v574, v577

}

function decimals()() public {
    Begin block 0x57a
    prev=[], succ=[0x581, 0x585]
    =================================
    0x57b: v57b = CALLVALUE 
    0x57c: v57c = ISZERO v57b
    0x57d: v57d(0x585) = CONST 
    0x580: JUMPI v57d(0x585), v57c

    Begin block 0x581
    prev=[0x57a], succ=[]
    =================================
    0x581: v581(0x0) = CONST 
    0x584: REVERT v581(0x0), v581(0x0)

    Begin block 0x585
    prev=[0x57a], succ=[0xd22]
    =================================
    0x586: v586(0x58d) = CONST 
    0x589: v589(0xd22) = CONST 
    0x58c: JUMP v589(0xd22)

    Begin block 0xd22
    prev=[0x585], succ=[0x58d]
    =================================
    0xd23: vd23(0x4) = CONST 
    0xd25: vd25(0x0) = CONST 
    0xd28: vd28 = SLOAD vd23(0x4)
    0xd2a: vd2a(0x100) = CONST 
    0xd2d: vd2d(0x1) = EXP vd2a(0x100), vd25(0x0)
    0xd2f: vd2f = DIV vd28, vd2d(0x1)
    0xd30: vd30(0xff) = CONST 
    0xd32: vd32 = AND vd30(0xff), vd2f
    0xd34: JUMP v586(0x58d)

    Begin block 0x58d
    prev=[0xd22], succ=[]
    =================================
    0x58e: v58e(0x40) = CONST 
    0x590: v590 = MLOAD v58e(0x40)
    0x593: v593(0xff) = CONST 
    0x595: v595 = AND v593(0xff), vd32
    0x596: v596(0xff) = CONST 
    0x598: v598 = AND v596(0xff), v595
    0x59a: MSTORE v590, v598
    0x59b: v59b(0x20) = CONST 
    0x59d: v59d = ADD v59b(0x20), v590
    0x5a1: v5a1(0x40) = CONST 
    0x5a3: v5a3 = MLOAD v5a1(0x40)
    0x5a6: v5a6 = SUB v59d, v5a3
    0x5a8: RETURN v5a3, v5a6

}

function version()() public {
    Begin block 0x5a9
    prev=[], succ=[0x5b0, 0x5b4]
    =================================
    0x5aa: v5aa = CALLVALUE 
    0x5ab: v5ab = ISZERO v5aa
    0x5ac: v5ac(0x5b4) = CONST 
    0x5af: JUMPI v5ac(0x5b4), v5ab

    Begin block 0x5b0
    prev=[0x5a9], succ=[]
    =================================
    0x5b0: v5b0(0x0) = CONST 
    0x5b3: REVERT v5b0(0x0), v5b0(0x0)

    Begin block 0x5b4
    prev=[0x5a9], succ=[0x5bc]
    =================================
    0x5b5: v5b5(0x5bc) = CONST 
    0x5b8: v5b8(0xd35) = CONST 
    0x5bb: v5bb_0, v5bb_1 = CALLPRIVATE v5b8(0xd35), v5b5(0x5bc)

    Begin block 0x5bc
    prev=[0x5b4], succ=[0x5e1]
    =================================
    0x5bd: v5bd(0x40) = CONST 
    0x5bf: v5bf = MLOAD v5bd(0x40)
    0x5c2: v5c2(0x20) = CONST 
    0x5c4: v5c4 = ADD v5c2(0x20), v5bf
    0x5c7: v5c7 = SUB v5c4, v5bf
    0x5c9: MSTORE v5bf, v5c7
    0x5cd: v5cd = MLOAD v5bb_0
    0x5cf: MSTORE v5c4, v5cd
    0x5d0: v5d0(0x20) = CONST 
    0x5d2: v5d2 = ADD v5d0(0x20), v5c4
    0x5d6: v5d6 = MLOAD v5bb_0
    0x5d8: v5d8(0x20) = CONST 
    0x5da: v5da = ADD v5d8(0x20), v5bb_0
    0x5df: v5df(0x0) = CONST 
    0x44fe: v44fe(0x5e1) = CONST 
    0x451e: JUMP v44fe(0x5e1)

    Begin block 0x5e1
    prev=[0x5bc, 0x5ea], succ=[0x5ea, 0x5fc]
    =================================
    0x5e1_0x0: v5e1_0 = PHI v5df(0x0), v5f5
    0x5e4: v5e4 = LT v5e1_0, v5d6
    0x5e5: v5e5 = ISZERO v5e4
    0x5e6: v5e6(0x5fc) = CONST 
    0x5e9: JUMPI v5e6(0x5fc), v5e5

    Begin block 0x5ea
    prev=[0x5e1], succ=[0x5e1]
    =================================
    0x5ea_0x0: v5ea_0 = PHI v5df(0x0), v5f5
    0x5ec: v5ec = ADD v5da, v5ea_0
    0x5ed: v5ed = MLOAD v5ec
    0x5f0: v5f0 = ADD v5d2, v5ea_0
    0x5f1: MSTORE v5f0, v5ed
    0x5f2: v5f2(0x20) = CONST 
    0x5f5: v5f5 = ADD v5ea_0, v5f2(0x20)
    0x5f8: v5f8(0x5e1) = CONST 
    0x5fb: JUMP v5f8(0x5e1)

    Begin block 0x5fc
    prev=[0x5e1], succ=[0x610, 0x629]
    =================================
    0x605: v605 = ADD v5d6, v5d2
    0x607: v607(0x1f) = CONST 
    0x609: v609 = AND v607(0x1f), v5d6
    0x60b: v60b = ISZERO v609
    0x60c: v60c(0x629) = CONST 
    0x60f: JUMPI v60c(0x629), v60b

    Begin block 0x610
    prev=[0x5fc], succ=[0x629]
    =================================
    0x612: v612 = SUB v605, v609
    0x614: v614 = MLOAD v612
    0x615: v615(0x1) = CONST 
    0x618: v618(0x20) = CONST 
    0x61a: v61a = SUB v618(0x20), v609
    0x61b: v61b(0x100) = CONST 
    0x61e: v61e = EXP v61b(0x100), v61a
    0x61f: v61f = SUB v61e, v615(0x1)
    0x620: v620 = NOT v61f
    0x621: v621 = AND v620, v614
    0x623: MSTORE v612, v621
    0x624: v624(0x20) = CONST 
    0x626: v626 = ADD v624(0x20), v612
    0x4efe: v4efe(0x629) = CONST 
    0x4f1e: JUMP v4efe(0x629)

    Begin block 0x629
    prev=[0x5fc, 0x610], succ=[]
    =================================
    0x629_0x1: v629_1 = PHI v605, v626
    0x62f: v62f(0x40) = CONST 
    0x631: v631 = MLOAD v62f(0x40)
    0x634: v634 = SUB v629_1, v631
    0x636: RETURN v631, v634

}

function unitsOneEthCanBuy()() public {
    Begin block 0x637
    prev=[], succ=[0x63e, 0x642]
    =================================
    0x638: v638 = CALLVALUE 
    0x639: v639 = ISZERO v638
    0x63a: v63a(0x642) = CONST 
    0x63d: JUMPI v63a(0x642), v639

    Begin block 0x63e
    prev=[0x637], succ=[]
    =================================
    0x63e: v63e(0x0) = CONST 
    0x641: REVERT v63e(0x0), v63e(0x0)

    Begin block 0x642
    prev=[0x637], succ=[0xdd3]
    =================================
    0x643: v643(0x64a) = CONST 
    0x646: v646(0xdd3) = CONST 
    0x649: JUMP v646(0xdd3)

    Begin block 0xdd3
    prev=[0x642], succ=[0x64a]
    =================================
    0xdd4: vdd4(0x7) = CONST 
    0xdd6: vdd6 = SLOAD vdd4(0x7)
    0xdd8: JUMP v643(0x64a)

    Begin block 0x64a
    prev=[0xdd3], succ=[]
    =================================
    0x64b: v64b(0x40) = CONST 
    0x64d: v64d = MLOAD v64b(0x40)
    0x651: MSTORE v64d, vdd6
    0x652: v652(0x20) = CONST 
    0x654: v654 = ADD v652(0x20), v64d
    0x658: v658(0x40) = CONST 
    0x65a: v65a = MLOAD v658(0x40)
    0x65d: v65d = SUB v654, v65a
    0x65f: RETURN v65a, v65d

}

function balanceOf(address)() public {
    Begin block 0x660
    prev=[], succ=[0x667, 0x66b]
    =================================
    0x661: v661 = CALLVALUE 
    0x662: v662 = ISZERO v661
    0x663: v663(0x66b) = CONST 
    0x666: JUMPI v663(0x66b), v662

    Begin block 0x667
    prev=[0x660], succ=[]
    =================================
    0x667: v667(0x0) = CONST 
    0x66a: REVERT v667(0x0), v667(0x0)

    Begin block 0x66b
    prev=[0x660], succ=[0xdd9]
    =================================
    0x66c: v66c(0x69f) = CONST 
    0x66f: v66f(0x4) = CONST 
    0x672: v672 = CALLDATASIZE 
    0x673: v673 = SUB v672, v66f(0x4)
    0x675: v675 = ADD v66f(0x4), v673
    0x679: v679 = CALLDATALOAD v66f(0x4)
    0x67a: v67a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68f: v68f = AND v67a(0xffffffffffffffffffffffffffffffffffffffff), v679
    0x691: v691(0x20) = CONST 
    0x693: v693(0x24) = ADD v691(0x20), v66f(0x4)
    0x69b: v69b(0xdd9) = CONST 
    0x69e: JUMP v69b(0xdd9)

    Begin block 0xdd9
    prev=[0x66b], succ=[0x69f]
    =================================
    0xdda: vdda(0x0) = CONST 
    0xddd: vddd(0x0) = CONST 
    0xde0: vde0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf5: vdf5 = AND vde0(0xffffffffffffffffffffffffffffffffffffffff), v68f
    0xdf6: vdf6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0b: ve0b = AND vdf6(0xffffffffffffffffffffffffffffffffffffffff), vdf5
    0xe0d: MSTORE vddd(0x0), ve0b
    0xe0e: ve0e(0x20) = CONST 
    0xe10: ve10(0x20) = ADD ve0e(0x20), vddd(0x0)
    0xe13: MSTORE ve10(0x20), vdda(0x0)
    0xe14: ve14(0x20) = CONST 
    0xe16: ve16(0x40) = ADD ve14(0x20), ve10(0x20)
    0xe17: ve17(0x0) = CONST 
    0xe19: ve19 = SHA3 ve17(0x0), ve16(0x40)
    0xe1a: ve1a = SLOAD ve19
    0xe20: JUMP v66c(0x69f)

    Begin block 0x69f
    prev=[0xdd9], succ=[]
    =================================
    0x6a0: v6a0(0x40) = CONST 
    0x6a2: v6a2 = MLOAD v6a0(0x40)
    0x6a6: MSTORE v6a2, ve1a
    0x6a7: v6a7(0x20) = CONST 
    0x6a9: v6a9 = ADD v6a7(0x20), v6a2
    0x6ad: v6ad(0x40) = CONST 
    0x6af: v6af = MLOAD v6ad(0x40)
    0x6b2: v6b2 = SUB v6a9, v6af
    0x6b4: RETURN v6af, v6b2

}

function totalEthInWei()() public {
    Begin block 0x6b5
    prev=[], succ=[0x6bc, 0x6c0]
    =================================
    0x6b6: v6b6 = CALLVALUE 
    0x6b7: v6b7 = ISZERO v6b6
    0x6b8: v6b8(0x6c0) = CONST 
    0x6bb: JUMPI v6b8(0x6c0), v6b7

    Begin block 0x6bc
    prev=[0x6b5], succ=[]
    =================================
    0x6bc: v6bc(0x0) = CONST 
    0x6bf: REVERT v6bc(0x0), v6bc(0x0)

    Begin block 0x6c0
    prev=[0x6b5], succ=[0xe21]
    =================================
    0x6c1: v6c1(0x6c8) = CONST 
    0x6c4: v6c4(0xe21) = CONST 
    0x6c7: JUMP v6c4(0xe21)

    Begin block 0xe21
    prev=[0x6c0], succ=[0x6c8]
    =================================
    0xe22: ve22(0x8) = CONST 
    0xe24: ve24 = SLOAD ve22(0x8)
    0xe26: JUMP v6c1(0x6c8)

    Begin block 0x6c8
    prev=[0xe21], succ=[]
    =================================
    0x6c9: v6c9(0x40) = CONST 
    0x6cb: v6cb = MLOAD v6c9(0x40)
    0x6cf: MSTORE v6cb, ve24
    0x6d0: v6d0(0x20) = CONST 
    0x6d2: v6d2 = ADD v6d0(0x20), v6cb
    0x6d6: v6d6(0x40) = CONST 
    0x6d8: v6d8 = MLOAD v6d6(0x40)
    0x6db: v6db = SUB v6d2, v6d8
    0x6dd: RETURN v6d8, v6db

}

function symbol()() public {
    Begin block 0x6de
    prev=[], succ=[0x6e5, 0x6e9]
    =================================
    0x6df: v6df = CALLVALUE 
    0x6e0: v6e0 = ISZERO v6df
    0x6e1: v6e1(0x6e9) = CONST 
    0x6e4: JUMPI v6e1(0x6e9), v6e0

    Begin block 0x6e5
    prev=[0x6de], succ=[]
    =================================
    0x6e5: v6e5(0x0) = CONST 
    0x6e8: REVERT v6e5(0x0), v6e5(0x0)

    Begin block 0x6e9
    prev=[0x6de], succ=[0x6f1]
    =================================
    0x6ea: v6ea(0x6f1) = CONST 
    0x6ed: v6ed(0xe27) = CONST 
    0x6f0: v6f0_0, v6f0_1 = CALLPRIVATE v6ed(0xe27), v6ea(0x6f1)

    Begin block 0x6f1
    prev=[0x6e9], succ=[0x716]
    =================================
    0x6f2: v6f2(0x40) = CONST 
    0x6f4: v6f4 = MLOAD v6f2(0x40)
    0x6f7: v6f7(0x20) = CONST 
    0x6f9: v6f9 = ADD v6f7(0x20), v6f4
    0x6fc: v6fc = SUB v6f9, v6f4
    0x6fe: MSTORE v6f4, v6fc
    0x702: v702 = MLOAD v6f0_0
    0x704: MSTORE v6f9, v702
    0x705: v705(0x20) = CONST 
    0x707: v707 = ADD v705(0x20), v6f9
    0x70b: v70b = MLOAD v6f0_0
    0x70d: v70d(0x20) = CONST 
    0x70f: v70f = ADD v70d(0x20), v6f0_0
    0x714: v714(0x0) = CONST 
    0x58fe: v58fe(0x716) = CONST 
    0x591e: JUMP v58fe(0x716)

    Begin block 0x716
    prev=[0x6f1, 0x71f], succ=[0x71f, 0x731]
    =================================
    0x716_0x0: v716_0 = PHI v714(0x0), v72a
    0x719: v719 = LT v716_0, v70b
    0x71a: v71a = ISZERO v719
    0x71b: v71b(0x731) = CONST 
    0x71e: JUMPI v71b(0x731), v71a

    Begin block 0x71f
    prev=[0x716], succ=[0x716]
    =================================
    0x71f_0x0: v71f_0 = PHI v714(0x0), v72a
    0x721: v721 = ADD v70f, v71f_0
    0x722: v722 = MLOAD v721
    0x725: v725 = ADD v707, v71f_0
    0x726: MSTORE v725, v722
    0x727: v727(0x20) = CONST 
    0x72a: v72a = ADD v71f_0, v727(0x20)
    0x72d: v72d(0x716) = CONST 
    0x730: JUMP v72d(0x716)

    Begin block 0x731
    prev=[0x716], succ=[0x745, 0x75e]
    =================================
    0x73a: v73a = ADD v70b, v707
    0x73c: v73c(0x1f) = CONST 
    0x73e: v73e = AND v73c(0x1f), v70b
    0x740: v740 = ISZERO v73e
    0x741: v741(0x75e) = CONST 
    0x744: JUMPI v741(0x75e), v740

    Begin block 0x745
    prev=[0x731], succ=[0x75e]
    =================================
    0x747: v747 = SUB v73a, v73e
    0x749: v749 = MLOAD v747
    0x74a: v74a(0x1) = CONST 
    0x74d: v74d(0x20) = CONST 
    0x74f: v74f = SUB v74d(0x20), v73e
    0x750: v750(0x100) = CONST 
    0x753: v753 = EXP v750(0x100), v74f
    0x754: v754 = SUB v753, v74a(0x1)
    0x755: v755 = NOT v754
    0x756: v756 = AND v755, v749
    0x758: MSTORE v747, v756
    0x759: v759(0x20) = CONST 
    0x75b: v75b = ADD v759(0x20), v747
    0x62fe: v62fe(0x75e) = CONST 
    0x631e: JUMP v62fe(0x75e)

    Begin block 0x75e
    prev=[0x731, 0x745], succ=[]
    =================================
    0x75e_0x1: v75e_1 = PHI v73a, v75b
    0x764: v764(0x40) = CONST 
    0x766: v766 = MLOAD v764(0x40)
    0x769: v769 = SUB v75e_1, v766
    0x76b: RETURN v766, v769

}

function transfer(address,uint256)() public {
    Begin block 0x76c
    prev=[], succ=[0x773, 0x777]
    =================================
    0x76d: v76d = CALLVALUE 
    0x76e: v76e = ISZERO v76d
    0x76f: v76f(0x777) = CONST 
    0x772: JUMPI v76f(0x777), v76e

    Begin block 0x773
    prev=[0x76c], succ=[]
    =================================
    0x773: v773(0x0) = CONST 
    0x776: REVERT v773(0x0), v773(0x0)

    Begin block 0x777
    prev=[0x76c], succ=[0x7b5]
    =================================
    0x778: v778(0x7b5) = CONST 
    0x77b: v77b(0x4) = CONST 
    0x77e: v77e = CALLDATASIZE 
    0x77f: v77f = SUB v77e, v77b(0x4)
    0x781: v781 = ADD v77b(0x4), v77f
    0x785: v785 = CALLDATALOAD v77b(0x4)
    0x786: v786(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79b: v79b = AND v786(0xffffffffffffffffffffffffffffffffffffffff), v785
    0x79d: v79d(0x20) = CONST 
    0x79f: v79f(0x24) = ADD v79d(0x20), v77b(0x4)
    0x7a5: v7a5 = CALLDATALOAD v79f(0x24)
    0x7a7: v7a7(0x20) = CONST 
    0x7a9: v7a9(0x44) = ADD v7a7(0x20), v79f(0x24)
    0x7b1: v7b1(0xec5) = CONST 
    0x7b4: v7b4_0 = CALLPRIVATE v7b1(0xec5), v7a5, v79b, v778(0x7b5)

    Begin block 0x7b5
    prev=[0x777], succ=[]
    =================================
    0x7b6: v7b6(0x40) = CONST 
    0x7b8: v7b8 = MLOAD v7b6(0x40)
    0x7bb: v7bb = ISZERO v7b4_0
    0x7bc: v7bc = ISZERO v7bb
    0x7bd: v7bd = ISZERO v7bc
    0x7be: v7be = ISZERO v7bd
    0x7c0: MSTORE v7b8, v7be
    0x7c1: v7c1(0x20) = CONST 
    0x7c3: v7c3 = ADD v7c1(0x20), v7b8
    0x7c7: v7c7(0x40) = CONST 
    0x7c9: v7c9 = MLOAD v7c7(0x40)
    0x7cc: v7cc = SUB v7c3, v7c9
    0x7ce: RETURN v7c9, v7cc

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x7cf
    prev=[], succ=[0x7d6, 0x7da]
    =================================
    0x7d0: v7d0 = CALLVALUE 
    0x7d1: v7d1 = ISZERO v7d0
    0x7d2: v7d2(0x7da) = CONST 
    0x7d5: JUMPI v7d2(0x7da), v7d1

    Begin block 0x7d6
    prev=[0x7cf], succ=[]
    =================================
    0x7d6: v7d6(0x0) = CONST 
    0x7d9: REVERT v7d6(0x0), v7d6(0x0)

    Begin block 0x7da
    prev=[0x7cf], succ=[0x102b]
    =================================
    0x7db: v7db(0x85e) = CONST 
    0x7de: v7de(0x4) = CONST 
    0x7e1: v7e1 = CALLDATASIZE 
    0x7e2: v7e2 = SUB v7e1, v7de(0x4)
    0x7e4: v7e4 = ADD v7de(0x4), v7e2
    0x7e8: v7e8 = CALLDATALOAD v7de(0x4)
    0x7e9: v7e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fe: v7fe = AND v7e9(0xffffffffffffffffffffffffffffffffffffffff), v7e8
    0x800: v800(0x20) = CONST 
    0x802: v802(0x24) = ADD v800(0x20), v7de(0x4)
    0x808: v808 = CALLDATALOAD v802(0x24)
    0x80a: v80a(0x20) = CONST 
    0x80c: v80c(0x44) = ADD v80a(0x20), v802(0x24)
    0x812: v812 = CALLDATALOAD v80c(0x44)
    0x814: v814(0x20) = CONST 
    0x816: v816(0x64) = ADD v814(0x20), v80c(0x44)
    0x819: v819 = ADD v7de(0x4), v812
    0x81b: v81b = CALLDATALOAD v819
    0x81d: v81d(0x20) = CONST 
    0x81f: v81f = ADD v81d(0x20), v819
    0x823: v823(0x1f) = CONST 
    0x825: v825 = ADD v823(0x1f), v81b
    0x826: v826(0x20) = CONST 
    0x82a: v82a = DIV v825, v826(0x20)
    0x82b: v82b = MUL v82a, v826(0x20)
    0x82c: v82c(0x20) = CONST 
    0x82e: v82e = ADD v82c(0x20), v82b
    0x82f: v82f(0x40) = CONST 
    0x831: v831 = MLOAD v82f(0x40)
    0x834: v834 = ADD v831, v82e
    0x835: v835(0x40) = CONST 
    0x837: MSTORE v835(0x40), v834
    0x83f: MSTORE v831, v81b
    0x840: v840(0x20) = CONST 
    0x842: v842 = ADD v840(0x20), v831
    0x848: CALLDATACOPY v842, v81f, v81b
    0x84a: v84a = ADD v842, v81b
    0x85a: v85a(0x102b) = CONST 
    0x85d: JUMP v85a(0x102b)

    Begin block 0x102b
    prev=[0x7da], succ=[0x1251]
    =================================
    0x102c: v102c(0x0) = CONST 
    0x102f: v102f(0x1) = CONST 
    0x1031: v1031(0x0) = CONST 
    0x1033: v1033 = CALLER 
    0x1034: v1034(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1049: v1049 = AND v1034(0xffffffffffffffffffffffffffffffffffffffff), v1033
    0x104a: v104a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x105f: v105f = AND v104a(0xffffffffffffffffffffffffffffffffffffffff), v1049
    0x1061: MSTORE v1031(0x0), v105f
    0x1062: v1062(0x20) = CONST 
    0x1064: v1064(0x20) = ADD v1062(0x20), v1031(0x0)
    0x1067: MSTORE v1064(0x20), v102f(0x1)
    0x1068: v1068(0x20) = CONST 
    0x106a: v106a(0x40) = ADD v1068(0x20), v1064(0x20)
    0x106b: v106b(0x0) = CONST 
    0x106d: v106d = SHA3 v106b(0x0), v106a(0x40)
    0x106e: v106e(0x0) = CONST 
    0x1071: v1071(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1086: v1086 = AND v1071(0xffffffffffffffffffffffffffffffffffffffff), v7fe
    0x1087: v1087(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x109c: v109c = AND v1087(0xffffffffffffffffffffffffffffffffffffffff), v1086
    0x109e: MSTORE v106e(0x0), v109c
    0x109f: v109f(0x20) = CONST 
    0x10a1: v10a1(0x20) = ADD v109f(0x20), v106e(0x0)
    0x10a4: MSTORE v10a1(0x20), v106d
    0x10a5: v10a5(0x20) = CONST 
    0x10a7: v10a7(0x40) = ADD v10a5(0x20), v10a1(0x20)
    0x10a8: v10a8(0x0) = CONST 
    0x10aa: v10aa = SHA3 v10a8(0x0), v10a7(0x40)
    0x10ad: SSTORE v10aa, v808
    0x10b0: v10b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c5: v10c5 = AND v10b0(0xffffffffffffffffffffffffffffffffffffffff), v7fe
    0x10c6: v10c6 = CALLER 
    0x10c7: v10c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10dc: v10dc = AND v10c7(0xffffffffffffffffffffffffffffffffffffffff), v10c6
    0x10dd: v10dd(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x10ff: v10ff(0x40) = CONST 
    0x1101: v1101 = MLOAD v10ff(0x40)
    0x1105: MSTORE v1101, v808
    0x1106: v1106(0x20) = CONST 
    0x1108: v1108 = ADD v1106(0x20), v1101
    0x110c: v110c(0x40) = CONST 
    0x110e: v110e = MLOAD v110c(0x40)
    0x1111: v1111 = SUB v1108, v110e
    0x1113: LOG3 v110e, v1111, v10dd(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v10dc, v10c5
    0x1115: v1115(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x112a: v112a = AND v1115(0xffffffffffffffffffffffffffffffffffffffff), v7fe
    0x112b: v112b(0x40) = CONST 
    0x112d: v112d = MLOAD v112b(0x40)
    0x1130: v1130(0x72656365697665417070726f76616c28616464726573732c75696e743235362c) = CONST 
    0x1152: MSTORE v112d, v1130(0x72656365697665417070726f76616c28616464726573732c75696e743235362c)
    0x1153: v1153(0x20) = CONST 
    0x1155: v1155 = ADD v1153(0x20), v112d
    0x1156: v1156(0x616464726573732c627974657329000000000000000000000000000000000000) = CONST 
    0x1178: MSTORE v1155, v1156(0x616464726573732c627974657329000000000000000000000000000000000000)
    0x117a: v117a(0x2e) = CONST 
    0x117c: v117c = ADD v117a(0x2e), v112d
    0x117f: v117f(0x40) = CONST 
    0x1181: v1181 = MLOAD v117f(0x40)
    0x1184: v1184 = SUB v117c, v1181
    0x1186: v1186 = SHA3 v1181, v1184
    0x1187: v1187(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x11a6: v11a6 = DIV v1186, v1187(0x100000000000000000000000000000000000000000000000000000000)
    0x11a7: v11a7 = CALLER 
    0x11a9: v11a9 = ADDRESS 
    0x11ab: v11ab(0x40) = CONST 
    0x11ad: v11ad = MLOAD v11ab(0x40)
    0x11af: v11af(0xffffffff) = CONST 
    0x11b4: v11b4 = AND v11af(0xffffffff), v11a6
    0x11b5: v11b5(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x11d3: v11d3 = MUL v11b5(0x100000000000000000000000000000000000000000000000000000000), v11b4
    0x11d5: MSTORE v11ad, v11d3
    0x11d6: v11d6(0x4) = CONST 
    0x11d8: v11d8 = ADD v11d6(0x4), v11ad
    0x11db: v11db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f0: v11f0 = AND v11db(0xffffffffffffffffffffffffffffffffffffffff), v11a7
    0x11f1: v11f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1206: v1206 = AND v11f1(0xffffffffffffffffffffffffffffffffffffffff), v11f0
    0x1208: MSTORE v11d8, v1206
    0x1209: v1209(0x20) = CONST 
    0x120b: v120b = ADD v1209(0x20), v11d8
    0x120e: MSTORE v120b, v808
    0x120f: v120f(0x20) = CONST 
    0x1211: v1211 = ADD v120f(0x20), v120b
    0x1213: v1213(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1228: v1228 = AND v1213(0xffffffffffffffffffffffffffffffffffffffff), v11a9
    0x1229: v1229(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123e: v123e = AND v1229(0xffffffffffffffffffffffffffffffffffffffff), v1228
    0x1240: MSTORE v1211, v123e
    0x1241: v1241(0x20) = CONST 
    0x1243: v1243 = ADD v1241(0x20), v1211
    0x1246: v1246 = MLOAD v831
    0x1248: v1248(0x20) = CONST 
    0x124a: v124a = ADD v1248(0x20), v831
    0x124f: v124f(0x0) = CONST 
    0xdafe: vdafe(0x1251) = CONST 
    0xdb1e: JUMP vdafe(0x1251)

    Begin block 0x1251
    prev=[0x102b, 0x125a], succ=[0x125a, 0x126c]
    =================================
    0x1251_0x0: v1251_0 = PHI v124f(0x0), v1265
    0x1254: v1254 = LT v1251_0, v1246
    0x1255: v1255 = ISZERO v1254
    0x1256: v1256(0x126c) = CONST 
    0x1259: JUMPI v1256(0x126c), v1255

    Begin block 0x125a
    prev=[0x1251], succ=[0x1251]
    =================================
    0x125a_0x0: v125a_0 = PHI v124f(0x0), v1265
    0x125c: v125c = ADD v124a, v125a_0
    0x125d: v125d = MLOAD v125c
    0x1260: v1260 = ADD v1243, v125a_0
    0x1261: MSTORE v1260, v125d
    0x1262: v1262(0x20) = CONST 
    0x1265: v1265 = ADD v125a_0, v1262(0x20)
    0x1268: v1268(0x1251) = CONST 
    0x126b: JUMP v1268(0x1251)

    Begin block 0x126c
    prev=[0x1251], succ=[0x1280, 0x1299]
    =================================
    0x1275: v1275 = ADD v1246, v1243
    0x1277: v1277(0x1f) = CONST 
    0x1279: v1279 = AND v1277(0x1f), v1246
    0x127b: v127b = ISZERO v1279
    0x127c: v127c(0x1299) = CONST 
    0x127f: JUMPI v127c(0x1299), v127b

    Begin block 0x1280
    prev=[0x126c], succ=[0x1299]
    =================================
    0x1282: v1282 = SUB v1275, v1279
    0x1284: v1284 = MLOAD v1282
    0x1285: v1285(0x1) = CONST 
    0x1288: v1288(0x20) = CONST 
    0x128a: v128a = SUB v1288(0x20), v1279
    0x128b: v128b(0x100) = CONST 
    0x128e: v128e = EXP v128b(0x100), v128a
    0x128f: v128f = SUB v128e, v1285(0x1)
    0x1290: v1290 = NOT v128f
    0x1291: v1291 = AND v1290, v1284
    0x1293: MSTORE v1282, v1291
    0x1294: v1294(0x20) = CONST 
    0x1296: v1296 = ADD v1294(0x20), v1282
    0xe4fe: ve4fe(0x1299) = CONST 
    0xe51e: JUMP ve4fe(0x1299)

    Begin block 0x1299
    prev=[0x126c, 0x1280], succ=[0x12b9, 0x12bd]
    =================================
    0x1299_0x1: v1299_1 = PHI v1275, v1296
    0x12a1: v12a1(0x0) = CONST 
    0x12a3: v12a3(0x40) = CONST 
    0x12a5: v12a5 = MLOAD v12a3(0x40)
    0x12a8: v12a8 = SUB v1299_1, v12a5
    0x12aa: v12aa(0x0) = CONST 
    0x12ad: v12ad = GAS 
    0x12ae: v12ae = CALL v12ad, v112a, v12aa(0x0), v12a5, v12a8, v12a5, v12a1(0x0)
    0x12b3: v12b3 = ISZERO v12ae
    0x12b4: v12b4 = ISZERO v12b3
    0x12b5: v12b5(0x12bd) = CONST 
    0x12b8: JUMPI v12b5(0x12bd), v12b4

    Begin block 0x12b9
    prev=[0x1299], succ=[]
    =================================
    0x12b9: v12b9(0x0) = CONST 
    0x12bc: REVERT v12b9(0x0), v12b9(0x0)

    Begin block 0x12bd
    prev=[0x1299], succ=[0x85e]
    =================================
    0x12be: v12be(0x1) = CONST 
    0x12c7: JUMP v7db(0x85e)

    Begin block 0x85e
    prev=[0x12bd], succ=[]
    =================================
    0x85f: v85f(0x40) = CONST 
    0x861: v861 = MLOAD v85f(0x40)
    0x864: v864 = ISZERO v12be(0x1)
    0x865: v865 = ISZERO v864
    0x866: v866 = ISZERO v865
    0x867: v867 = ISZERO v866
    0x869: MSTORE v861, v867
    0x86a: v86a(0x20) = CONST 
    0x86c: v86c = ADD v86a(0x20), v861
    0x870: v870(0x40) = CONST 
    0x872: v872 = MLOAD v870(0x40)
    0x875: v875 = SUB v86c, v872
    0x877: RETURN v872, v875

}

function allowance(address,address)() public {
    Begin block 0x878
    prev=[], succ=[0x87f, 0x883]
    =================================
    0x879: v879 = CALLVALUE 
    0x87a: v87a = ISZERO v879
    0x87b: v87b(0x883) = CONST 
    0x87e: JUMPI v87b(0x883), v87a

    Begin block 0x87f
    prev=[0x878], succ=[]
    =================================
    0x87f: v87f(0x0) = CONST 
    0x882: REVERT v87f(0x0), v87f(0x0)

    Begin block 0x883
    prev=[0x878], succ=[0x12c8]
    =================================
    0x884: v884(0x8d7) = CONST 
    0x887: v887(0x4) = CONST 
    0x88a: v88a = CALLDATASIZE 
    0x88b: v88b = SUB v88a, v887(0x4)
    0x88d: v88d = ADD v887(0x4), v88b
    0x891: v891 = CALLDATALOAD v887(0x4)
    0x892: v892(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a7: v8a7 = AND v892(0xffffffffffffffffffffffffffffffffffffffff), v891
    0x8a9: v8a9(0x20) = CONST 
    0x8ab: v8ab(0x24) = ADD v8a9(0x20), v887(0x4)
    0x8b1: v8b1 = CALLDATALOAD v8ab(0x24)
    0x8b2: v8b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c7: v8c7 = AND v8b2(0xffffffffffffffffffffffffffffffffffffffff), v8b1
    0x8c9: v8c9(0x20) = CONST 
    0x8cb: v8cb(0x44) = ADD v8c9(0x20), v8ab(0x24)
    0x8d3: v8d3(0x12c8) = CONST 
    0x8d6: JUMP v8d3(0x12c8)

    Begin block 0x12c8
    prev=[0x883], succ=[0x8d7]
    =================================
    0x12c9: v12c9(0x0) = CONST 
    0x12cb: v12cb(0x1) = CONST 
    0x12cd: v12cd(0x0) = CONST 
    0x12d0: v12d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e5: v12e5 = AND v12d0(0xffffffffffffffffffffffffffffffffffffffff), v8a7
    0x12e6: v12e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12fb: v12fb = AND v12e6(0xffffffffffffffffffffffffffffffffffffffff), v12e5
    0x12fd: MSTORE v12cd(0x0), v12fb
    0x12fe: v12fe(0x20) = CONST 
    0x1300: v1300(0x20) = ADD v12fe(0x20), v12cd(0x0)
    0x1303: MSTORE v1300(0x20), v12cb(0x1)
    0x1304: v1304(0x20) = CONST 
    0x1306: v1306(0x40) = ADD v1304(0x20), v1300(0x20)
    0x1307: v1307(0x0) = CONST 
    0x1309: v1309 = SHA3 v1307(0x0), v1306(0x40)
    0x130a: v130a(0x0) = CONST 
    0x130d: v130d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1322: v1322 = AND v130d(0xffffffffffffffffffffffffffffffffffffffff), v8c7
    0x1323: v1323(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1338: v1338 = AND v1323(0xffffffffffffffffffffffffffffffffffffffff), v1322
    0x133a: MSTORE v130a(0x0), v1338
    0x133b: v133b(0x20) = CONST 
    0x133d: v133d(0x20) = ADD v133b(0x20), v130a(0x0)
    0x1340: MSTORE v133d(0x20), v1309
    0x1341: v1341(0x20) = CONST 
    0x1343: v1343(0x40) = ADD v1341(0x20), v133d(0x20)
    0x1344: v1344(0x0) = CONST 
    0x1346: v1346 = SHA3 v1344(0x0), v1343(0x40)
    0x1347: v1347 = SLOAD v1346
    0x134e: JUMP v884(0x8d7)

    Begin block 0x8d7
    prev=[0x12c8], succ=[]
    =================================
    0x8d8: v8d8(0x40) = CONST 
    0x8da: v8da = MLOAD v8d8(0x40)
    0x8de: MSTORE v8da, v1347
    0x8df: v8df(0x20) = CONST 
    0x8e1: v8e1 = ADD v8df(0x20), v8da
    0x8e5: v8e5(0x40) = CONST 
    0x8e7: v8e7 = MLOAD v8e5(0x40)
    0x8ea: v8ea = SUB v8e1, v8e7
    0x8ec: RETURN v8e7, v8ea

}

function 0x8ed(v8edarg0) private {
    Begin block 0x8ed
    prev=[], succ=[0x93d, 0x1ca5c]
    =================================
    0x8ee: v8ee(0x3) = CONST 
    0x8f1: v8f1 = SLOAD v8ee(0x3)
    0x8f2: v8f2(0x1) = CONST 
    0x8f5: v8f5(0x1) = CONST 
    0x8f7: v8f7 = AND v8f5(0x1), v8f1
    0x8f8: v8f8 = ISZERO v8f7
    0x8f9: v8f9(0x100) = CONST 
    0x8fc: v8fc = MUL v8f9(0x100), v8f8
    0x8fd: v8fd = SUB v8fc, v8f2(0x1)
    0x8fe: v8fe = AND v8fd, v8f1
    0x8ff: v8ff(0x2) = CONST 
    0x902: v902 = DIV v8fe, v8ff(0x2)
    0x904: v904(0x1f) = CONST 
    0x906: v906 = ADD v904(0x1f), v902
    0x907: v907(0x20) = CONST 
    0x90b: v90b = DIV v906, v907(0x20)
    0x90c: v90c = MUL v90b, v907(0x20)
    0x90d: v90d(0x20) = CONST 
    0x90f: v90f = ADD v90d(0x20), v90c
    0x910: v910(0x40) = CONST 
    0x912: v912 = MLOAD v910(0x40)
    0x915: v915 = ADD v912, v90f
    0x916: v916(0x40) = CONST 
    0x918: MSTORE v916(0x40), v915
    0x91f: MSTORE v912, v902
    0x920: v920(0x20) = CONST 
    0x922: v922 = ADD v920(0x20), v912
    0x925: v925 = SLOAD v8ee(0x3)
    0x926: v926(0x1) = CONST 
    0x929: v929(0x1) = CONST 
    0x92b: v92b = AND v929(0x1), v925
    0x92c: v92c = ISZERO v92b
    0x92d: v92d(0x100) = CONST 
    0x930: v930 = MUL v92d(0x100), v92c
    0x931: v931 = SUB v930, v926(0x1)
    0x932: v932 = AND v931, v925
    0x933: v933(0x2) = CONST 
    0x936: v936 = DIV v932, v933(0x2)
    0x938: v938 = ISZERO v936
    0x939: v939(0x1ca5c) = CONST 
    0x93c: JUMPI v939(0x1ca5c), v938

    Begin block 0x93d
    prev=[0x8ed], succ=[0x945, 0x958]
    =================================
    0x93e: v93e(0x1f) = CONST 
    0x940: v940 = LT v93e(0x1f), v936
    0x941: v941(0x958) = CONST 
    0x944: JUMPI v941(0x958), v940

    Begin block 0x945
    prev=[0x93d], succ=[0x1ca83]
    =================================
    0x945: v945(0x100) = CONST 
    0x94a: v94a = SLOAD v8ee(0x3)
    0x94b: v94b = DIV v94a, v945(0x100)
    0x94c: v94c = MUL v94b, v945(0x100)
    0x94e: MSTORE v922, v94c
    0x950: v950(0x20) = CONST 
    0x952: v952 = ADD v950(0x20), v922
    0x954: v954(0x1ca83) = CONST 
    0x957: JUMP v954(0x1ca83)

    Begin block 0x1ca83
    prev=[0x945], succ=[]
    =================================
    0x1ca8a: RETURNPRIVATE v8edarg0, v912, v8edarg0

    Begin block 0x958
    prev=[0x93d], succ=[0x966]
    =================================
    0x95a: v95a = ADD v922, v936
    0x95d: v95d(0x0) = CONST 
    0x95f: MSTORE v95d(0x0), v8ee(0x3)
    0x960: v960(0x20) = CONST 
    0x962: v962(0x0) = CONST 
    0x964: v964 = SHA3 v962(0x0), v960(0x20)
    0x6cfe: v6cfe(0x966) = CONST 
    0x6d1e: JUMP v6cfe(0x966)

    Begin block 0x966
    prev=[0x958, 0x966], succ=[0x966, 0x97a]
    =================================
    0x966_0x0: v966_0 = PHI v922, v972
    0x966_0x1: v966_1 = PHI v964, v96e
    0x968: v968 = SLOAD v966_1
    0x96a: MSTORE v966_0, v968
    0x96c: v96c(0x1) = CONST 
    0x96e: v96e = ADD v96c(0x1), v966_1
    0x970: v970(0x20) = CONST 
    0x972: v972 = ADD v970(0x20), v966_0
    0x975: v975 = GT v95a, v972
    0x976: v976(0x966) = CONST 
    0x979: JUMPI v976(0x966), v975

    Begin block 0x97a
    prev=[0x966], succ=[0x1cb91]
    =================================
    0x97c: v97c = SUB v972, v95a
    0x97d: v97d(0x1f) = CONST 
    0x97f: v97f = AND v97d(0x1f), v97c
    0x981: v981 = ADD v95a, v97f
    0x76fe: v76fe(0x1cb91) = CONST 
    0x771e: JUMP v76fe(0x1cb91)

    Begin block 0x1cb91
    prev=[0x97a], succ=[]
    =================================
    0x1cb98: RETURNPRIVATE v8edarg0, v912, v8edarg0

    Begin block 0x1ca5c
    prev=[0x8ed], succ=[]
    =================================
    0x1ca63: RETURNPRIVATE v8edarg0, v912, v8edarg0

}

function 0xaa9(vaa9arg0, vaa9arg1, vaa9arg2, vaa9arg3) private {
    Begin block 0xaa9
    prev=[], succ=[0xaf4, 0xb75]
    =================================
    0xaaa: vaaa(0x0) = CONST 
    0xaad: vaad(0x0) = CONST 
    0xab1: vab1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac6: vac6 = AND vab1(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg2
    0xac7: vac7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xadc: vadc = AND vac7(0xffffffffffffffffffffffffffffffffffffffff), vac6
    0xade: MSTORE vaad(0x0), vadc
    0xadf: vadf(0x20) = CONST 
    0xae1: vae1(0x20) = ADD vadf(0x20), vaad(0x0)
    0xae4: MSTORE vae1(0x20), vaad(0x0)
    0xae5: vae5(0x20) = CONST 
    0xae7: vae7(0x40) = ADD vae5(0x20), vae1(0x20)
    0xae8: vae8(0x0) = CONST 
    0xaea: vaea = SHA3 vae8(0x0), vae7(0x40)
    0xaeb: vaeb = SLOAD vaea
    0xaec: vaec = LT vaeb, vaa9arg0
    0xaed: vaed = ISZERO vaec
    0xaef: vaef = ISZERO vaed
    0xaf0: vaf0(0xb75) = CONST 
    0xaf3: JUMPI vaf0(0xb75), vaef

    Begin block 0xaf4
    prev=[0xaa9], succ=[0xb75]
    =================================
    0xaf6: vaf6(0x1) = CONST 
    0xaf8: vaf8(0x0) = CONST 
    0xafb: vafb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb10: vb10 = AND vafb(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg2
    0xb11: vb11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb26: vb26 = AND vb11(0xffffffffffffffffffffffffffffffffffffffff), vb10
    0xb28: MSTORE vaf8(0x0), vb26
    0xb29: vb29(0x20) = CONST 
    0xb2b: vb2b(0x20) = ADD vb29(0x20), vaf8(0x0)
    0xb2e: MSTORE vb2b(0x20), vaf6(0x1)
    0xb2f: vb2f(0x20) = CONST 
    0xb31: vb31(0x40) = ADD vb2f(0x20), vb2b(0x20)
    0xb32: vb32(0x0) = CONST 
    0xb34: vb34 = SHA3 vb32(0x0), vb31(0x40)
    0xb35: vb35(0x0) = CONST 
    0xb37: vb37 = CALLER 
    0xb38: vb38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb4d: vb4d = AND vb38(0xffffffffffffffffffffffffffffffffffffffff), vb37
    0xb4e: vb4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb63: vb63 = AND vb4e(0xffffffffffffffffffffffffffffffffffffffff), vb4d
    0xb65: MSTORE vb35(0x0), vb63
    0xb66: vb66(0x20) = CONST 
    0xb68: vb68(0x20) = ADD vb66(0x20), vb35(0x0)
    0xb6b: MSTORE vb68(0x20), vb34
    0xb6c: vb6c(0x20) = CONST 
    0xb6e: vb6e(0x40) = ADD vb6c(0x20), vb68(0x20)
    0xb6f: vb6f(0x0) = CONST 
    0xb71: vb71 = SHA3 vb6f(0x0), vb6e(0x40)
    0xb72: vb72 = SLOAD vb71
    0xb73: vb73 = LT vb72, vaa9arg0
    0xb74: vb74 = ISZERO vb73
    0x80fe: v80fe(0xb75) = CONST 
    0x811e: JUMP v80fe(0xb75)

    Begin block 0xb75
    prev=[0xaa9, 0xaf4], succ=[0xb7c, 0xb81]
    =================================
    0xb75_0x0: vb75_0 = PHI vaed, vb74
    0xb77: vb77 = ISZERO vb75_0
    0xb78: vb78(0xb81) = CONST 
    0xb7b: JUMPI vb78(0xb81), vb77

    Begin block 0xb7c
    prev=[0xb75], succ=[0xb81]
    =================================
    0xb7d: vb7d(0x0) = CONST 
    0xb80: vb80 = GT vaa9arg0, vb7d(0x0)
    0x8afe: v8afe(0xb81) = CONST 
    0x8b1e: JUMP v8afe(0xb81)

    Begin block 0xb81
    prev=[0xb75, 0xb7c], succ=[0xb87, 0xd16]
    =================================
    0xb81_0x0: vb81_0 = PHI vaed, vb74, vb80
    0xb82: vb82 = ISZERO vb81_0
    0xb83: vb83(0xd16) = CONST 
    0xb86: JUMPI vb83(0xd16), vb82

    Begin block 0xb87
    prev=[0xb81], succ=[0x1caaa]
    =================================
    0xb88: vb88(0x0) = CONST 
    0xb8c: vb8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba1: vba1 = AND vb8c(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg1
    0xba2: vba2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb7: vbb7 = AND vba2(0xffffffffffffffffffffffffffffffffffffffff), vba1
    0xbb9: MSTORE vb88(0x0), vbb7
    0xbba: vbba(0x20) = CONST 
    0xbbc: vbbc(0x20) = ADD vbba(0x20), vb88(0x0)
    0xbbf: MSTORE vbbc(0x20), vb88(0x0)
    0xbc0: vbc0(0x20) = CONST 
    0xbc2: vbc2(0x40) = ADD vbc0(0x20), vbbc(0x20)
    0xbc3: vbc3(0x0) = CONST 
    0xbc5: vbc5 = SHA3 vbc3(0x0), vbc2(0x40)
    0xbc6: vbc6(0x0) = CONST 
    0xbca: vbca = SLOAD vbc5
    0xbcb: vbcb = ADD vbca, vaa9arg0
    0xbd1: SSTORE vbc5, vbcb
    0xbd4: vbd4(0x0) = CONST 
    0xbd8: vbd8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbed: vbed = AND vbd8(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg2
    0xbee: vbee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc03: vc03 = AND vbee(0xffffffffffffffffffffffffffffffffffffffff), vbed
    0xc05: MSTORE vbd4(0x0), vc03
    0xc06: vc06(0x20) = CONST 
    0xc08: vc08(0x20) = ADD vc06(0x20), vbd4(0x0)
    0xc0b: MSTORE vc08(0x20), vbd4(0x0)
    0xc0c: vc0c(0x20) = CONST 
    0xc0e: vc0e(0x40) = ADD vc0c(0x20), vc08(0x20)
    0xc0f: vc0f(0x0) = CONST 
    0xc11: vc11 = SHA3 vc0f(0x0), vc0e(0x40)
    0xc12: vc12(0x0) = CONST 
    0xc16: vc16 = SLOAD vc11
    0xc17: vc17 = SUB vc16, vaa9arg0
    0xc1d: SSTORE vc11, vc17
    0xc20: vc20(0x1) = CONST 
    0xc22: vc22(0x0) = CONST 
    0xc25: vc25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3a: vc3a = AND vc25(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg2
    0xc3b: vc3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc50: vc50 = AND vc3b(0xffffffffffffffffffffffffffffffffffffffff), vc3a
    0xc52: MSTORE vc22(0x0), vc50
    0xc53: vc53(0x20) = CONST 
    0xc55: vc55(0x20) = ADD vc53(0x20), vc22(0x0)
    0xc58: MSTORE vc55(0x20), vc20(0x1)
    0xc59: vc59(0x20) = CONST 
    0xc5b: vc5b(0x40) = ADD vc59(0x20), vc55(0x20)
    0xc5c: vc5c(0x0) = CONST 
    0xc5e: vc5e = SHA3 vc5c(0x0), vc5b(0x40)
    0xc5f: vc5f(0x0) = CONST 
    0xc61: vc61 = CALLER 
    0xc62: vc62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc77: vc77 = AND vc62(0xffffffffffffffffffffffffffffffffffffffff), vc61
    0xc78: vc78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8d: vc8d = AND vc78(0xffffffffffffffffffffffffffffffffffffffff), vc77
    0xc8f: MSTORE vc5f(0x0), vc8d
    0xc90: vc90(0x20) = CONST 
    0xc92: vc92(0x20) = ADD vc90(0x20), vc5f(0x0)
    0xc95: MSTORE vc92(0x20), vc5e
    0xc96: vc96(0x20) = CONST 
    0xc98: vc98(0x40) = ADD vc96(0x20), vc92(0x20)
    0xc99: vc99(0x0) = CONST 
    0xc9b: vc9b = SHA3 vc99(0x0), vc98(0x40)
    0xc9c: vc9c(0x0) = CONST 
    0xca0: vca0 = SLOAD vc9b
    0xca1: vca1 = SUB vca0, vaa9arg0
    0xca7: SSTORE vc9b, vca1
    0xcaa: vcaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbf: vcbf = AND vcaa(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg1
    0xcc1: vcc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd6: vcd6 = AND vcc1(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg2
    0xcd7: vcd7(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xcf9: vcf9(0x40) = CONST 
    0xcfb: vcfb = MLOAD vcf9(0x40)
    0xcff: MSTORE vcfb, vaa9arg0
    0xd00: vd00(0x20) = CONST 
    0xd02: vd02 = ADD vd00(0x20), vcfb
    0xd06: vd06(0x40) = CONST 
    0xd08: vd08 = MLOAD vd06(0x40)
    0xd0b: vd0b = SUB vd02, vd08
    0xd0d: LOG3 vd08, vd0b, vcd7(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vcd6, vcbf
    0xd0e: vd0e(0x1) = CONST 
    0xd12: vd12(0x1caaa) = CONST 
    0xd15: JUMP vd12(0x1caaa)

    Begin block 0x1caaa
    prev=[0xb87], succ=[]
    =================================
    0x1cab0: RETURNPRIVATE vaa9arg3, vd0e(0x1)

    Begin block 0xd16
    prev=[0xb81], succ=[0x1cbb8]
    =================================
    0xd17: vd17(0x0) = CONST 
    0x94fe: v94fe(0x1cbb8) = CONST 
    0x951e: JUMP v94fe(0x1cbb8)

    Begin block 0x1cbb8
    prev=[0xd16], succ=[]
    =================================
    0x1cbbe: RETURNPRIVATE vaa9arg3, vd17(0x0)

}

function fallback()() public {
    Begin block 0xd0
    prev=[], succ=[0x14d, 0x151]
    =================================
    0xd1: vd1(0x0) = CONST 
    0xd3: vd3 = CALLVALUE 
    0xd4: vd4(0x8) = CONST 
    0xd6: vd6 = SLOAD vd4(0x8)
    0xd7: vd7 = ADD vd6, vd3
    0xd8: vd8(0x8) = CONST 
    0xdc: SSTORE vd8(0x8), vd7
    0xde: vde(0x7) = CONST 
    0xe0: ve0 = SLOAD vde(0x7)
    0xe1: ve1 = CALLVALUE 
    0xe2: ve2 = MUL ve1, ve0
    0xe6: ve6(0x0) = CONST 
    0xe9: ve9(0x9) = CONST 
    0xeb: veb(0x0) = CONST 
    0xee: vee = SLOAD ve9(0x9)
    0xf0: vf0(0x100) = CONST 
    0xf3: vf3(0x1) = EXP vf0(0x100), veb(0x0)
    0xf5: vf5 = DIV vee, vf3(0x1)
    0xf6: vf6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b: v10b = AND vf6(0xffffffffffffffffffffffffffffffffffffffff), vf5
    0x10c: v10c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x121: v121 = AND v10c(0xffffffffffffffffffffffffffffffffffffffff), v10b
    0x122: v122(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137: v137 = AND v122(0xffffffffffffffffffffffffffffffffffffffff), v121
    0x139: MSTORE ve6(0x0), v137
    0x13a: v13a(0x20) = CONST 
    0x13c: v13c(0x20) = ADD v13a(0x20), ve6(0x0)
    0x13f: MSTORE v13c(0x20), ve6(0x0)
    0x140: v140(0x20) = CONST 
    0x142: v142(0x40) = ADD v140(0x20), v13c(0x20)
    0x143: v143(0x0) = CONST 
    0x145: v145 = SHA3 v143(0x0), v142(0x40)
    0x146: v146 = SLOAD v145
    0x147: v147 = LT v146, ve2
    0x148: v148 = ISZERO v147
    0x149: v149(0x151) = CONST 
    0x14c: JUMPI v149(0x151), v148

    Begin block 0x14d
    prev=[0xd0], succ=[0x385]
    =================================
    0x14d: v14d(0x385) = CONST 
    0x150: JUMP v14d(0x385)

    Begin block 0x385
    prev=[0x14d, 0x384], succ=[]
    =================================
    0x387: STOP 

    Begin block 0x151
    prev=[0xd0], succ=[0x380, 0x384]
    =================================
    0x153: v153(0x0) = CONST 
    0x156: v156(0x9) = CONST 
    0x158: v158(0x0) = CONST 
    0x15b: v15b = SLOAD v156(0x9)
    0x15d: v15d(0x100) = CONST 
    0x160: v160(0x1) = EXP v15d(0x100), v158(0x0)
    0x162: v162 = DIV v15b, v160(0x1)
    0x163: v163(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x178: v178 = AND v163(0xffffffffffffffffffffffffffffffffffffffff), v162
    0x179: v179(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18e: v18e = AND v179(0xffffffffffffffffffffffffffffffffffffffff), v178
    0x18f: v18f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a4: v1a4 = AND v18f(0xffffffffffffffffffffffffffffffffffffffff), v18e
    0x1a6: MSTORE v153(0x0), v1a4
    0x1a7: v1a7(0x20) = CONST 
    0x1a9: v1a9(0x20) = ADD v1a7(0x20), v153(0x0)
    0x1ac: MSTORE v1a9(0x20), v153(0x0)
    0x1ad: v1ad(0x20) = CONST 
    0x1af: v1af(0x40) = ADD v1ad(0x20), v1a9(0x20)
    0x1b0: v1b0(0x0) = CONST 
    0x1b2: v1b2 = SHA3 v1b0(0x0), v1af(0x40)
    0x1b3: v1b3 = SLOAD v1b2
    0x1b4: v1b4 = SUB v1b3, ve2
    0x1b5: v1b5(0x0) = CONST 
    0x1b8: v1b8(0x9) = CONST 
    0x1ba: v1ba(0x0) = CONST 
    0x1bd: v1bd = SLOAD v1b8(0x9)
    0x1bf: v1bf(0x100) = CONST 
    0x1c2: v1c2(0x1) = EXP v1bf(0x100), v1ba(0x0)
    0x1c4: v1c4 = DIV v1bd, v1c2(0x1)
    0x1c5: v1c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1da: v1da = AND v1c5(0xffffffffffffffffffffffffffffffffffffffff), v1c4
    0x1db: v1db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f0: v1f0 = AND v1db(0xffffffffffffffffffffffffffffffffffffffff), v1da
    0x1f1: v1f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x206: v206 = AND v1f1(0xffffffffffffffffffffffffffffffffffffffff), v1f0
    0x208: MSTORE v1b5(0x0), v206
    0x209: v209(0x20) = CONST 
    0x20b: v20b(0x20) = ADD v209(0x20), v1b5(0x0)
    0x20e: MSTORE v20b(0x20), v1b5(0x0)
    0x20f: v20f(0x20) = CONST 
    0x211: v211(0x40) = ADD v20f(0x20), v20b(0x20)
    0x212: v212(0x0) = CONST 
    0x214: v214 = SHA3 v212(0x0), v211(0x40)
    0x217: SSTORE v214, v1b4
    0x21a: v21a(0x0) = CONST 
    0x21d: v21d = CALLER 
    0x21e: v21e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x233: v233 = AND v21e(0xffffffffffffffffffffffffffffffffffffffff), v21d
    0x234: v234(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x249: v249 = AND v234(0xffffffffffffffffffffffffffffffffffffffff), v233
    0x24b: MSTORE v21a(0x0), v249
    0x24c: v24c(0x20) = CONST 
    0x24e: v24e(0x20) = ADD v24c(0x20), v21a(0x0)
    0x251: MSTORE v24e(0x20), v21a(0x0)
    0x252: v252(0x20) = CONST 
    0x254: v254(0x40) = ADD v252(0x20), v24e(0x20)
    0x255: v255(0x0) = CONST 
    0x257: v257 = SHA3 v255(0x0), v254(0x40)
    0x258: v258 = SLOAD v257
    0x259: v259 = ADD v258, ve2
    0x25a: v25a(0x0) = CONST 
    0x25d: v25d = CALLER 
    0x25e: v25e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x273: v273 = AND v25e(0xffffffffffffffffffffffffffffffffffffffff), v25d
    0x274: v274(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x289: v289 = AND v274(0xffffffffffffffffffffffffffffffffffffffff), v273
    0x28b: MSTORE v25a(0x0), v289
    0x28c: v28c(0x20) = CONST 
    0x28e: v28e(0x20) = ADD v28c(0x20), v25a(0x0)
    0x291: MSTORE v28e(0x20), v25a(0x0)
    0x292: v292(0x20) = CONST 
    0x294: v294(0x40) = ADD v292(0x20), v28e(0x20)
    0x295: v295(0x0) = CONST 
    0x297: v297 = SHA3 v295(0x0), v294(0x40)
    0x29a: SSTORE v297, v259
    0x29c: v29c = CALLER 
    0x29d: v29d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b2: v2b2 = AND v29d(0xffffffffffffffffffffffffffffffffffffffff), v29c
    0x2b3: v2b3(0x9) = CONST 
    0x2b5: v2b5(0x0) = CONST 
    0x2b8: v2b8 = SLOAD v2b3(0x9)
    0x2ba: v2ba(0x100) = CONST 
    0x2bd: v2bd(0x1) = EXP v2ba(0x100), v2b5(0x0)
    0x2bf: v2bf = DIV v2b8, v2bd(0x1)
    0x2c0: v2c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d5: v2d5 = AND v2c0(0xffffffffffffffffffffffffffffffffffffffff), v2bf
    0x2d6: v2d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2eb: v2eb = AND v2d6(0xffffffffffffffffffffffffffffffffffffffff), v2d5
    0x2ec: v2ec(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x30e: v30e(0x40) = CONST 
    0x310: v310 = MLOAD v30e(0x40)
    0x314: MSTORE v310, ve2
    0x315: v315(0x20) = CONST 
    0x317: v317 = ADD v315(0x20), v310
    0x31b: v31b(0x40) = CONST 
    0x31d: v31d = MLOAD v31b(0x40)
    0x320: v320 = SUB v317, v31d
    0x322: LOG3 v31d, v320, v2ec(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v2eb, v2b2
    0x323: v323(0x9) = CONST 
    0x325: v325(0x0) = CONST 
    0x328: v328 = SLOAD v323(0x9)
    0x32a: v32a(0x100) = CONST 
    0x32d: v32d(0x1) = EXP v32a(0x100), v325(0x0)
    0x32f: v32f = DIV v328, v32d(0x1)
    0x330: v330(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x345: v345 = AND v330(0xffffffffffffffffffffffffffffffffffffffff), v32f
    0x346: v346(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35b: v35b = AND v346(0xffffffffffffffffffffffffffffffffffffffff), v345
    0x35c: v35c(0x8fc) = CONST 
    0x35f: v35f = CALLVALUE 
    0x362: v362 = ISZERO v35f
    0x363: v363 = MUL v362, v35c(0x8fc)
    0x365: v365(0x40) = CONST 
    0x367: v367 = MLOAD v365(0x40)
    0x368: v368(0x0) = CONST 
    0x36a: v36a(0x40) = CONST 
    0x36c: v36c = MLOAD v36a(0x40)
    0x36f: v36f = SUB v367, v36c
    0x374: v374 = CALL v363, v35b, v35f, v36c, v36f, v36c, v368(0x0)
    0x37a: v37a = ISZERO v374
    0x37b: v37b = ISZERO v37a
    0x37c: v37c(0x384) = CONST 
    0x37f: JUMPI v37c(0x384), v37b

    Begin block 0x380
    prev=[0x151], succ=[]
    =================================
    0x380: v380(0x0) = CONST 
    0x383: REVERT v380(0x0), v380(0x0)

    Begin block 0x384
    prev=[0x151], succ=[0x385]
    =================================
    0x26fe: v26fe(0x385) = CONST 
    0x271e: JUMP v26fe(0x385)

}

function 0xd35(vd35arg0) private {
    Begin block 0xd35
    prev=[], succ=[0xd85, 0x1cad0]
    =================================
    0xd36: vd36(0x6) = CONST 
    0xd39: vd39 = SLOAD vd36(0x6)
    0xd3a: vd3a(0x1) = CONST 
    0xd3d: vd3d(0x1) = CONST 
    0xd3f: vd3f = AND vd3d(0x1), vd39
    0xd40: vd40 = ISZERO vd3f
    0xd41: vd41(0x100) = CONST 
    0xd44: vd44 = MUL vd41(0x100), vd40
    0xd45: vd45 = SUB vd44, vd3a(0x1)
    0xd46: vd46 = AND vd45, vd39
    0xd47: vd47(0x2) = CONST 
    0xd4a: vd4a = DIV vd46, vd47(0x2)
    0xd4c: vd4c(0x1f) = CONST 
    0xd4e: vd4e = ADD vd4c(0x1f), vd4a
    0xd4f: vd4f(0x20) = CONST 
    0xd53: vd53 = DIV vd4e, vd4f(0x20)
    0xd54: vd54 = MUL vd53, vd4f(0x20)
    0xd55: vd55(0x20) = CONST 
    0xd57: vd57 = ADD vd55(0x20), vd54
    0xd58: vd58(0x40) = CONST 
    0xd5a: vd5a = MLOAD vd58(0x40)
    0xd5d: vd5d = ADD vd5a, vd57
    0xd5e: vd5e(0x40) = CONST 
    0xd60: MSTORE vd5e(0x40), vd5d
    0xd67: MSTORE vd5a, vd4a
    0xd68: vd68(0x20) = CONST 
    0xd6a: vd6a = ADD vd68(0x20), vd5a
    0xd6d: vd6d = SLOAD vd36(0x6)
    0xd6e: vd6e(0x1) = CONST 
    0xd71: vd71(0x1) = CONST 
    0xd73: vd73 = AND vd71(0x1), vd6d
    0xd74: vd74 = ISZERO vd73
    0xd75: vd75(0x100) = CONST 
    0xd78: vd78 = MUL vd75(0x100), vd74
    0xd79: vd79 = SUB vd78, vd6e(0x1)
    0xd7a: vd7a = AND vd79, vd6d
    0xd7b: vd7b(0x2) = CONST 
    0xd7e: vd7e = DIV vd7a, vd7b(0x2)
    0xd80: vd80 = ISZERO vd7e
    0xd81: vd81(0x1cad0) = CONST 
    0xd84: JUMPI vd81(0x1cad0), vd80

    Begin block 0xd85
    prev=[0xd35], succ=[0xd8d, 0xda0]
    =================================
    0xd86: vd86(0x1f) = CONST 
    0xd88: vd88 = LT vd86(0x1f), vd7e
    0xd89: vd89(0xda0) = CONST 
    0xd8c: JUMPI vd89(0xda0), vd88

    Begin block 0xd8d
    prev=[0xd85], succ=[0x1caf7]
    =================================
    0xd8d: vd8d(0x100) = CONST 
    0xd92: vd92 = SLOAD vd36(0x6)
    0xd93: vd93 = DIV vd92, vd8d(0x100)
    0xd94: vd94 = MUL vd93, vd8d(0x100)
    0xd96: MSTORE vd6a, vd94
    0xd98: vd98(0x20) = CONST 
    0xd9a: vd9a = ADD vd98(0x20), vd6a
    0xd9c: vd9c(0x1caf7) = CONST 
    0xd9f: JUMP vd9c(0x1caf7)

    Begin block 0x1caf7
    prev=[0xd8d], succ=[]
    =================================
    0x1cafe: RETURNPRIVATE vd35arg0, vd5a, vd35arg0

    Begin block 0xda0
    prev=[0xd85], succ=[0xdae]
    =================================
    0xda2: vda2 = ADD vd6a, vd7e
    0xda5: vda5(0x0) = CONST 
    0xda7: MSTORE vda5(0x0), vd36(0x6)
    0xda8: vda8(0x20) = CONST 
    0xdaa: vdaa(0x0) = CONST 
    0xdac: vdac = SHA3 vdaa(0x0), vda8(0x20)
    0x9efe: v9efe(0xdae) = CONST 
    0x9f1e: JUMP v9efe(0xdae)

    Begin block 0xdae
    prev=[0xda0, 0xdae], succ=[0xdae, 0xdc2]
    =================================
    0xdae_0x0: vdae_0 = PHI vd6a, vdba
    0xdae_0x1: vdae_1 = PHI vdac, vdb6
    0xdb0: vdb0 = SLOAD vdae_1
    0xdb2: MSTORE vdae_0, vdb0
    0xdb4: vdb4(0x1) = CONST 
    0xdb6: vdb6 = ADD vdb4(0x1), vdae_1
    0xdb8: vdb8(0x20) = CONST 
    0xdba: vdba = ADD vdb8(0x20), vdae_0
    0xdbd: vdbd = GT vda2, vdba
    0xdbe: vdbe(0xdae) = CONST 
    0xdc1: JUMPI vdbe(0xdae), vdbd

    Begin block 0xdc2
    prev=[0xdae], succ=[0x1cbde]
    =================================
    0xdc4: vdc4 = SUB vdba, vda2
    0xdc5: vdc5(0x1f) = CONST 
    0xdc7: vdc7 = AND vdc5(0x1f), vdc4
    0xdc9: vdc9 = ADD vda2, vdc7
    0xa8fe: va8fe(0x1cbde) = CONST 
    0xa91e: JUMP va8fe(0x1cbde)

    Begin block 0x1cbde
    prev=[0xdc2], succ=[]
    =================================
    0x1cbe5: RETURNPRIVATE vd35arg0, vd5a, vd35arg0

    Begin block 0x1cad0
    prev=[0xd35], succ=[]
    =================================
    0x1cad7: RETURNPRIVATE vd35arg0, vd5a, vd35arg0

}

function 0xe27(ve27arg0) private {
    Begin block 0xe27
    prev=[], succ=[0xe77, 0x1cb1e]
    =================================
    0xe28: ve28(0x5) = CONST 
    0xe2b: ve2b = SLOAD ve28(0x5)
    0xe2c: ve2c(0x1) = CONST 
    0xe2f: ve2f(0x1) = CONST 
    0xe31: ve31 = AND ve2f(0x1), ve2b
    0xe32: ve32 = ISZERO ve31
    0xe33: ve33(0x100) = CONST 
    0xe36: ve36 = MUL ve33(0x100), ve32
    0xe37: ve37 = SUB ve36, ve2c(0x1)
    0xe38: ve38 = AND ve37, ve2b
    0xe39: ve39(0x2) = CONST 
    0xe3c: ve3c = DIV ve38, ve39(0x2)
    0xe3e: ve3e(0x1f) = CONST 
    0xe40: ve40 = ADD ve3e(0x1f), ve3c
    0xe41: ve41(0x20) = CONST 
    0xe45: ve45 = DIV ve40, ve41(0x20)
    0xe46: ve46 = MUL ve45, ve41(0x20)
    0xe47: ve47(0x20) = CONST 
    0xe49: ve49 = ADD ve47(0x20), ve46
    0xe4a: ve4a(0x40) = CONST 
    0xe4c: ve4c = MLOAD ve4a(0x40)
    0xe4f: ve4f = ADD ve4c, ve49
    0xe50: ve50(0x40) = CONST 
    0xe52: MSTORE ve50(0x40), ve4f
    0xe59: MSTORE ve4c, ve3c
    0xe5a: ve5a(0x20) = CONST 
    0xe5c: ve5c = ADD ve5a(0x20), ve4c
    0xe5f: ve5f = SLOAD ve28(0x5)
    0xe60: ve60(0x1) = CONST 
    0xe63: ve63(0x1) = CONST 
    0xe65: ve65 = AND ve63(0x1), ve5f
    0xe66: ve66 = ISZERO ve65
    0xe67: ve67(0x100) = CONST 
    0xe6a: ve6a = MUL ve67(0x100), ve66
    0xe6b: ve6b = SUB ve6a, ve60(0x1)
    0xe6c: ve6c = AND ve6b, ve5f
    0xe6d: ve6d(0x2) = CONST 
    0xe70: ve70 = DIV ve6c, ve6d(0x2)
    0xe72: ve72 = ISZERO ve70
    0xe73: ve73(0x1cb1e) = CONST 
    0xe76: JUMPI ve73(0x1cb1e), ve72

    Begin block 0xe77
    prev=[0xe27], succ=[0xe7f, 0xe92]
    =================================
    0xe78: ve78(0x1f) = CONST 
    0xe7a: ve7a = LT ve78(0x1f), ve70
    0xe7b: ve7b(0xe92) = CONST 
    0xe7e: JUMPI ve7b(0xe92), ve7a

    Begin block 0xe7f
    prev=[0xe77], succ=[0x1cb45]
    =================================
    0xe7f: ve7f(0x100) = CONST 
    0xe84: ve84 = SLOAD ve28(0x5)
    0xe85: ve85 = DIV ve84, ve7f(0x100)
    0xe86: ve86 = MUL ve85, ve7f(0x100)
    0xe88: MSTORE ve5c, ve86
    0xe8a: ve8a(0x20) = CONST 
    0xe8c: ve8c = ADD ve8a(0x20), ve5c
    0xe8e: ve8e(0x1cb45) = CONST 
    0xe91: JUMP ve8e(0x1cb45)

    Begin block 0x1cb45
    prev=[0xe7f], succ=[]
    =================================
    0x1cb4c: RETURNPRIVATE ve27arg0, ve4c, ve27arg0

    Begin block 0xe92
    prev=[0xe77], succ=[0xea0]
    =================================
    0xe94: ve94 = ADD ve5c, ve70
    0xe97: ve97(0x0) = CONST 
    0xe99: MSTORE ve97(0x0), ve28(0x5)
    0xe9a: ve9a(0x20) = CONST 
    0xe9c: ve9c(0x0) = CONST 
    0xe9e: ve9e = SHA3 ve9c(0x0), ve9a(0x20)
    0xb2fe: vb2fe(0xea0) = CONST 
    0xb31e: JUMP vb2fe(0xea0)

    Begin block 0xea0
    prev=[0xe92, 0xea0], succ=[0xea0, 0xeb4]
    =================================
    0xea0_0x0: vea0_0 = PHI ve5c, veac
    0xea0_0x1: vea0_1 = PHI ve9e, vea8
    0xea2: vea2 = SLOAD vea0_1
    0xea4: MSTORE vea0_0, vea2
    0xea6: vea6(0x1) = CONST 
    0xea8: vea8 = ADD vea6(0x1), vea0_1
    0xeaa: veaa(0x20) = CONST 
    0xeac: veac = ADD veaa(0x20), vea0_0
    0xeaf: veaf = GT ve94, veac
    0xeb0: veb0(0xea0) = CONST 
    0xeb3: JUMPI veb0(0xea0), veaf

    Begin block 0xeb4
    prev=[0xea0], succ=[0x1cc05]
    =================================
    0xeb6: veb6 = SUB veac, ve94
    0xeb7: veb7(0x1f) = CONST 
    0xeb9: veb9 = AND veb7(0x1f), veb6
    0xebb: vebb = ADD ve94, veb9
    0xbcfe: vbcfe(0x1cc05) = CONST 
    0xbd1e: JUMP vbcfe(0x1cc05)

    Begin block 0x1cc05
    prev=[0xeb4], succ=[]
    =================================
    0x1cc0c: RETURNPRIVATE ve27arg0, ve4c, ve27arg0

    Begin block 0x1cb1e
    prev=[0xe27], succ=[]
    =================================
    0x1cb25: RETURNPRIVATE ve27arg0, ve4c, ve27arg0

}

function 0xec5(vec5arg0, vec5arg1, vec5arg2) private {
    Begin block 0xec5
    prev=[], succ=[0xf10, 0xf15]
    =================================
    0xec6: vec6(0x0) = CONST 
    0xec9: vec9(0x0) = CONST 
    0xecc: vecc = CALLER 
    0xecd: vecd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee2: vee2 = AND vecd(0xffffffffffffffffffffffffffffffffffffffff), vecc
    0xee3: vee3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef8: vef8 = AND vee3(0xffffffffffffffffffffffffffffffffffffffff), vee2
    0xefa: MSTORE vec9(0x0), vef8
    0xefb: vefb(0x20) = CONST 
    0xefd: vefd(0x20) = ADD vefb(0x20), vec9(0x0)
    0xf00: MSTORE vefd(0x20), vec9(0x0)
    0xf01: vf01(0x20) = CONST 
    0xf03: vf03(0x40) = ADD vf01(0x20), vefd(0x20)
    0xf04: vf04(0x0) = CONST 
    0xf06: vf06 = SHA3 vf04(0x0), vf03(0x40)
    0xf07: vf07 = SLOAD vf06
    0xf08: vf08 = LT vf07, vec5arg0
    0xf09: vf09 = ISZERO vf08
    0xf0b: vf0b = ISZERO vf09
    0xf0c: vf0c(0xf15) = CONST 
    0xf0f: JUMPI vf0c(0xf15), vf0b

    Begin block 0xf10
    prev=[0xec5], succ=[0xf15]
    =================================
    0xf11: vf11(0x0) = CONST 
    0xf14: vf14 = GT vec5arg0, vf11(0x0)
    0xc6fe: vc6fe(0xf15) = CONST 
    0xc71e: JUMP vc6fe(0xf15)

    Begin block 0xf15
    prev=[0xec5, 0xf10], succ=[0xf1b, 0x1020]
    =================================
    0xf15_0x0: vf15_0 = PHI vf09, vf14
    0xf16: vf16 = ISZERO vf15_0
    0xf17: vf17(0x1020) = CONST 
    0xf1a: JUMPI vf17(0x1020), vf16

    Begin block 0xf1b
    prev=[0xf15], succ=[0x1cb6c]
    =================================
    0xf1c: vf1c(0x0) = CONST 
    0xf1f: vf1f = CALLER 
    0xf20: vf20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf35: vf35 = AND vf20(0xffffffffffffffffffffffffffffffffffffffff), vf1f
    0xf36: vf36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf4b: vf4b = AND vf36(0xffffffffffffffffffffffffffffffffffffffff), vf35
    0xf4d: MSTORE vf1c(0x0), vf4b
    0xf4e: vf4e(0x20) = CONST 
    0xf50: vf50(0x20) = ADD vf4e(0x20), vf1c(0x0)
    0xf53: MSTORE vf50(0x20), vf1c(0x0)
    0xf54: vf54(0x20) = CONST 
    0xf56: vf56(0x40) = ADD vf54(0x20), vf50(0x20)
    0xf57: vf57(0x0) = CONST 
    0xf59: vf59 = SHA3 vf57(0x0), vf56(0x40)
    0xf5a: vf5a(0x0) = CONST 
    0xf5e: vf5e = SLOAD vf59
    0xf5f: vf5f = SUB vf5e, vec5arg0
    0xf65: SSTORE vf59, vf5f
    0xf68: vf68(0x0) = CONST 
    0xf6c: vf6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf81: vf81 = AND vf6c(0xffffffffffffffffffffffffffffffffffffffff), vec5arg1
    0xf82: vf82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf97: vf97 = AND vf82(0xffffffffffffffffffffffffffffffffffffffff), vf81
    0xf99: MSTORE vf68(0x0), vf97
    0xf9a: vf9a(0x20) = CONST 
    0xf9c: vf9c(0x20) = ADD vf9a(0x20), vf68(0x0)
    0xf9f: MSTORE vf9c(0x20), vf68(0x0)
    0xfa0: vfa0(0x20) = CONST 
    0xfa2: vfa2(0x40) = ADD vfa0(0x20), vf9c(0x20)
    0xfa3: vfa3(0x0) = CONST 
    0xfa5: vfa5 = SHA3 vfa3(0x0), vfa2(0x40)
    0xfa6: vfa6(0x0) = CONST 
    0xfaa: vfaa = SLOAD vfa5
    0xfab: vfab = ADD vfaa, vec5arg0
    0xfb1: SSTORE vfa5, vfab
    0xfb4: vfb4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc9: vfc9 = AND vfb4(0xffffffffffffffffffffffffffffffffffffffff), vec5arg1
    0xfca: vfca = CALLER 
    0xfcb: vfcb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe0: vfe0 = AND vfcb(0xffffffffffffffffffffffffffffffffffffffff), vfca
    0xfe1: vfe1(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1003: v1003(0x40) = CONST 
    0x1005: v1005 = MLOAD v1003(0x40)
    0x1009: MSTORE v1005, vec5arg0
    0x100a: v100a(0x20) = CONST 
    0x100c: v100c = ADD v100a(0x20), v1005
    0x1010: v1010(0x40) = CONST 
    0x1012: v1012 = MLOAD v1010(0x40)
    0x1015: v1015 = SUB v100c, v1012
    0x1017: LOG3 v1012, v1015, vfe1(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vfe0, vfc9
    0x1018: v1018(0x1) = CONST 
    0x101c: v101c(0x1cb6c) = CONST 
    0x101f: JUMP v101c(0x1cb6c)

    Begin block 0x1cb6c
    prev=[0xf1b], succ=[]
    =================================
    0x1cb71: RETURNPRIVATE vec5arg2, v1018(0x1)

    Begin block 0x1020
    prev=[0xf15], succ=[0x1cc2c]
    =================================
    0x1021: v1021(0x0) = CONST 
    0xd0fe: vd0fe(0x1cc2c) = CONST 
    0xd11e: JUMP vd0fe(0x1cc2c)

    Begin block 0x1cc2c
    prev=[0x1020], succ=[]
    =================================
    0x1cc31: RETURNPRIVATE vec5arg2, v1021(0x0)

}

