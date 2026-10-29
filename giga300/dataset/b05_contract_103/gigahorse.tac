// ---- Gigahorse recovered facts ----
// Contract: b05_contract_103
// Public functions (14):
//   creator()  [0x2d05d3f]
//   drainEther()  [0x1927a754]
//   drainTokens()  [0xef1706ce]
//   exchangeState()  [0xdd27120]
//   fallback()  [0x00000000]
//   multiplier()  [0x1b3ed722]
//   priceInWei()  [0x3c8da588]
//   removeContract()  [0xfe389e09]
//   safeDiv(uint256,uint256)  [0xb5931f7c]
//   safeMul(uint256,uint256)  [0xd05c78da]
//   setTokenPriceInWei(uint256)  [0xb597e784]
//   startExchange()  [0x75e01780]
//   stopExchange()  [0xdb40e896]
//   tokenExchanged()  [0xb42072e4]
// Storage (5 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x2, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x2_20_20]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
// Access-guarded functions (4):
//   removeContract() guarded by stor0x1_0_19 [owner/access-guarded]
//   setTokenPriceInWei(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   startExchange() guarded by stor0x1_0_19 [owner/access-guarded]
//   stopExchange() guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x14c18]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xc018: vc018(0x14c18) = CONST 
    0xc038: JUMPI vc018(0x14c18), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x15618]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2d05d3f) = CONST 
    0x3c: v3c = EQ v37(0x2d05d3f), v35
    0xca18: vca18(0x15618) = CONST 
    0xca38: JUMPI vca18(0x15618), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x16018]
    =================================
    0x42: v42(0xdd27120) = CONST 
    0x47: v47 = EQ v42(0xdd27120), v35
    0xd418: vd418(0x16018) = CONST 
    0xd438: JUMPI vd418(0x16018), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x16a18]
    =================================
    0x4d: v4d(0x1927a754) = CONST 
    0x52: v52 = EQ v4d(0x1927a754), v35
    0xde18: vde18(0x16a18) = CONST 
    0xde38: JUMPI vde18(0x16a18), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x17418]
    =================================
    0x58: v58(0x1b3ed722) = CONST 
    0x5d: v5d = EQ v58(0x1b3ed722), v35
    0xe818: ve818(0x17418) = CONST 
    0xe838: JUMPI ve818(0x17418), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x17e18]
    =================================
    0x63: v63(0x3c8da588) = CONST 
    0x68: v68 = EQ v63(0x3c8da588), v35
    0xf218: vf218(0x17e18) = CONST 
    0xf238: JUMPI vf218(0x17e18), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x18818]
    =================================
    0x6e: v6e(0x75e01780) = CONST 
    0x73: v73 = EQ v6e(0x75e01780), v35
    0xfc18: vfc18(0x18818) = CONST 
    0xfc38: JUMPI vfc18(0x18818), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x19218]
    =================================
    0x79: v79(0xb42072e4) = CONST 
    0x7e: v7e = EQ v79(0xb42072e4), v35
    0x10618: v10618(0x19218) = CONST 
    0x10638: JUMPI v10618(0x19218), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x19c18]
    =================================
    0x84: v84(0xb5931f7c) = CONST 
    0x89: v89 = EQ v84(0xb5931f7c), v35
    0x11018: v11018(0x19c18) = CONST 
    0x11038: JUMPI v11018(0x19c18), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x1a618]
    =================================
    0x8f: v8f(0xb597e784) = CONST 
    0x94: v94 = EQ v8f(0xb597e784), v35
    0x11a18: v11a18(0x1a618) = CONST 
    0x11a38: JUMPI v11a18(0x1a618), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x1b018]
    =================================
    0x9a: v9a(0xd05c78da) = CONST 
    0x9f: v9f = EQ v9a(0xd05c78da), v35
    0x12418: v12418(0x1b018) = CONST 
    0x12438: JUMPI v12418(0x1b018), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x1ba18]
    =================================
    0xa5: va5(0xdb40e896) = CONST 
    0xaa: vaa = EQ va5(0xdb40e896), v35
    0x12e18: v12e18(0x1ba18) = CONST 
    0x12e38: JUMPI v12e18(0x1ba18), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x1c418]
    =================================
    0xb0: vb0(0xef1706ce) = CONST 
    0xb5: vb5 = EQ vb0(0xef1706ce), v35
    0x13818: v13818(0x1c418) = CONST 
    0x13838: JUMPI v13818(0x1c418), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0x14c18, 0x1ce18]
    =================================
    0xbb: vbb(0xfe389e09) = CONST 
    0xc0: vc0 = EQ vbb(0xfe389e09), v35
    0x14218: v14218(0x1ce18) = CONST 
    0x14238: JUMPI v14218(0x1ce18), vc0

    Begin block 0x14c18
    prev=[0x0, 0xba], succ=[]
    =================================
    0x14c38: v14c38(0xc5) = CONST 
    0x14c58: CALLPRIVATE v14c38(0xc5)

    Begin block 0x1ce18
    prev=[0xba], succ=[]
    =================================
    0x1ce38: v1ce38(0x64c) = CONST 
    0x1ce58: CALLPRIVATE v1ce38(0x64c)

    Begin block 0x1c418
    prev=[0xaf], succ=[]
    =================================
    0x1c438: v1c438(0x61f) = CONST 
    0x1c458: CALLPRIVATE v1c438(0x61f)

    Begin block 0x1ba18
    prev=[0xa4], succ=[]
    =================================
    0x1ba38: v1ba38(0x5f2) = CONST 
    0x1ba58: CALLPRIVATE v1ba38(0x5f2)

    Begin block 0x1b018
    prev=[0x99], succ=[]
    =================================
    0x1b038: v1b038(0x5b2) = CONST 
    0x1b058: CALLPRIVATE v1b038(0x5b2)

    Begin block 0x1a618
    prev=[0x8e], succ=[]
    =================================
    0x1a638: v1a638(0x577) = CONST 
    0x1a658: CALLPRIVATE v1a638(0x577)

    Begin block 0x19c18
    prev=[0x83], succ=[]
    =================================
    0x19c38: v19c38(0x537) = CONST 
    0x19c58: CALLPRIVATE v19c38(0x537)

    Begin block 0x19218
    prev=[0x78], succ=[]
    =================================
    0x19238: v19238(0x4e2) = CONST 
    0x19258: CALLPRIVATE v19238(0x4e2)

    Begin block 0x18818
    prev=[0x6d], succ=[]
    =================================
    0x18838: v18838(0x4b5) = CONST 
    0x18858: CALLPRIVATE v18838(0x4b5)

    Begin block 0x17e18
    prev=[0x62], succ=[]
    =================================
    0x17e38: v17e38(0x48c) = CONST 
    0x17e58: CALLPRIVATE v17e38(0x48c)

    Begin block 0x17418
    prev=[0x57], succ=[]
    =================================
    0x17438: v17438(0x463) = CONST 
    0x17458: CALLPRIVATE v17438(0x463)

    Begin block 0x16a18
    prev=[0x4c], succ=[]
    =================================
    0x16a38: v16a38(0x436) = CONST 
    0x16a58: CALLPRIVATE v16a38(0x436)

    Begin block 0x16018
    prev=[0x41], succ=[]
    =================================
    0x16038: v16038(0x409) = CONST 
    0x16058: CALLPRIVATE v16038(0x409)

    Begin block 0x15618
    prev=[0xd], succ=[]
    =================================
    0x15638: v15638(0x3b4) = CONST 
    0x15658: CALLPRIVATE v15638(0x3b4)

}

function creator()() public {
    Begin block 0x3b4
    prev=[], succ=[0x3bb, 0x3bf]
    =================================
    0x3b5: v3b5 = CALLVALUE 
    0x3b6: v3b6 = ISZERO v3b5
    0x3b7: v3b7(0x3bf) = CONST 
    0x3ba: JUMPI v3b7(0x3bf), v3b6

    Begin block 0x3bb
    prev=[0x3b4], succ=[]
    =================================
    0x3bb: v3bb(0x0) = CONST 
    0x3be: REVERT v3bb(0x0), v3bb(0x0)

    Begin block 0x3bf
    prev=[0x3b4], succ=[0x6e6]
    =================================
    0x3c0: v3c0(0x3c7) = CONST 
    0x3c3: v3c3(0x6e6) = CONST 
    0x3c6: JUMP v3c3(0x6e6)

    Begin block 0x6e6
    prev=[0x3bf], succ=[0x3c7]
    =================================
    0x6e7: v6e7(0x1) = CONST 
    0x6e9: v6e9(0x0) = CONST 
    0x6ec: v6ec = SLOAD v6e7(0x1)
    0x6ee: v6ee(0x100) = CONST 
    0x6f1: v6f1(0x1) = EXP v6ee(0x100), v6e9(0x0)
    0x6f3: v6f3 = DIV v6ec, v6f1(0x1)
    0x6f4: v6f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x709: v709 = AND v6f4(0xffffffffffffffffffffffffffffffffffffffff), v6f3
    0x70b: JUMP v3c0(0x3c7)

    Begin block 0x3c7
    prev=[0x6e6], succ=[]
    =================================
    0x3c8: v3c8(0x40) = CONST 
    0x3ca: v3ca = MLOAD v3c8(0x40)
    0x3cd: v3cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e2: v3e2 = AND v3cd(0xffffffffffffffffffffffffffffffffffffffff), v709
    0x3e3: v3e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3f8: v3f8 = AND v3e3(0xffffffffffffffffffffffffffffffffffffffff), v3e2
    0x3fa: MSTORE v3ca, v3f8
    0x3fb: v3fb(0x20) = CONST 
    0x3fd: v3fd = ADD v3fb(0x20), v3ca
    0x401: v401(0x40) = CONST 
    0x403: v403 = MLOAD v401(0x40)
    0x406: v406 = SUB v3fd, v403
    0x408: RETURN v403, v406

}

function exchangeState()() public {
    Begin block 0x409
    prev=[], succ=[0x410, 0x414]
    =================================
    0x40a: v40a = CALLVALUE 
    0x40b: v40b = ISZERO v40a
    0x40c: v40c(0x414) = CONST 
    0x40f: JUMPI v40c(0x414), v40b

    Begin block 0x410
    prev=[0x409], succ=[]
    =================================
    0x410: v410(0x0) = CONST 
    0x413: REVERT v410(0x0), v410(0x0)

    Begin block 0x414
    prev=[0x409], succ=[0x70c]
    =================================
    0x415: v415(0x41c) = CONST 
    0x418: v418(0x70c) = CONST 
    0x41b: JUMP v418(0x70c)

    Begin block 0x70c
    prev=[0x414], succ=[0x41c]
    =================================
    0x70d: v70d(0x2) = CONST 
    0x70f: v70f(0x14) = CONST 
    0x712: v712 = SLOAD v70d(0x2)
    0x714: v714(0x100) = CONST 
    0x717: v717(0x10000000000000000000000000000000000000000) = EXP v714(0x100), v70f(0x14)
    0x719: v719 = DIV v712, v717(0x10000000000000000000000000000000000000000)
    0x71a: v71a(0xff) = CONST 
    0x71c: v71c = AND v71a(0xff), v719
    0x71e: JUMP v415(0x41c)

    Begin block 0x41c
    prev=[0x70c], succ=[]
    =================================
    0x41d: v41d(0x40) = CONST 
    0x41f: v41f = MLOAD v41d(0x40)
    0x422: v422 = ISZERO v71c
    0x423: v423 = ISZERO v422
    0x424: v424 = ISZERO v423
    0x425: v425 = ISZERO v424
    0x427: MSTORE v41f, v425
    0x428: v428(0x20) = CONST 
    0x42a: v42a = ADD v428(0x20), v41f
    0x42e: v42e(0x40) = CONST 
    0x430: v430 = MLOAD v42e(0x40)
    0x433: v433 = SUB v42a, v430
    0x435: RETURN v430, v433

}

function drainEther()() public {
    Begin block 0x436
    prev=[], succ=[0x43d, 0x441]
    =================================
    0x437: v437 = CALLVALUE 
    0x438: v438 = ISZERO v437
    0x439: v439(0x441) = CONST 
    0x43c: JUMPI v439(0x441), v438

    Begin block 0x43d
    prev=[0x436], succ=[]
    =================================
    0x43d: v43d(0x0) = CONST 
    0x440: REVERT v43d(0x0), v43d(0x0)

    Begin block 0x441
    prev=[0x436], succ=[0x449]
    =================================
    0x442: v442(0x449) = CONST 
    0x445: v445(0x71f) = CONST 
    0x448: v448_0 = CALLPRIVATE v445(0x71f), v442(0x449)

    Begin block 0x449
    prev=[0x441], succ=[]
    =================================
    0x44a: v44a(0x40) = CONST 
    0x44c: v44c = MLOAD v44a(0x40)
    0x44f: v44f = ISZERO v448_0
    0x450: v450 = ISZERO v44f
    0x451: v451 = ISZERO v450
    0x452: v452 = ISZERO v451
    0x454: MSTORE v44c, v452
    0x455: v455(0x20) = CONST 
    0x457: v457 = ADD v455(0x20), v44c
    0x45b: v45b(0x40) = CONST 
    0x45d: v45d = MLOAD v45b(0x40)
    0x460: v460 = SUB v457, v45d
    0x462: RETURN v45d, v460

}

function multiplier()() public {
    Begin block 0x463
    prev=[], succ=[0x46a, 0x46e]
    =================================
    0x464: v464 = CALLVALUE 
    0x465: v465 = ISZERO v464
    0x466: v466(0x46e) = CONST 
    0x469: JUMPI v466(0x46e), v465

    Begin block 0x46a
    prev=[0x463], succ=[]
    =================================
    0x46a: v46a(0x0) = CONST 
    0x46d: REVERT v46a(0x0), v46a(0x0)

    Begin block 0x46e
    prev=[0x463], succ=[0x86b]
    =================================
    0x46f: v46f(0x476) = CONST 
    0x472: v472(0x86b) = CONST 
    0x475: JUMP v472(0x86b)

    Begin block 0x86b
    prev=[0x46e], succ=[0x476]
    =================================
    0x86c: v86c(0x3) = CONST 
    0x86e: v86e = SLOAD v86c(0x3)
    0x870: JUMP v46f(0x476)

    Begin block 0x476
    prev=[0x86b], succ=[]
    =================================
    0x477: v477(0x40) = CONST 
    0x479: v479 = MLOAD v477(0x40)
    0x47d: MSTORE v479, v86e
    0x47e: v47e(0x20) = CONST 
    0x480: v480 = ADD v47e(0x20), v479
    0x484: v484(0x40) = CONST 
    0x486: v486 = MLOAD v484(0x40)
    0x489: v489 = SUB v480, v486
    0x48b: RETURN v486, v489

}

function priceInWei()() public {
    Begin block 0x48c
    prev=[], succ=[0x493, 0x497]
    =================================
    0x48d: v48d = CALLVALUE 
    0x48e: v48e = ISZERO v48d
    0x48f: v48f(0x497) = CONST 
    0x492: JUMPI v48f(0x497), v48e

    Begin block 0x493
    prev=[0x48c], succ=[]
    =================================
    0x493: v493(0x0) = CONST 
    0x496: REVERT v493(0x0), v493(0x0)

    Begin block 0x497
    prev=[0x48c], succ=[0x871]
    =================================
    0x498: v498(0x49f) = CONST 
    0x49b: v49b(0x871) = CONST 
    0x49e: JUMP v49b(0x871)

    Begin block 0x871
    prev=[0x497], succ=[0x49f]
    =================================
    0x872: v872(0x0) = CONST 
    0x874: v874 = SLOAD v872(0x0)
    0x876: JUMP v498(0x49f)

    Begin block 0x49f
    prev=[0x871], succ=[]
    =================================
    0x4a0: v4a0(0x40) = CONST 
    0x4a2: v4a2 = MLOAD v4a0(0x40)
    0x4a6: MSTORE v4a2, v874
    0x4a7: v4a7(0x20) = CONST 
    0x4a9: v4a9 = ADD v4a7(0x20), v4a2
    0x4ad: v4ad(0x40) = CONST 
    0x4af: v4af = MLOAD v4ad(0x40)
    0x4b2: v4b2 = SUB v4a9, v4af
    0x4b4: RETURN v4af, v4b2

}

function startExchange()() public {
    Begin block 0x4b5
    prev=[], succ=[0x4bc, 0x4c0]
    =================================
    0x4b6: v4b6 = CALLVALUE 
    0x4b7: v4b7 = ISZERO v4b6
    0x4b8: v4b8(0x4c0) = CONST 
    0x4bb: JUMPI v4b8(0x4c0), v4b7

    Begin block 0x4bc
    prev=[0x4b5], succ=[]
    =================================
    0x4bc: v4bc(0x0) = CONST 
    0x4bf: REVERT v4bc(0x0), v4bc(0x0)

    Begin block 0x4c0
    prev=[0x4b5], succ=[0x877]
    =================================
    0x4c1: v4c1(0x4c8) = CONST 
    0x4c4: v4c4(0x877) = CONST 
    0x4c7: JUMP v4c4(0x877)

    Begin block 0x877
    prev=[0x4c0], succ=[0x8d1, 0x8d5]
    =================================
    0x878: v878(0x0) = CONST 
    0x87a: v87a(0x1) = CONST 
    0x87c: v87c(0x0) = CONST 
    0x87f: v87f = SLOAD v87a(0x1)
    0x881: v881(0x100) = CONST 
    0x884: v884(0x1) = EXP v881(0x100), v87c(0x0)
    0x886: v886 = DIV v87f, v884(0x1)
    0x887: v887(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89c: v89c = AND v887(0xffffffffffffffffffffffffffffffffffffffff), v886
    0x89d: v89d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b2: v8b2 = AND v89d(0xffffffffffffffffffffffffffffffffffffffff), v89c
    0x8b3: v8b3 = CALLER 
    0x8b4: v8b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c9: v8c9 = AND v8b4(0xffffffffffffffffffffffffffffffffffffffff), v8b3
    0x8ca: v8ca = EQ v8c9, v8b2
    0x8cb: v8cb = ISZERO v8ca
    0x8cc: v8cc = ISZERO v8cb
    0x8cd: v8cd(0x8d5) = CONST 
    0x8d0: JUMPI v8cd(0x8d5), v8cc

    Begin block 0x8d1
    prev=[0x877], succ=[]
    =================================
    0x8d1: v8d1(0x0) = CONST 
    0x8d4: REVERT v8d1(0x0), v8d1(0x0)

    Begin block 0x8d5
    prev=[0x877], succ=[0x4c8]
    =================================
    0x8d6: v8d6(0x1) = CONST 
    0x8d8: v8d8(0x2) = CONST 
    0x8da: v8da(0x14) = CONST 
    0x8dc: v8dc(0x100) = CONST 
    0x8df: v8df(0x10000000000000000000000000000000000000000) = EXP v8dc(0x100), v8da(0x14)
    0x8e1: v8e1 = SLOAD v8d8(0x2)
    0x8e3: v8e3(0xff) = CONST 
    0x8e5: v8e5(0xff0000000000000000000000000000000000000000) = MUL v8e3(0xff), v8df(0x10000000000000000000000000000000000000000)
    0x8e6: v8e6(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v8e5(0xff0000000000000000000000000000000000000000)
    0x8e7: v8e7 = AND v8e6(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v8e1
    0x8ea: v8ea(0x0) = ISZERO v8d6(0x1)
    0x8eb: v8eb(0x1) = ISZERO v8ea(0x0)
    0x8ec: v8ec(0x10000000000000000000000000000000000000000) = MUL v8eb(0x1), v8df(0x10000000000000000000000000000000000000000)
    0x8ed: v8ed = OR v8ec(0x10000000000000000000000000000000000000000), v8e7
    0x8ef: SSTORE v8d8(0x2), v8ed
    0x8f1: v8f1(0x1) = CONST 
    0x8f6: JUMP v4c1(0x4c8)

    Begin block 0x4c8
    prev=[0x8d5], succ=[]
    =================================
    0x4c9: v4c9(0x40) = CONST 
    0x4cb: v4cb = MLOAD v4c9(0x40)
    0x4ce: v4ce = ISZERO v8f1(0x1)
    0x4cf: v4cf = ISZERO v4ce
    0x4d0: v4d0 = ISZERO v4cf
    0x4d1: v4d1 = ISZERO v4d0
    0x4d3: MSTORE v4cb, v4d1
    0x4d4: v4d4(0x20) = CONST 
    0x4d6: v4d6 = ADD v4d4(0x20), v4cb
    0x4da: v4da(0x40) = CONST 
    0x4dc: v4dc = MLOAD v4da(0x40)
    0x4df: v4df = SUB v4d6, v4dc
    0x4e1: RETURN v4dc, v4df

}

function tokenExchanged()() public {
    Begin block 0x4e2
    prev=[], succ=[0x4e9, 0x4ed]
    =================================
    0x4e3: v4e3 = CALLVALUE 
    0x4e4: v4e4 = ISZERO v4e3
    0x4e5: v4e5(0x4ed) = CONST 
    0x4e8: JUMPI v4e5(0x4ed), v4e4

    Begin block 0x4e9
    prev=[0x4e2], succ=[]
    =================================
    0x4e9: v4e9(0x0) = CONST 
    0x4ec: REVERT v4e9(0x0), v4e9(0x0)

    Begin block 0x4ed
    prev=[0x4e2], succ=[0x8f7]
    =================================
    0x4ee: v4ee(0x4f5) = CONST 
    0x4f1: v4f1(0x8f7) = CONST 
    0x4f4: JUMP v4f1(0x8f7)

    Begin block 0x8f7
    prev=[0x4ed], succ=[0x4f5]
    =================================
    0x8f8: v8f8(0x2) = CONST 
    0x8fa: v8fa(0x0) = CONST 
    0x8fd: v8fd = SLOAD v8f8(0x2)
    0x8ff: v8ff(0x100) = CONST 
    0x902: v902(0x1) = EXP v8ff(0x100), v8fa(0x0)
    0x904: v904 = DIV v8fd, v902(0x1)
    0x905: v905(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91a: v91a = AND v905(0xffffffffffffffffffffffffffffffffffffffff), v904
    0x91c: JUMP v4ee(0x4f5)

    Begin block 0x4f5
    prev=[0x8f7], succ=[]
    =================================
    0x4f6: v4f6(0x40) = CONST 
    0x4f8: v4f8 = MLOAD v4f6(0x40)
    0x4fb: v4fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x510: v510 = AND v4fb(0xffffffffffffffffffffffffffffffffffffffff), v91a
    0x511: v511(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x526: v526 = AND v511(0xffffffffffffffffffffffffffffffffffffffff), v510
    0x528: MSTORE v4f8, v526
    0x529: v529(0x20) = CONST 
    0x52b: v52b = ADD v529(0x20), v4f8
    0x52f: v52f(0x40) = CONST 
    0x531: v531 = MLOAD v52f(0x40)
    0x534: v534 = SUB v52b, v531
    0x536: RETURN v531, v534

}

function safeDiv(uint256,uint256)() public {
    Begin block 0x537
    prev=[], succ=[0x53e, 0x542]
    =================================
    0x538: v538 = CALLVALUE 
    0x539: v539 = ISZERO v538
    0x53a: v53a(0x542) = CONST 
    0x53d: JUMPI v53a(0x542), v539

    Begin block 0x53e
    prev=[0x537], succ=[]
    =================================
    0x53e: v53e(0x0) = CONST 
    0x541: REVERT v53e(0x0), v53e(0x0)

    Begin block 0x542
    prev=[0x537], succ=[0x561]
    =================================
    0x543: v543(0x561) = CONST 
    0x546: v546(0x4) = CONST 
    0x54a: v54a = CALLDATALOAD v546(0x4)
    0x54c: v54c(0x20) = CONST 
    0x54e: v54e(0x24) = ADD v54c(0x20), v546(0x4)
    0x553: v553 = CALLDATALOAD v54e(0x24)
    0x555: v555(0x20) = CONST 
    0x557: v557(0x44) = ADD v555(0x20), v54e(0x24)
    0x55d: v55d(0x69f) = CONST 
    0x560: v560_0 = CALLPRIVATE v55d(0x69f), v553, v54a, v543(0x561)

    Begin block 0x561
    prev=[0x542], succ=[]
    =================================
    0x562: v562(0x40) = CONST 
    0x564: v564 = MLOAD v562(0x40)
    0x568: MSTORE v564, v560_0
    0x569: v569(0x20) = CONST 
    0x56b: v56b = ADD v569(0x20), v564
    0x56f: v56f(0x40) = CONST 
    0x571: v571 = MLOAD v56f(0x40)
    0x574: v574 = SUB v56b, v571
    0x576: RETURN v571, v574

}

function setTokenPriceInWei(uint256)() public {
    Begin block 0x577
    prev=[], succ=[0x57e, 0x582]
    =================================
    0x578: v578 = CALLVALUE 
    0x579: v579 = ISZERO v578
    0x57a: v57a(0x582) = CONST 
    0x57d: JUMPI v57a(0x582), v579

    Begin block 0x57e
    prev=[0x577], succ=[]
    =================================
    0x57e: v57e(0x0) = CONST 
    0x581: REVERT v57e(0x0), v57e(0x0)

    Begin block 0x582
    prev=[0x577], succ=[0x91d]
    =================================
    0x583: v583(0x598) = CONST 
    0x586: v586(0x4) = CONST 
    0x58a: v58a = CALLDATALOAD v586(0x4)
    0x58c: v58c(0x20) = CONST 
    0x58e: v58e(0x24) = ADD v58c(0x20), v586(0x4)
    0x594: v594(0x91d) = CONST 
    0x597: JUMP v594(0x91d)

    Begin block 0x91d
    prev=[0x582], succ=[0x977, 0x97b]
    =================================
    0x91e: v91e(0x0) = CONST 
    0x920: v920(0x1) = CONST 
    0x922: v922(0x0) = CONST 
    0x925: v925 = SLOAD v920(0x1)
    0x927: v927(0x100) = CONST 
    0x92a: v92a(0x1) = EXP v927(0x100), v922(0x0)
    0x92c: v92c = DIV v925, v92a(0x1)
    0x92d: v92d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x942: v942 = AND v92d(0xffffffffffffffffffffffffffffffffffffffff), v92c
    0x943: v943(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x958: v958 = AND v943(0xffffffffffffffffffffffffffffffffffffffff), v942
    0x959: v959 = CALLER 
    0x95a: v95a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96f: v96f = AND v95a(0xffffffffffffffffffffffffffffffffffffffff), v959
    0x970: v970 = EQ v96f, v958
    0x971: v971 = ISZERO v970
    0x972: v972 = ISZERO v971
    0x973: v973(0x97b) = CONST 
    0x976: JUMPI v973(0x97b), v972

    Begin block 0x977
    prev=[0x91d], succ=[]
    =================================
    0x977: v977(0x0) = CONST 
    0x97a: REVERT v977(0x0), v977(0x0)

    Begin block 0x97b
    prev=[0x91d], succ=[0x993, 0x997]
    =================================
    0x97c: v97c(0x2) = CONST 
    0x97e: v97e(0x14) = CONST 
    0x981: v981 = SLOAD v97c(0x2)
    0x983: v983(0x100) = CONST 
    0x986: v986(0x10000000000000000000000000000000000000000) = EXP v983(0x100), v97e(0x14)
    0x988: v988 = DIV v981, v986(0x10000000000000000000000000000000000000000)
    0x989: v989(0xff) = CONST 
    0x98b: v98b = AND v989(0xff), v988
    0x98c: v98c = ISZERO v98b
    0x98d: v98d = ISZERO v98c
    0x98e: v98e = ISZERO v98d
    0x98f: v98f(0x997) = CONST 
    0x992: JUMPI v98f(0x997), v98e

    Begin block 0x993
    prev=[0x97b], succ=[]
    =================================
    0x993: v993(0x0) = CONST 
    0x996: REVERT v993(0x0), v993(0x0)

    Begin block 0x997
    prev=[0x97b], succ=[0x598]
    =================================
    0x999: v999(0x0) = CONST 
    0x99d: SSTORE v999(0x0), v58a
    0x99f: v99f(0x1) = CONST 
    0x9a6: JUMP v583(0x598)

    Begin block 0x598
    prev=[0x997], succ=[]
    =================================
    0x599: v599(0x40) = CONST 
    0x59b: v59b = MLOAD v599(0x40)
    0x59e: v59e = ISZERO v99f(0x1)
    0x59f: v59f = ISZERO v59e
    0x5a0: v5a0 = ISZERO v59f
    0x5a1: v5a1 = ISZERO v5a0
    0x5a3: MSTORE v59b, v5a1
    0x5a4: v5a4(0x20) = CONST 
    0x5a6: v5a6 = ADD v5a4(0x20), v59b
    0x5aa: v5aa(0x40) = CONST 
    0x5ac: v5ac = MLOAD v5aa(0x40)
    0x5af: v5af = SUB v5a6, v5ac
    0x5b1: RETURN v5ac, v5af

}

function safeMul(uint256,uint256)() public {
    Begin block 0x5b2
    prev=[], succ=[0x5b9, 0x5bd]
    =================================
    0x5b3: v5b3 = CALLVALUE 
    0x5b4: v5b4 = ISZERO v5b3
    0x5b5: v5b5(0x5bd) = CONST 
    0x5b8: JUMPI v5b5(0x5bd), v5b4

    Begin block 0x5b9
    prev=[0x5b2], succ=[]
    =================================
    0x5b9: v5b9(0x0) = CONST 
    0x5bc: REVERT v5b9(0x0), v5b9(0x0)

    Begin block 0x5bd
    prev=[0x5b2], succ=[0x5dc]
    =================================
    0x5be: v5be(0x5dc) = CONST 
    0x5c1: v5c1(0x4) = CONST 
    0x5c5: v5c5 = CALLDATALOAD v5c1(0x4)
    0x5c7: v5c7(0x20) = CONST 
    0x5c9: v5c9(0x24) = ADD v5c7(0x20), v5c1(0x4)
    0x5ce: v5ce = CALLDATALOAD v5c9(0x24)
    0x5d0: v5d0(0x20) = CONST 
    0x5d2: v5d2(0x44) = ADD v5d0(0x20), v5c9(0x24)
    0x5d8: v5d8(0x661) = CONST 
    0x5db: v5db_0 = CALLPRIVATE v5d8(0x661), v5ce, v5c5, v5be(0x5dc)

    Begin block 0x5dc
    prev=[0x5bd], succ=[]
    =================================
    0x5dd: v5dd(0x40) = CONST 
    0x5df: v5df = MLOAD v5dd(0x40)
    0x5e3: MSTORE v5df, v5db_0
    0x5e4: v5e4(0x20) = CONST 
    0x5e6: v5e6 = ADD v5e4(0x20), v5df
    0x5ea: v5ea(0x40) = CONST 
    0x5ec: v5ec = MLOAD v5ea(0x40)
    0x5ef: v5ef = SUB v5e6, v5ec
    0x5f1: RETURN v5ec, v5ef

}

function stopExchange()() public {
    Begin block 0x5f2
    prev=[], succ=[0x5f9, 0x5fd]
    =================================
    0x5f3: v5f3 = CALLVALUE 
    0x5f4: v5f4 = ISZERO v5f3
    0x5f5: v5f5(0x5fd) = CONST 
    0x5f8: JUMPI v5f5(0x5fd), v5f4

    Begin block 0x5f9
    prev=[0x5f2], succ=[]
    =================================
    0x5f9: v5f9(0x0) = CONST 
    0x5fc: REVERT v5f9(0x0), v5f9(0x0)

    Begin block 0x5fd
    prev=[0x5f2], succ=[0x9a7]
    =================================
    0x5fe: v5fe(0x605) = CONST 
    0x601: v601(0x9a7) = CONST 
    0x604: JUMP v601(0x9a7)

    Begin block 0x9a7
    prev=[0x5fd], succ=[0xa01, 0xa05]
    =================================
    0x9a8: v9a8(0x0) = CONST 
    0x9aa: v9aa(0x1) = CONST 
    0x9ac: v9ac(0x0) = CONST 
    0x9af: v9af = SLOAD v9aa(0x1)
    0x9b1: v9b1(0x100) = CONST 
    0x9b4: v9b4(0x1) = EXP v9b1(0x100), v9ac(0x0)
    0x9b6: v9b6 = DIV v9af, v9b4(0x1)
    0x9b7: v9b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9cc: v9cc = AND v9b7(0xffffffffffffffffffffffffffffffffffffffff), v9b6
    0x9cd: v9cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e2: v9e2 = AND v9cd(0xffffffffffffffffffffffffffffffffffffffff), v9cc
    0x9e3: v9e3 = CALLER 
    0x9e4: v9e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f9: v9f9 = AND v9e4(0xffffffffffffffffffffffffffffffffffffffff), v9e3
    0x9fa: v9fa = EQ v9f9, v9e2
    0x9fb: v9fb = ISZERO v9fa
    0x9fc: v9fc = ISZERO v9fb
    0x9fd: v9fd(0xa05) = CONST 
    0xa00: JUMPI v9fd(0xa05), v9fc

    Begin block 0xa01
    prev=[0x9a7], succ=[]
    =================================
    0xa01: va01(0x0) = CONST 
    0xa04: REVERT va01(0x0), va01(0x0)

    Begin block 0xa05
    prev=[0x9a7], succ=[0x605]
    =================================
    0xa06: va06(0x0) = CONST 
    0xa08: va08(0x2) = CONST 
    0xa0a: va0a(0x14) = CONST 
    0xa0c: va0c(0x100) = CONST 
    0xa0f: va0f(0x10000000000000000000000000000000000000000) = EXP va0c(0x100), va0a(0x14)
    0xa11: va11 = SLOAD va08(0x2)
    0xa13: va13(0xff) = CONST 
    0xa15: va15(0xff0000000000000000000000000000000000000000) = MUL va13(0xff), va0f(0x10000000000000000000000000000000000000000)
    0xa16: va16(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT va15(0xff0000000000000000000000000000000000000000)
    0xa17: va17 = AND va16(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), va11
    0xa1a: va1a(0x1) = ISZERO va06(0x0)
    0xa1b: va1b(0x0) = ISZERO va1a(0x1)
    0xa1c: va1c(0x0) = MUL va1b(0x0), va0f(0x10000000000000000000000000000000000000000)
    0xa1d: va1d = OR va1c(0x0), va17
    0xa1f: SSTORE va08(0x2), va1d
    0xa21: va21(0x1) = CONST 
    0xa26: JUMP v5fe(0x605)

    Begin block 0x605
    prev=[0xa05], succ=[]
    =================================
    0x606: v606(0x40) = CONST 
    0x608: v608 = MLOAD v606(0x40)
    0x60b: v60b = ISZERO va21(0x1)
    0x60c: v60c = ISZERO v60b
    0x60d: v60d = ISZERO v60c
    0x60e: v60e = ISZERO v60d
    0x610: MSTORE v608, v60e
    0x611: v611(0x20) = CONST 
    0x613: v613 = ADD v611(0x20), v608
    0x617: v617(0x40) = CONST 
    0x619: v619 = MLOAD v617(0x40)
    0x61c: v61c = SUB v613, v619
    0x61e: RETURN v619, v61c

}

function drainTokens()() public {
    Begin block 0x61f
    prev=[], succ=[0x626, 0x62a]
    =================================
    0x620: v620 = CALLVALUE 
    0x621: v621 = ISZERO v620
    0x622: v622(0x62a) = CONST 
    0x625: JUMPI v622(0x62a), v621

    Begin block 0x626
    prev=[0x61f], succ=[]
    =================================
    0x626: v626(0x0) = CONST 
    0x629: REVERT v626(0x0), v626(0x0)

    Begin block 0x62a
    prev=[0x61f], succ=[0x632]
    =================================
    0x62b: v62b(0x632) = CONST 
    0x62e: v62e(0xa27) = CONST 
    0x631: v631_0 = CALLPRIVATE v62e(0xa27), v62b(0x632)

    Begin block 0x632
    prev=[0x62a], succ=[]
    =================================
    0x633: v633(0x40) = CONST 
    0x635: v635 = MLOAD v633(0x40)
    0x638: v638 = ISZERO v631_0
    0x639: v639 = ISZERO v638
    0x63a: v63a = ISZERO v639
    0x63b: v63b = ISZERO v63a
    0x63d: MSTORE v635, v63b
    0x63e: v63e(0x20) = CONST 
    0x640: v640 = ADD v63e(0x20), v635
    0x644: v644(0x40) = CONST 
    0x646: v646 = MLOAD v644(0x40)
    0x649: v649 = SUB v640, v646
    0x64b: RETURN v646, v649

}

function removeContract()() public {
    Begin block 0x64c
    prev=[], succ=[0x653, 0x657]
    =================================
    0x64d: v64d = CALLVALUE 
    0x64e: v64e = ISZERO v64d
    0x64f: v64f(0x657) = CONST 
    0x652: JUMPI v64f(0x657), v64e

    Begin block 0x653
    prev=[0x64c], succ=[]
    =================================
    0x653: v653(0x0) = CONST 
    0x656: REVERT v653(0x0), v653(0x0)

    Begin block 0x657
    prev=[0x64c], succ=[0xcee]
    =================================
    0x658: v658(0x65f) = CONST 
    0x65b: v65b(0xcee) = CONST 
    0x65e: JUMP v65b(0xcee)

    Begin block 0xcee
    prev=[0x657], succ=[0xd46, 0xd4a]
    =================================
    0xcef: vcef(0x1) = CONST 
    0xcf1: vcf1(0x0) = CONST 
    0xcf4: vcf4 = SLOAD vcef(0x1)
    0xcf6: vcf6(0x100) = CONST 
    0xcf9: vcf9(0x1) = EXP vcf6(0x100), vcf1(0x0)
    0xcfb: vcfb = DIV vcf4, vcf9(0x1)
    0xcfc: vcfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd11: vd11 = AND vcfc(0xffffffffffffffffffffffffffffffffffffffff), vcfb
    0xd12: vd12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd27: vd27 = AND vd12(0xffffffffffffffffffffffffffffffffffffffff), vd11
    0xd28: vd28 = CALLER 
    0xd29: vd29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd3e: vd3e = AND vd29(0xffffffffffffffffffffffffffffffffffffffff), vd28
    0xd3f: vd3f = EQ vd3e, vd27
    0xd40: vd40 = ISZERO vd3f
    0xd41: vd41 = ISZERO vd40
    0xd42: vd42(0xd4a) = CONST 
    0xd45: JUMPI vd42(0xd4a), vd41

    Begin block 0xd46
    prev=[0xcee], succ=[]
    =================================
    0xd46: vd46(0x0) = CONST 
    0xd49: REVERT vd46(0x0), vd46(0x0)

    Begin block 0xd4a
    prev=[0xcee], succ=[0xd62, 0xd66]
    =================================
    0xd4b: vd4b(0x2) = CONST 
    0xd4d: vd4d(0x14) = CONST 
    0xd50: vd50 = SLOAD vd4b(0x2)
    0xd52: vd52(0x100) = CONST 
    0xd55: vd55(0x10000000000000000000000000000000000000000) = EXP vd52(0x100), vd4d(0x14)
    0xd57: vd57 = DIV vd50, vd55(0x10000000000000000000000000000000000000000)
    0xd58: vd58(0xff) = CONST 
    0xd5a: vd5a = AND vd58(0xff), vd57
    0xd5b: vd5b = ISZERO vd5a
    0xd5c: vd5c = ISZERO vd5b
    0xd5d: vd5d = ISZERO vd5c
    0xd5e: vd5e(0xd66) = CONST 
    0xd61: JUMPI vd5e(0xd66), vd5d

    Begin block 0xd62
    prev=[0xd4a], succ=[]
    =================================
    0xd62: vd62(0x0) = CONST 
    0xd65: REVERT vd62(0x0), vd62(0x0)

    Begin block 0xd66
    prev=[0xd4a], succ=[]
    =================================
    0xd67: vd67 = CALLER 
    0xd68: vd68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd7d: vd7d = AND vd68(0xffffffffffffffffffffffffffffffffffffffff), vd67
    0xd7e: SELFDESTRUCT vd7d

}

function 0x661(v661arg0, v661arg1, v661arg2) private {
    Begin block 0x661
    prev=[], succ=[0x66e, 0x676]
    =================================
    0x662: v662(0x0) = CONST 
    0x665: v665(0x0) = CONST 
    0x668: v668 = EQ v661arg1, v665(0x0)
    0x669: v669 = ISZERO v668
    0x66a: v66a(0x676) = CONST 
    0x66d: JUMPI v66a(0x676), v669

    Begin block 0x66e
    prev=[0x661], succ=[0x5f48]
    =================================
    0x66e: v66e(0x0) = CONST 
    0x672: v672(0x5f48) = CONST 
    0x675: JUMP v672(0x5f48)

    Begin block 0x5f48
    prev=[0x66e], succ=[]
    =================================
    0x5f4e: RETURNPRIVATE v661arg2, v66e(0x0)

    Begin block 0x676
    prev=[0x661], succ=[0x686, 0x687]
    =================================
    0x679: v679 = MUL v661arg1, v661arg0
    0x680: v680 = ISZERO v661arg1
    0x681: v681 = ISZERO v680
    0x682: v682(0x687) = CONST 
    0x685: JUMPI v682(0x687), v681

    Begin block 0x686
    prev=[0x676], succ=[]
    =================================
    0x686: THROW 

    Begin block 0x687
    prev=[0x676], succ=[0x690, 0x694]
    =================================
    0x688: v688 = DIV v679, v661arg1
    0x689: v689 = EQ v688, v661arg0
    0x68a: v68a = ISZERO v689
    0x68b: v68b = ISZERO v68a
    0x68c: v68c(0x694) = CONST 
    0x68f: JUMPI v68c(0x694), v68b

    Begin block 0x690
    prev=[0x687], succ=[]
    =================================
    0x690: v690(0x0) = CONST 
    0x693: REVERT v690(0x0), v690(0x0)

    Begin block 0x694
    prev=[0x687], succ=[0x5fd4]
    =================================
    0x1b74: v1b74(0x5fd4) = CONST 
    0x1b94: JUMP v1b74(0x5fd4)

    Begin block 0x5fd4
    prev=[0x694], succ=[]
    =================================
    0x5fda: RETURNPRIVATE v661arg2, v679

}

function 0x69f(v69farg0, v69farg1, v69farg2) private {
    Begin block 0x69f
    prev=[], succ=[0x6ad, 0x6b1]
    =================================
    0x6a0: v6a0(0x0) = CONST 
    0x6a3: v6a3(0x0) = CONST 
    0x6a6: v6a6 = GT v69farg0, v6a3(0x0)
    0x6a7: v6a7 = ISZERO v6a6
    0x6a8: v6a8 = ISZERO v6a7
    0x6a9: v6a9(0x6b1) = CONST 
    0x6ac: JUMPI v6a9(0x6b1), v6a8

    Begin block 0x6ad
    prev=[0x69f], succ=[]
    =================================
    0x6ad: v6ad(0x0) = CONST 
    0x6b0: REVERT v6ad(0x0), v6ad(0x0)

    Begin block 0x6b1
    prev=[0x69f], succ=[0x6bb, 0x6bc]
    =================================
    0x6b5: v6b5 = ISZERO v69farg0
    0x6b6: v6b6 = ISZERO v6b5
    0x6b7: v6b7(0x6bc) = CONST 
    0x6ba: JUMPI v6b7(0x6bc), v6b6

    Begin block 0x6bb
    prev=[0x6b1], succ=[]
    =================================
    0x6bb: THROW 

    Begin block 0x6bc
    prev=[0x6b1], succ=[0x6c9, 0x6ca]
    =================================
    0x6bd: v6bd = DIV v69farg1, v69farg0
    0x6c3: v6c3 = ISZERO v69farg0
    0x6c4: v6c4 = ISZERO v6c3
    0x6c5: v6c5(0x6ca) = CONST 
    0x6c8: JUMPI v6c5(0x6ca), v6c4

    Begin block 0x6c9
    prev=[0x6bc], succ=[]
    =================================
    0x6c9: THROW 

    Begin block 0x6ca
    prev=[0x6bc], succ=[0x6d8, 0x6dc]
    =================================
    0x6cb: v6cb = MOD v69farg1, v69farg0
    0x6ce: v6ce = MUL v69farg0, v6bd
    0x6cf: v6cf = ADD v6ce, v6cb
    0x6d1: v6d1 = EQ v69farg1, v6cf
    0x6d2: v6d2 = ISZERO v6d1
    0x6d3: v6d3 = ISZERO v6d2
    0x6d4: v6d4(0x6dc) = CONST 
    0x6d7: JUMPI v6d4(0x6dc), v6d3

    Begin block 0x6d8
    prev=[0x6ca], succ=[]
    =================================
    0x6d8: v6d8(0x0) = CONST 
    0x6db: REVERT v6d8(0x0), v6d8(0x0)

    Begin block 0x6dc
    prev=[0x6ca], succ=[]
    =================================
    0x6e5: RETURNPRIVATE v69farg2, v6bd

}

function 0x71f(v71farg0) private {
    Begin block 0x71f
    prev=[], succ=[0x779, 0x77d]
    =================================
    0x720: v720(0x0) = CONST 
    0x722: v722(0x1) = CONST 
    0x724: v724(0x0) = CONST 
    0x727: v727 = SLOAD v722(0x1)
    0x729: v729(0x100) = CONST 
    0x72c: v72c(0x1) = EXP v729(0x100), v724(0x0)
    0x72e: v72e = DIV v727, v72c(0x1)
    0x72f: v72f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x744: v744 = AND v72f(0xffffffffffffffffffffffffffffffffffffffff), v72e
    0x745: v745(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75a: v75a = AND v745(0xffffffffffffffffffffffffffffffffffffffff), v744
    0x75b: v75b = CALLER 
    0x75c: v75c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x771: v771 = AND v75c(0xffffffffffffffffffffffffffffffffffffffff), v75b
    0x772: v772 = EQ v771, v75a
    0x773: v773 = ISZERO v772
    0x774: v774 = ISZERO v773
    0x775: v775(0x77d) = CONST 
    0x778: JUMPI v775(0x77d), v774

    Begin block 0x779
    prev=[0x71f], succ=[]
    =================================
    0x779: v779(0x0) = CONST 
    0x77c: REVERT v779(0x0), v779(0x0)

    Begin block 0x77d
    prev=[0x71f], succ=[0x795, 0x799]
    =================================
    0x77e: v77e(0x2) = CONST 
    0x780: v780(0x14) = CONST 
    0x783: v783 = SLOAD v77e(0x2)
    0x785: v785(0x100) = CONST 
    0x788: v788(0x10000000000000000000000000000000000000000) = EXP v785(0x100), v780(0x14)
    0x78a: v78a = DIV v783, v788(0x10000000000000000000000000000000000000000)
    0x78b: v78b(0xff) = CONST 
    0x78d: v78d = AND v78b(0xff), v78a
    0x78e: v78e = ISZERO v78d
    0x78f: v78f = ISZERO v78e
    0x790: v790 = ISZERO v78f
    0x791: v791(0x799) = CONST 
    0x794: JUMPI v791(0x799), v790

    Begin block 0x795
    prev=[0x77d], succ=[]
    =================================
    0x795: v795(0x0) = CONST 
    0x798: REVERT v795(0x0), v795(0x0)

    Begin block 0x799
    prev=[0x77d], succ=[0x80d, 0x863]
    =================================
    0x79a: v79a(0x1) = CONST 
    0x79c: v79c(0x0) = CONST 
    0x79f: v79f = SLOAD v79a(0x1)
    0x7a1: v7a1(0x100) = CONST 
    0x7a4: v7a4(0x1) = EXP v7a1(0x100), v79c(0x0)
    0x7a6: v7a6 = DIV v79f, v7a4(0x1)
    0x7a7: v7a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7bc: v7bc = AND v7a7(0xffffffffffffffffffffffffffffffffffffffff), v7a6
    0x7bd: v7bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d2: v7d2 = AND v7bd(0xffffffffffffffffffffffffffffffffffffffff), v7bc
    0x7d3: v7d3(0x8fc) = CONST 
    0x7d6: v7d6 = ADDRESS 
    0x7d7: v7d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ec: v7ec = AND v7d7(0xffffffffffffffffffffffffffffffffffffffff), v7d6
    0x7ed: v7ed = BALANCE v7ec
    0x7f0: v7f0 = ISZERO v7ed
    0x7f1: v7f1 = MUL v7f0, v7d3(0x8fc)
    0x7f3: v7f3(0x40) = CONST 
    0x7f5: v7f5 = MLOAD v7f3(0x40)
    0x7f6: v7f6(0x0) = CONST 
    0x7f8: v7f8(0x40) = CONST 
    0x7fa: v7fa = MLOAD v7f8(0x40)
    0x7fd: v7fd = SUB v7f5, v7fa
    0x802: v802 = CALL v7f1, v7d2, v7ed, v7fa, v7fd, v7fa, v7f6(0x0)
    0x808: v808 = ISZERO v802
    0x809: v809(0x863) = CONST 
    0x80c: JUMPI v809(0x863), v808

    Begin block 0x80d
    prev=[0x799], succ=[0x5f6e]
    =================================
    0x80d: v80d(0xcd639e6c9004b58476a66b3d69e887aac93116e060da7f653ded0827ab71e094) = CONST 
    0x82e: v82e = ADDRESS 
    0x82f: v82f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x844: v844 = AND v82f(0xffffffffffffffffffffffffffffffffffffffff), v82e
    0x845: v845 = BALANCE v844
    0x846: v846(0x40) = CONST 
    0x848: v848 = MLOAD v846(0x40)
    0x84c: MSTORE v848, v845
    0x84d: v84d(0x20) = CONST 
    0x84f: v84f = ADD v84d(0x20), v848
    0x853: v853(0x40) = CONST 
    0x855: v855 = MLOAD v853(0x40)
    0x858: v858 = SUB v84f, v855
    0x85a: LOG1 v855, v858, v80d(0xcd639e6c9004b58476a66b3d69e887aac93116e060da7f653ded0827ab71e094)
    0x85b: v85b(0x1) = CONST 
    0x85f: v85f(0x5f6e) = CONST 
    0x862: JUMP v85f(0x5f6e)

    Begin block 0x5f6e
    prev=[0x80d], succ=[]
    =================================
    0x5f70: RETURNPRIVATE v71farg0, v85b(0x1)

    Begin block 0x863
    prev=[0x799], succ=[0x5ffa]
    =================================
    0x864: v864(0x0) = CONST 
    0x2574: v2574(0x5ffa) = CONST 
    0x2594: JUMP v2574(0x5ffa)

    Begin block 0x5ffa
    prev=[0x863], succ=[]
    =================================
    0x5ffc: RETURNPRIVATE v71farg0, v864(0x0)

}

function 0xa27(va27arg0) private {
    Begin block 0xa27
    prev=[], succ=[0xa81, 0xa85]
    =================================
    0xa28: va28(0x0) = CONST 
    0xa2a: va2a(0x1) = CONST 
    0xa2c: va2c(0x0) = CONST 
    0xa2f: va2f = SLOAD va2a(0x1)
    0xa31: va31(0x100) = CONST 
    0xa34: va34(0x1) = EXP va31(0x100), va2c(0x0)
    0xa36: va36 = DIV va2f, va34(0x1)
    0xa37: va37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4c: va4c = AND va37(0xffffffffffffffffffffffffffffffffffffffff), va36
    0xa4d: va4d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa62: va62 = AND va4d(0xffffffffffffffffffffffffffffffffffffffff), va4c
    0xa63: va63 = CALLER 
    0xa64: va64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa79: va79 = AND va64(0xffffffffffffffffffffffffffffffffffffffff), va63
    0xa7a: va7a = EQ va79, va62
    0xa7b: va7b = ISZERO va7a
    0xa7c: va7c = ISZERO va7b
    0xa7d: va7d(0xa85) = CONST 
    0xa80: JUMPI va7d(0xa85), va7c

    Begin block 0xa81
    prev=[0xa27], succ=[]
    =================================
    0xa81: va81(0x0) = CONST 
    0xa84: REVERT va81(0x0), va81(0x0)

    Begin block 0xa85
    prev=[0xa27], succ=[0xa9d, 0xaa1]
    =================================
    0xa86: va86(0x2) = CONST 
    0xa88: va88(0x14) = CONST 
    0xa8b: va8b = SLOAD va86(0x2)
    0xa8d: va8d(0x100) = CONST 
    0xa90: va90(0x10000000000000000000000000000000000000000) = EXP va8d(0x100), va88(0x14)
    0xa92: va92 = DIV va8b, va90(0x10000000000000000000000000000000000000000)
    0xa93: va93(0xff) = CONST 
    0xa95: va95 = AND va93(0xff), va92
    0xa96: va96 = ISZERO va95
    0xa97: va97 = ISZERO va96
    0xa98: va98 = ISZERO va97
    0xa99: va99(0xaa1) = CONST 
    0xa9c: JUMPI va99(0xaa1), va98

    Begin block 0xa9d
    prev=[0xa85], succ=[]
    =================================
    0xa9d: va9d(0x0) = CONST 
    0xaa0: REVERT va9d(0x0), va9d(0x0)

    Begin block 0xaa1
    prev=[0xa85], succ=[0xbc3, 0xbc7]
    =================================
    0xaa2: vaa2(0x2) = CONST 
    0xaa4: vaa4(0x0) = CONST 
    0xaa7: vaa7 = SLOAD vaa2(0x2)
    0xaa9: vaa9(0x100) = CONST 
    0xaac: vaac(0x1) = EXP vaa9(0x100), vaa4(0x0)
    0xaae: vaae = DIV vaa7, vaac(0x1)
    0xaaf: vaaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac4: vac4 = AND vaaf(0xffffffffffffffffffffffffffffffffffffffff), vaae
    0xac5: vac5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xada: vada = AND vac5(0xffffffffffffffffffffffffffffffffffffffff), vac4
    0xadb: vadb(0xa9059cbb) = CONST 
    0xae0: vae0(0x1) = CONST 
    0xae2: vae2(0x0) = CONST 
    0xae5: vae5 = SLOAD vae0(0x1)
    0xae7: vae7(0x100) = CONST 
    0xaea: vaea(0x1) = EXP vae7(0x100), vae2(0x0)
    0xaec: vaec = DIV vae5, vaea(0x1)
    0xaed: vaed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb02: vb02 = AND vaed(0xffffffffffffffffffffffffffffffffffffffff), vaec
    0xb03: vb03(0x2) = CONST 
    0xb05: vb05(0x0) = CONST 
    0xb08: vb08 = SLOAD vb03(0x2)
    0xb0a: vb0a(0x100) = CONST 
    0xb0d: vb0d(0x1) = EXP vb0a(0x100), vb05(0x0)
    0xb0f: vb0f = DIV vb08, vb0d(0x1)
    0xb10: vb10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb25: vb25 = AND vb10(0xffffffffffffffffffffffffffffffffffffffff), vb0f
    0xb26: vb26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3b: vb3b = AND vb26(0xffffffffffffffffffffffffffffffffffffffff), vb25
    0xb3c: vb3c(0x70a08231) = CONST 
    0xb41: vb41 = ADDRESS 
    0xb42: vb42(0x0) = CONST 
    0xb44: vb44(0x40) = CONST 
    0xb46: vb46 = MLOAD vb44(0x40)
    0xb47: vb47(0x20) = CONST 
    0xb49: vb49 = ADD vb47(0x20), vb46
    0xb4a: MSTORE vb49, vb42(0x0)
    0xb4b: vb4b(0x40) = CONST 
    0xb4d: vb4d = MLOAD vb4b(0x40)
    0xb4f: vb4f(0xffffffff) = CONST 
    0xb54: vb54(0x70a08231) = AND vb4f(0xffffffff), vb3c(0x70a08231)
    0xb55: vb55(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xb73: vb73(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vb55(0x100000000000000000000000000000000000000000000000000000000), vb54(0x70a08231)
    0xb75: MSTORE vb4d, vb73(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xb76: vb76(0x4) = CONST 
    0xb78: vb78 = ADD vb76(0x4), vb4d
    0xb7b: vb7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb90: vb90 = AND vb7b(0xffffffffffffffffffffffffffffffffffffffff), vb41
    0xb91: vb91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba6: vba6 = AND vb91(0xffffffffffffffffffffffffffffffffffffffff), vb90
    0xba8: MSTORE vb78, vba6
    0xba9: vba9(0x20) = CONST 
    0xbab: vbab = ADD vba9(0x20), vb78
    0xbaf: vbaf(0x20) = CONST 
    0xbb1: vbb1(0x40) = CONST 
    0xbb3: vbb3 = MLOAD vbb1(0x40)
    0xbb6: vbb6 = SUB vbab, vbb3
    0xbb8: vbb8(0x0) = CONST 
    0xbbc: vbbc = EXTCODESIZE vb3b
    0xbbd: vbbd = ISZERO vbbc
    0xbbe: vbbe = ISZERO vbbd
    0xbbf: vbbf(0xbc7) = CONST 
    0xbc2: JUMPI vbbf(0xbc7), vbbe

    Begin block 0xbc3
    prev=[0xaa1], succ=[]
    =================================
    0xbc3: vbc3(0x0) = CONST 
    0xbc6: REVERT vbc3(0x0), vbc3(0x0)

    Begin block 0xbc7
    prev=[0xaa1], succ=[0xbd4, 0xbd8]
    =================================
    0xbc8: vbc8(0x2c6) = CONST 
    0xbcb: vbcb = GAS 
    0xbcc: vbcc = SUB vbcb, vbc8(0x2c6)
    0xbcd: vbcd = CALL vbcc, vb3b, vbb8(0x0), vbb3, vbb6, vbb3, vbaf(0x20)
    0xbce: vbce = ISZERO vbcd
    0xbcf: vbcf = ISZERO vbce
    0xbd0: vbd0(0xbd8) = CONST 
    0xbd3: JUMPI vbd0(0xbd8), vbcf

    Begin block 0xbd4
    prev=[0xbc7], succ=[]
    =================================
    0xbd4: vbd4(0x0) = CONST 
    0xbd7: REVERT vbd4(0x0), vbd4(0x0)

    Begin block 0xbd8
    prev=[0xbc7], succ=[0xc6b, 0xc6f]
    =================================
    0xbdc: vbdc(0x40) = CONST 
    0xbde: vbde = MLOAD vbdc(0x40)
    0xbe0: vbe0 = MLOAD vbde
    0xbe3: vbe3(0x0) = CONST 
    0xbe5: vbe5(0x40) = CONST 
    0xbe7: vbe7 = MLOAD vbe5(0x40)
    0xbe8: vbe8(0x20) = CONST 
    0xbea: vbea = ADD vbe8(0x20), vbe7
    0xbeb: MSTORE vbea, vbe3(0x0)
    0xbec: vbec(0x40) = CONST 
    0xbee: vbee = MLOAD vbec(0x40)
    0xbf0: vbf0(0xffffffff) = CONST 
    0xbf5: vbf5 = AND vbf0(0xffffffff), vadb(0xa9059cbb)
    0xbf6: vbf6(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xc14: vc14 = MUL vbf6(0x100000000000000000000000000000000000000000000000000000000), vbf5
    0xc16: MSTORE vbee, vc14
    0xc17: vc17(0x4) = CONST 
    0xc19: vc19 = ADD vc17(0x4), vbee
    0xc1c: vc1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc31: vc31 = AND vc1c(0xffffffffffffffffffffffffffffffffffffffff), vb02
    0xc32: vc32(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc47: vc47 = AND vc32(0xffffffffffffffffffffffffffffffffffffffff), vc31
    0xc49: MSTORE vc19, vc47
    0xc4a: vc4a(0x20) = CONST 
    0xc4c: vc4c = ADD vc4a(0x20), vc19
    0xc4f: MSTORE vc4c, vbe0
    0xc50: vc50(0x20) = CONST 
    0xc52: vc52 = ADD vc50(0x20), vc4c
    0xc57: vc57(0x20) = CONST 
    0xc59: vc59(0x40) = CONST 
    0xc5b: vc5b = MLOAD vc59(0x40)
    0xc5e: vc5e = SUB vc52, vc5b
    0xc60: vc60(0x0) = CONST 
    0xc64: vc64 = EXTCODESIZE vada
    0xc65: vc65 = ISZERO vc64
    0xc66: vc66 = ISZERO vc65
    0xc67: vc67(0xc6f) = CONST 
    0xc6a: JUMPI vc67(0xc6f), vc66

    Begin block 0xc6b
    prev=[0xbd8], succ=[]
    =================================
    0xc6b: vc6b(0x0) = CONST 
    0xc6e: REVERT vc6b(0x0), vc6b(0x0)

    Begin block 0xc6f
    prev=[0xbd8], succ=[0xc7c, 0xc80]
    =================================
    0xc70: vc70(0x2c6) = CONST 
    0xc73: vc73 = GAS 
    0xc74: vc74 = SUB vc73, vc70(0x2c6)
    0xc75: vc75 = CALL vc74, vada, vc60(0x0), vc5b, vc5e, vc5b, vc57(0x20)
    0xc76: vc76 = ISZERO vc75
    0xc77: vc77 = ISZERO vc76
    0xc78: vc78(0xc80) = CONST 
    0xc7b: JUMPI vc78(0xc80), vc77

    Begin block 0xc7c
    prev=[0xc6f], succ=[]
    =================================
    0xc7c: vc7c(0x0) = CONST 
    0xc7f: REVERT vc7c(0x0), vc7c(0x0)

    Begin block 0xc80
    prev=[0xc6f], succ=[0xc90, 0xce6]
    =================================
    0xc84: vc84(0x40) = CONST 
    0xc86: vc86 = MLOAD vc84(0x40)
    0xc88: vc88 = MLOAD vc86
    0xc8b: vc8b = ISZERO vc88
    0xc8c: vc8c(0xce6) = CONST 
    0xc8f: JUMPI vc8c(0xce6), vc8b

    Begin block 0xc90
    prev=[0xc80], succ=[0x5f90]
    =================================
    0xc90: vc90(0x545ae0f6cb6bf7a282a3d5757836f4030f56a65d4884e02f2e70439f9378aaa4) = CONST 
    0xcb1: vcb1 = ADDRESS 
    0xcb2: vcb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc7: vcc7 = AND vcb2(0xffffffffffffffffffffffffffffffffffffffff), vcb1
    0xcc8: vcc8 = BALANCE vcc7
    0xcc9: vcc9(0x40) = CONST 
    0xccb: vccb = MLOAD vcc9(0x40)
    0xccf: MSTORE vccb, vcc8
    0xcd0: vcd0(0x20) = CONST 
    0xcd2: vcd2 = ADD vcd0(0x20), vccb
    0xcd6: vcd6(0x40) = CONST 
    0xcd8: vcd8 = MLOAD vcd6(0x40)
    0xcdb: vcdb = SUB vcd2, vcd8
    0xcdd: LOG1 vcd8, vcdb, vc90(0x545ae0f6cb6bf7a282a3d5757836f4030f56a65d4884e02f2e70439f9378aaa4)
    0xcde: vcde(0x1) = CONST 
    0xce2: vce2(0x5f90) = CONST 
    0xce5: JUMP vce2(0x5f90)

    Begin block 0x5f90
    prev=[0xc90], succ=[]
    =================================
    0x5f92: RETURNPRIVATE va27arg0, vcde(0x1)

    Begin block 0xce6
    prev=[0xc80], succ=[0x5fb2]
    =================================
    0xce7: vce7(0x0) = CONST 
    0x2f74: v2f74(0x5fb2) = CONST 
    0x2f94: JUMP v2f74(0x5fb2)

    Begin block 0x5fb2
    prev=[0xce6], succ=[]
    =================================
    0x5fb4: RETURNPRIVATE va27arg0, vce7(0x0)

}

function fallback()() public {
    Begin block 0xc5
    prev=[], succ=[0xdf, 0xe3]
    =================================
    0xc6: vc6(0x0) = CONST 
    0xc9: vc9(0x2) = CONST 
    0xcb: vcb(0x14) = CONST 
    0xce: vce = SLOAD vc9(0x2)
    0xd0: vd0(0x100) = CONST 
    0xd3: vd3(0x10000000000000000000000000000000000000000) = EXP vd0(0x100), vcb(0x14)
    0xd5: vd5 = DIV vce, vd3(0x10000000000000000000000000000000000000000)
    0xd6: vd6(0xff) = CONST 
    0xd8: vd8 = AND vd6(0xff), vd5
    0xd9: vd9 = ISZERO vd8
    0xda: vda = ISZERO vd9
    0xdb: vdb(0xe3) = CONST 
    0xde: JUMPI vdb(0xe3), vda

    Begin block 0xdf
    prev=[0xc5], succ=[]
    =================================
    0xdf: vdf(0x0) = CONST 
    0xe2: REVERT vdf(0x0), vdf(0x0)

    Begin block 0xe3
    prev=[0xc5], succ=[0xf5]
    =================================
    0xe4: ve4 = CALLVALUE 
    0xe7: ve7(0xfd) = CONST 
    0xea: vea(0xf5) = CONST 
    0xee: vee(0x3) = CONST 
    0xf0: vf0 = SLOAD vee(0x3)
    0xf1: vf1(0x661) = CONST 
    0xf4: vf4_0 = CALLPRIVATE vf1(0x661), vf0, ve4, vea(0xf5)

    Begin block 0xf5
    prev=[0xe3], succ=[0xfd]
    =================================
    0xf6: vf6(0x0) = CONST 
    0xf8: vf8 = SLOAD vf6(0x0)
    0xf9: vf9(0x69f) = CONST 
    0xfc: vfc_0 = CALLPRIVATE vf9(0x69f), vf8, vf4_0, ve7(0xfd)

    Begin block 0xfd
    prev=[0xf5], succ=[0x1c0, 0x1c4]
    =================================
    0x100: v100(0x2) = CONST 
    0x102: v102(0x0) = CONST 
    0x105: v105 = SLOAD v100(0x2)
    0x107: v107(0x100) = CONST 
    0x10a: v10a(0x1) = EXP v107(0x100), v102(0x0)
    0x10c: v10c = DIV v105, v10a(0x1)
    0x10d: v10d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122: v122 = AND v10d(0xffffffffffffffffffffffffffffffffffffffff), v10c
    0x123: v123(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138: v138 = AND v123(0xffffffffffffffffffffffffffffffffffffffff), v122
    0x139: v139(0x70a08231) = CONST 
    0x13e: v13e = ADDRESS 
    0x13f: v13f(0x0) = CONST 
    0x141: v141(0x40) = CONST 
    0x143: v143 = MLOAD v141(0x40)
    0x144: v144(0x20) = CONST 
    0x146: v146 = ADD v144(0x20), v143
    0x147: MSTORE v146, v13f(0x0)
    0x148: v148(0x40) = CONST 
    0x14a: v14a = MLOAD v148(0x40)
    0x14c: v14c(0xffffffff) = CONST 
    0x151: v151(0x70a08231) = AND v14c(0xffffffff), v139(0x70a08231)
    0x152: v152(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x170: v170(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v152(0x100000000000000000000000000000000000000000000000000000000), v151(0x70a08231)
    0x172: MSTORE v14a, v170(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x173: v173(0x4) = CONST 
    0x175: v175 = ADD v173(0x4), v14a
    0x178: v178(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d: v18d = AND v178(0xffffffffffffffffffffffffffffffffffffffff), v13e
    0x18e: v18e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a3: v1a3 = AND v18e(0xffffffffffffffffffffffffffffffffffffffff), v18d
    0x1a5: MSTORE v175, v1a3
    0x1a6: v1a6(0x20) = CONST 
    0x1a8: v1a8 = ADD v1a6(0x20), v175
    0x1ac: v1ac(0x20) = CONST 
    0x1ae: v1ae(0x40) = CONST 
    0x1b0: v1b0 = MLOAD v1ae(0x40)
    0x1b3: v1b3 = SUB v1a8, v1b0
    0x1b5: v1b5(0x0) = CONST 
    0x1b9: v1b9 = EXTCODESIZE v138
    0x1ba: v1ba = ISZERO v1b9
    0x1bb: v1bb = ISZERO v1ba
    0x1bc: v1bc(0x1c4) = CONST 
    0x1bf: JUMPI v1bc(0x1c4), v1bb

    Begin block 0x1c0
    prev=[0xfd], succ=[]
    =================================
    0x1c0: v1c0(0x0) = CONST 
    0x1c3: REVERT v1c0(0x0), v1c0(0x0)

    Begin block 0x1c4
    prev=[0xfd], succ=[0x1d1, 0x1d5]
    =================================
    0x1c5: v1c5(0x2c6) = CONST 
    0x1c8: v1c8 = GAS 
    0x1c9: v1c9 = SUB v1c8, v1c5(0x2c6)
    0x1ca: v1ca = CALL v1c9, v138, v1b5(0x0), v1b0, v1b3, v1b0, v1ac(0x20)
    0x1cb: v1cb = ISZERO v1ca
    0x1cc: v1cc = ISZERO v1cb
    0x1cd: v1cd(0x1d5) = CONST 
    0x1d0: JUMPI v1cd(0x1d5), v1cc

    Begin block 0x1d1
    prev=[0x1c4], succ=[]
    =================================
    0x1d1: v1d1(0x0) = CONST 
    0x1d4: REVERT v1d1(0x0), v1d1(0x0)

    Begin block 0x1d5
    prev=[0x1c4], succ=[0x1e8, 0x340]
    =================================
    0x1d9: v1d9(0x40) = CONST 
    0x1db: v1db = MLOAD v1d9(0x40)
    0x1dd: v1dd = MLOAD v1db
    0x1e1: v1e1 = GT vfc_0, v1dd
    0x1e2: v1e2 = ISZERO v1e1
    0x1e3: v1e3 = ISZERO v1e2
    0x1e4: v1e4(0x340) = CONST 
    0x1e7: JUMPI v1e4(0x340), v1e3

    Begin block 0x1e8
    prev=[0x1d5], succ=[0x2b0, 0x2b4]
    =================================
    0x1e8: v1e8(0x2) = CONST 
    0x1ea: v1ea(0x0) = CONST 
    0x1ed: v1ed = SLOAD v1e8(0x2)
    0x1ef: v1ef(0x100) = CONST 
    0x1f2: v1f2(0x1) = EXP v1ef(0x100), v1ea(0x0)
    0x1f4: v1f4 = DIV v1ed, v1f2(0x1)
    0x1f5: v1f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20a: v20a = AND v1f5(0xffffffffffffffffffffffffffffffffffffffff), v1f4
    0x20b: v20b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x220: v220 = AND v20b(0xffffffffffffffffffffffffffffffffffffffff), v20a
    0x221: v221(0xa9059cbb) = CONST 
    0x226: v226 = CALLER 
    0x228: v228(0x0) = CONST 
    0x22a: v22a(0x40) = CONST 
    0x22c: v22c = MLOAD v22a(0x40)
    0x22d: v22d(0x20) = CONST 
    0x22f: v22f = ADD v22d(0x20), v22c
    0x230: MSTORE v22f, v228(0x0)
    0x231: v231(0x40) = CONST 
    0x233: v233 = MLOAD v231(0x40)
    0x235: v235(0xffffffff) = CONST 
    0x23a: v23a(0xa9059cbb) = AND v235(0xffffffff), v221(0xa9059cbb)
    0x23b: v23b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x259: v259(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v23b(0x100000000000000000000000000000000000000000000000000000000), v23a(0xa9059cbb)
    0x25b: MSTORE v233, v259(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x25c: v25c(0x4) = CONST 
    0x25e: v25e = ADD v25c(0x4), v233
    0x261: v261(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x276: v276 = AND v261(0xffffffffffffffffffffffffffffffffffffffff), v226
    0x277: v277(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28c: v28c = AND v277(0xffffffffffffffffffffffffffffffffffffffff), v276
    0x28e: MSTORE v25e, v28c
    0x28f: v28f(0x20) = CONST 
    0x291: v291 = ADD v28f(0x20), v25e
    0x294: MSTORE v291, vfc_0
    0x295: v295(0x20) = CONST 
    0x297: v297 = ADD v295(0x20), v291
    0x29c: v29c(0x20) = CONST 
    0x29e: v29e(0x40) = CONST 
    0x2a0: v2a0 = MLOAD v29e(0x40)
    0x2a3: v2a3 = SUB v297, v2a0
    0x2a5: v2a5(0x0) = CONST 
    0x2a9: v2a9 = EXTCODESIZE v220
    0x2aa: v2aa = ISZERO v2a9
    0x2ab: v2ab = ISZERO v2aa
    0x2ac: v2ac(0x2b4) = CONST 
    0x2af: JUMPI v2ac(0x2b4), v2ab

    Begin block 0x2b0
    prev=[0x1e8], succ=[]
    =================================
    0x2b0: v2b0(0x0) = CONST 
    0x2b3: REVERT v2b0(0x0), v2b0(0x0)

    Begin block 0x2b4
    prev=[0x1e8], succ=[0x2c1, 0x2c5]
    =================================
    0x2b5: v2b5(0x2c6) = CONST 
    0x2b8: v2b8 = GAS 
    0x2b9: v2b9 = SUB v2b8, v2b5(0x2c6)
    0x2ba: v2ba = CALL v2b9, v220, v2a5(0x0), v2a0, v2a3, v2a0, v29c(0x20)
    0x2bb: v2bb = ISZERO v2ba
    0x2bc: v2bc = ISZERO v2bb
    0x2bd: v2bd(0x2c5) = CONST 
    0x2c0: JUMPI v2bd(0x2c5), v2bc

    Begin block 0x2c1
    prev=[0x2b4], succ=[]
    =================================
    0x2c1: v2c1(0x0) = CONST 
    0x2c4: REVERT v2c1(0x0), v2c1(0x0)

    Begin block 0x2c5
    prev=[0x2b4], succ=[0x3b0]
    =================================
    0x2c9: v2c9(0x40) = CONST 
    0x2cb: v2cb = MLOAD v2c9(0x40)
    0x2cd: v2cd = MLOAD v2cb
    0x2d1: v2d1(0x1d72140a7ccdb496bef50918d2598dd7edefb514f70e6d4beb528cbd16c80b7d) = CONST 
    0x2f2: v2f2 = CALLER 
    0x2f4: v2f4(0x40) = CONST 
    0x2f6: v2f6 = MLOAD v2f4(0x40)
    0x2f9: v2f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30e: v30e = AND v2f9(0xffffffffffffffffffffffffffffffffffffffff), v2f2
    0x30f: v30f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x324: v324 = AND v30f(0xffffffffffffffffffffffffffffffffffffffff), v30e
    0x326: MSTORE v2f6, v324
    0x327: v327(0x20) = CONST 
    0x329: v329 = ADD v327(0x20), v2f6
    0x32c: MSTORE v329, vfc_0
    0x32d: v32d(0x20) = CONST 
    0x32f: v32f = ADD v32d(0x20), v329
    0x334: v334(0x40) = CONST 
    0x336: v336 = MLOAD v334(0x40)
    0x339: v339 = SUB v32f, v336
    0x33b: LOG1 v336, v339, v2d1(0x1d72140a7ccdb496bef50918d2598dd7edefb514f70e6d4beb528cbd16c80b7d)
    0x33c: v33c(0x3b0) = CONST 
    0x33f: JUMP v33c(0x3b0)

    Begin block 0x3b0
    prev=[0x2c5], succ=[]
    =================================
    0x3b3: STOP 

    Begin block 0x340
    prev=[0x1d5], succ=[]
    =================================
    0x341: v341(0x56e60a31ff53612407261d12d05ce4b623506086477395bf1a7b299c652ae31a) = CONST 
    0x362: v362 = CALLER 
    0x364: v364(0x40) = CONST 
    0x366: v366 = MLOAD v364(0x40)
    0x369: v369(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37e: v37e = AND v369(0xffffffffffffffffffffffffffffffffffffffff), v362
    0x37f: v37f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x394: v394 = AND v37f(0xffffffffffffffffffffffffffffffffffffffff), v37e
    0x396: MSTORE v366, v394
    0x397: v397(0x20) = CONST 
    0x399: v399 = ADD v397(0x20), v366
    0x39c: MSTORE v399, vfc_0
    0x39d: v39d(0x20) = CONST 
    0x39f: v39f = ADD v39d(0x20), v399
    0x3a4: v3a4(0x40) = CONST 
    0x3a6: v3a6 = MLOAD v3a4(0x40)
    0x3a9: v3a9 = SUB v39f, v3a6
    0x3ab: LOG1 v3a6, v3a9, v341(0x56e60a31ff53612407261d12d05ce4b623506086477395bf1a7b299c652ae31a)
    0x3ac: v3ac(0x0) = CONST 
    0x3af: REVERT v3ac(0x0), v3ac(0x0)

}

