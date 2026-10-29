// ---- Gigahorse recovered facts ----
// Contract: b04_contract_147
// Public functions (11):
//   bountyManager()  [0xb36b9ffd]
//   checkBalance()  [0xc71daccb]
//   checkInvestments(address)  [0x835c1154]
//   checkWithdrawals(address)  [0x9d9fcc72]
//   fallback()  [0x00000000]
//   getBalance(address)  [0xf8b2cb4f]
//   minimum()  [0x52d6804d]
//   owner()  [0x8da5cb5b]
//   ownerWallet()  [0x9335dcb7]
//   step()  [0xe25fe175]
//   withdraw()  [0x3ccfd60b]
// Storage (9 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
// Access-guarded functions (1):
//   fallback() guarded by 0x0
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x16ca8]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xfea8: vfea8(0x16ca8) = CONST 
    0xfec8: JUMPI vfea8(0x16ca8), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x176a8]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x3ccfd60b) = CONST 
    0x3c: v3c = EQ v37(0x3ccfd60b), v35
    0x108a8: v108a8(0x176a8) = CONST 
    0x108c8: JUMPI v108a8(0x176a8), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x180a8]
    =================================
    0x42: v42(0x52d6804d) = CONST 
    0x47: v47 = EQ v42(0x52d6804d), v35
    0x112a8: v112a8(0x180a8) = CONST 
    0x112c8: JUMPI v112a8(0x180a8), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x18aa8]
    =================================
    0x4d: v4d(0x835c1154) = CONST 
    0x52: v52 = EQ v4d(0x835c1154), v35
    0x11ca8: v11ca8(0x18aa8) = CONST 
    0x11cc8: JUMPI v11ca8(0x18aa8), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x194a8]
    =================================
    0x58: v58(0x8da5cb5b) = CONST 
    0x5d: v5d = EQ v58(0x8da5cb5b), v35
    0x126a8: v126a8(0x194a8) = CONST 
    0x126c8: JUMPI v126a8(0x194a8), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x19ea8]
    =================================
    0x63: v63(0x9335dcb7) = CONST 
    0x68: v68 = EQ v63(0x9335dcb7), v35
    0x130a8: v130a8(0x19ea8) = CONST 
    0x130c8: JUMPI v130a8(0x19ea8), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x1a8a8]
    =================================
    0x6e: v6e(0x9d9fcc72) = CONST 
    0x73: v73 = EQ v6e(0x9d9fcc72), v35
    0x13aa8: v13aa8(0x1a8a8) = CONST 
    0x13ac8: JUMPI v13aa8(0x1a8a8), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x1b2a8]
    =================================
    0x79: v79(0xb36b9ffd) = CONST 
    0x7e: v7e = EQ v79(0xb36b9ffd), v35
    0x144a8: v144a8(0x1b2a8) = CONST 
    0x144c8: JUMPI v144a8(0x1b2a8), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x1bca8]
    =================================
    0x84: v84(0xc71daccb) = CONST 
    0x89: v89 = EQ v84(0xc71daccb), v35
    0x14ea8: v14ea8(0x1bca8) = CONST 
    0x14ec8: JUMPI v14ea8(0x1bca8), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x1c6a8]
    =================================
    0x8f: v8f(0xe25fe175) = CONST 
    0x94: v94 = EQ v8f(0xe25fe175), v35
    0x158a8: v158a8(0x1c6a8) = CONST 
    0x158c8: JUMPI v158a8(0x1c6a8), v94

    Begin block 0x99
    prev=[0x8e], succ=[0x16ca8, 0x1d0a8]
    =================================
    0x9a: v9a(0xf8b2cb4f) = CONST 
    0x9f: v9f = EQ v9a(0xf8b2cb4f), v35
    0x162a8: v162a8(0x1d0a8) = CONST 
    0x162c8: JUMPI v162a8(0x1d0a8), v9f

    Begin block 0x16ca8
    prev=[0x0, 0x99], succ=[]
    =================================
    0x16cc8: v16cc8(0xa4) = CONST 
    0x16ce8: CALLPRIVATE v16cc8(0xa4)

    Begin block 0x1d0a8
    prev=[0x99], succ=[]
    =================================
    0x1d0c8: v1d0c8(0x615) = CONST 
    0x1d0e8: CALLPRIVATE v1d0c8(0x615)

    Begin block 0x1c6a8
    prev=[0x8e], succ=[]
    =================================
    0x1c6c8: v1c6c8(0x5ea) = CONST 
    0x1c6e8: CALLPRIVATE v1c6c8(0x5ea)

    Begin block 0x1bca8
    prev=[0x83], succ=[]
    =================================
    0x1bcc8: v1bcc8(0x5bf) = CONST 
    0x1bce8: CALLPRIVATE v1bcc8(0x5bf)

    Begin block 0x1b2a8
    prev=[0x78], succ=[]
    =================================
    0x1b2c8: v1b2c8(0x568) = CONST 
    0x1b2e8: CALLPRIVATE v1b2c8(0x568)

    Begin block 0x1a8a8
    prev=[0x6d], succ=[]
    =================================
    0x1a8c8: v1a8c8(0x511) = CONST 
    0x1a8e8: CALLPRIVATE v1a8c8(0x511)

    Begin block 0x19ea8
    prev=[0x62], succ=[]
    =================================
    0x19ec8: v19ec8(0x4ba) = CONST 
    0x19ee8: CALLPRIVATE v19ec8(0x4ba)

    Begin block 0x194a8
    prev=[0x57], succ=[]
    =================================
    0x194c8: v194c8(0x463) = CONST 
    0x194e8: CALLPRIVATE v194c8(0x463)

    Begin block 0x18aa8
    prev=[0x4c], succ=[]
    =================================
    0x18ac8: v18ac8(0x40c) = CONST 
    0x18ae8: CALLPRIVATE v18ac8(0x40c)

    Begin block 0x180a8
    prev=[0x41], succ=[]
    =================================
    0x180c8: v180c8(0x3e1) = CONST 
    0x180e8: CALLPRIVATE v180c8(0x3e1)

    Begin block 0x176a8
    prev=[0xd], succ=[]
    =================================
    0x176c8: v176c8(0x3b2) = CONST 
    0x176e8: CALLPRIVATE v176c8(0x3b2)

}

function withdraw()() public {
    Begin block 0x3b2
    prev=[], succ=[0x3ba, 0x3be]
    =================================
    0x3b3: v3b3 = CALLVALUE 
    0x3b5: v3b5 = ISZERO v3b3
    0x3b6: v3b6(0x3be) = CONST 
    0x3b9: JUMPI v3b6(0x3be), v3b5

    Begin block 0x3ba
    prev=[0x3b2], succ=[]
    =================================
    0x3ba: v3ba(0x0) = CONST 
    0x3bd: REVERT v3ba(0x0), v3ba(0x0)

    Begin block 0x3be
    prev=[0x3b2], succ=[0x3c7]
    =================================
    0x3c0: v3c0(0x3c7) = CONST 
    0x3c3: v3c3(0x66c) = CONST 
    0x3c6: v3c6_0 = CALLPRIVATE v3c3(0x66c), v3c0(0x3c7)

    Begin block 0x3c7
    prev=[0x3be], succ=[]
    =================================
    0x3c8: v3c8(0x40) = CONST 
    0x3ca: v3ca = MLOAD v3c8(0x40)
    0x3cd: v3cd = ISZERO v3c6_0
    0x3ce: v3ce = ISZERO v3cd
    0x3cf: v3cf = ISZERO v3ce
    0x3d0: v3d0 = ISZERO v3cf
    0x3d2: MSTORE v3ca, v3d0
    0x3d3: v3d3(0x20) = CONST 
    0x3d5: v3d5 = ADD v3d3(0x20), v3ca
    0x3d9: v3d9(0x40) = CONST 
    0x3db: v3db = MLOAD v3d9(0x40)
    0x3de: v3de = SUB v3d5, v3db
    0x3e0: RETURN v3db, v3de

}

function minimum()() public {
    Begin block 0x3e1
    prev=[], succ=[0x3e9, 0x3ed]
    =================================
    0x3e2: v3e2 = CALLVALUE 
    0x3e4: v3e4 = ISZERO v3e2
    0x3e5: v3e5(0x3ed) = CONST 
    0x3e8: JUMPI v3e5(0x3ed), v3e4

    Begin block 0x3e9
    prev=[0x3e1], succ=[]
    =================================
    0x3e9: v3e9(0x0) = CONST 
    0x3ec: REVERT v3e9(0x0), v3e9(0x0)

    Begin block 0x3ed
    prev=[0x3e1], succ=[0x8be]
    =================================
    0x3ef: v3ef(0x3f6) = CONST 
    0x3f2: v3f2(0x8be) = CONST 
    0x3f5: JUMP v3f2(0x8be)

    Begin block 0x8be
    prev=[0x3ed], succ=[0x3f6]
    =================================
    0x8bf: v8bf(0x3) = CONST 
    0x8c1: v8c1 = SLOAD v8bf(0x3)
    0x8c3: JUMP v3ef(0x3f6)

    Begin block 0x3f6
    prev=[0x8be], succ=[]
    =================================
    0x3f7: v3f7(0x40) = CONST 
    0x3f9: v3f9 = MLOAD v3f7(0x40)
    0x3fd: MSTORE v3f9, v8c1
    0x3fe: v3fe(0x20) = CONST 
    0x400: v400 = ADD v3fe(0x20), v3f9
    0x404: v404(0x40) = CONST 
    0x406: v406 = MLOAD v404(0x40)
    0x409: v409 = SUB v400, v406
    0x40b: RETURN v406, v409

}

function checkInvestments(address)() public {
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
    prev=[0x40c], succ=[0x8c4]
    =================================
    0x41a: v41a(0x44d) = CONST 
    0x41d: v41d(0x4) = CONST 
    0x420: v420 = CALLDATASIZE 
    0x421: v421 = SUB v420, v41d(0x4)
    0x423: v423 = ADD v41d(0x4), v421
    0x427: v427 = CALLDATALOAD v41d(0x4)
    0x428: v428(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43d: v43d = AND v428(0xffffffffffffffffffffffffffffffffffffffff), v427
    0x43f: v43f(0x20) = CONST 
    0x441: v441(0x24) = ADD v43f(0x20), v41d(0x4)
    0x449: v449(0x8c4) = CONST 
    0x44c: JUMP v449(0x8c4)

    Begin block 0x8c4
    prev=[0x418], succ=[0x44d]
    =================================
    0x8c5: v8c5(0x0) = CONST 
    0x8c8: v8c8(0x0) = CONST 
    0x8cb: v8cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8e0: v8e0 = AND v8cb(0xffffffffffffffffffffffffffffffffffffffff), v43d
    0x8e1: v8e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f6: v8f6 = AND v8e1(0xffffffffffffffffffffffffffffffffffffffff), v8e0
    0x8f8: MSTORE v8c8(0x0), v8f6
    0x8f9: v8f9(0x20) = CONST 
    0x8fb: v8fb(0x20) = ADD v8f9(0x20), v8c8(0x0)
    0x8fe: MSTORE v8fb(0x20), v8c5(0x0)
    0x8ff: v8ff(0x20) = CONST 
    0x901: v901(0x40) = ADD v8ff(0x20), v8fb(0x20)
    0x902: v902(0x0) = CONST 
    0x904: v904 = SHA3 v902(0x0), v901(0x40)
    0x905: v905 = SLOAD v904
    0x90b: JUMP v41a(0x44d)

    Begin block 0x44d
    prev=[0x8c4], succ=[]
    =================================
    0x44e: v44e(0x40) = CONST 
    0x450: v450 = MLOAD v44e(0x40)
    0x454: MSTORE v450, v905
    0x455: v455(0x20) = CONST 
    0x457: v457 = ADD v455(0x20), v450
    0x45b: v45b(0x40) = CONST 
    0x45d: v45d = MLOAD v45b(0x40)
    0x460: v460 = SUB v457, v45d
    0x462: RETURN v45d, v460

}

function owner()() public {
    Begin block 0x463
    prev=[], succ=[0x46b, 0x46f]
    =================================
    0x464: v464 = CALLVALUE 
    0x466: v466 = ISZERO v464
    0x467: v467(0x46f) = CONST 
    0x46a: JUMPI v467(0x46f), v466

    Begin block 0x46b
    prev=[0x463], succ=[]
    =================================
    0x46b: v46b(0x0) = CONST 
    0x46e: REVERT v46b(0x0), v46b(0x0)

    Begin block 0x46f
    prev=[0x463], succ=[0x90c]
    =================================
    0x471: v471(0x478) = CONST 
    0x474: v474(0x90c) = CONST 
    0x477: JUMP v474(0x90c)

    Begin block 0x90c
    prev=[0x46f], succ=[0x478]
    =================================
    0x90d: v90d(0x6) = CONST 
    0x90f: v90f(0x0) = CONST 
    0x912: v912 = SLOAD v90d(0x6)
    0x914: v914(0x100) = CONST 
    0x917: v917(0x1) = EXP v914(0x100), v90f(0x0)
    0x919: v919 = DIV v912, v917(0x1)
    0x91a: v91a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92f: v92f = AND v91a(0xffffffffffffffffffffffffffffffffffffffff), v919
    0x931: JUMP v471(0x478)

    Begin block 0x478
    prev=[0x90c], succ=[]
    =================================
    0x479: v479(0x40) = CONST 
    0x47b: v47b = MLOAD v479(0x40)
    0x47e: v47e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x493: v493 = AND v47e(0xffffffffffffffffffffffffffffffffffffffff), v92f
    0x494: v494(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a9: v4a9 = AND v494(0xffffffffffffffffffffffffffffffffffffffff), v493
    0x4ab: MSTORE v47b, v4a9
    0x4ac: v4ac(0x20) = CONST 
    0x4ae: v4ae = ADD v4ac(0x20), v47b
    0x4b2: v4b2(0x40) = CONST 
    0x4b4: v4b4 = MLOAD v4b2(0x40)
    0x4b7: v4b7 = SUB v4ae, v4b4
    0x4b9: RETURN v4b4, v4b7

}

function ownerWallet()() public {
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
    prev=[0x4ba], succ=[0x932]
    =================================
    0x4c8: v4c8(0x4cf) = CONST 
    0x4cb: v4cb(0x932) = CONST 
    0x4ce: JUMP v4cb(0x932)

    Begin block 0x932
    prev=[0x4c6], succ=[0x4cf]
    =================================
    0x933: v933(0x5) = CONST 
    0x935: v935(0x0) = CONST 
    0x938: v938 = SLOAD v933(0x5)
    0x93a: v93a(0x100) = CONST 
    0x93d: v93d(0x1) = EXP v93a(0x100), v935(0x0)
    0x93f: v93f = DIV v938, v93d(0x1)
    0x940: v940(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x955: v955 = AND v940(0xffffffffffffffffffffffffffffffffffffffff), v93f
    0x957: JUMP v4c8(0x4cf)

    Begin block 0x4cf
    prev=[0x932], succ=[]
    =================================
    0x4d0: v4d0(0x40) = CONST 
    0x4d2: v4d2 = MLOAD v4d0(0x40)
    0x4d5: v4d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ea: v4ea = AND v4d5(0xffffffffffffffffffffffffffffffffffffffff), v955
    0x4eb: v4eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x500: v500 = AND v4eb(0xffffffffffffffffffffffffffffffffffffffff), v4ea
    0x502: MSTORE v4d2, v500
    0x503: v503(0x20) = CONST 
    0x505: v505 = ADD v503(0x20), v4d2
    0x509: v509(0x40) = CONST 
    0x50b: v50b = MLOAD v509(0x40)
    0x50e: v50e = SUB v505, v50b
    0x510: RETURN v50b, v50e

}

function checkWithdrawals(address)() public {
    Begin block 0x511
    prev=[], succ=[0x519, 0x51d]
    =================================
    0x512: v512 = CALLVALUE 
    0x514: v514 = ISZERO v512
    0x515: v515(0x51d) = CONST 
    0x518: JUMPI v515(0x51d), v514

    Begin block 0x519
    prev=[0x511], succ=[]
    =================================
    0x519: v519(0x0) = CONST 
    0x51c: REVERT v519(0x0), v519(0x0)

    Begin block 0x51d
    prev=[0x511], succ=[0x958]
    =================================
    0x51f: v51f(0x552) = CONST 
    0x522: v522(0x4) = CONST 
    0x525: v525 = CALLDATASIZE 
    0x526: v526 = SUB v525, v522(0x4)
    0x528: v528 = ADD v522(0x4), v526
    0x52c: v52c = CALLDATALOAD v522(0x4)
    0x52d: v52d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x542: v542 = AND v52d(0xffffffffffffffffffffffffffffffffffffffff), v52c
    0x544: v544(0x20) = CONST 
    0x546: v546(0x24) = ADD v544(0x20), v522(0x4)
    0x54e: v54e(0x958) = CONST 
    0x551: JUMP v54e(0x958)

    Begin block 0x958
    prev=[0x51d], succ=[0x552]
    =================================
    0x959: v959(0x0) = CONST 
    0x95b: v95b(0x2) = CONST 
    0x95d: v95d(0x0) = CONST 
    0x960: v960(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x975: v975 = AND v960(0xffffffffffffffffffffffffffffffffffffffff), v542
    0x976: v976(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98b: v98b = AND v976(0xffffffffffffffffffffffffffffffffffffffff), v975
    0x98d: MSTORE v95d(0x0), v98b
    0x98e: v98e(0x20) = CONST 
    0x990: v990(0x20) = ADD v98e(0x20), v95d(0x0)
    0x993: MSTORE v990(0x20), v95b(0x2)
    0x994: v994(0x20) = CONST 
    0x996: v996(0x40) = ADD v994(0x20), v990(0x20)
    0x997: v997(0x0) = CONST 
    0x999: v999 = SHA3 v997(0x0), v996(0x40)
    0x99a: v99a = SLOAD v999
    0x9a0: JUMP v51f(0x552)

    Begin block 0x552
    prev=[0x958], succ=[]
    =================================
    0x553: v553(0x40) = CONST 
    0x555: v555 = MLOAD v553(0x40)
    0x559: MSTORE v555, v99a
    0x55a: v55a(0x20) = CONST 
    0x55c: v55c = ADD v55a(0x20), v555
    0x560: v560(0x40) = CONST 
    0x562: v562 = MLOAD v560(0x40)
    0x565: v565 = SUB v55c, v562
    0x567: RETURN v562, v565

}

function bountyManager()() public {
    Begin block 0x568
    prev=[], succ=[0x570, 0x574]
    =================================
    0x569: v569 = CALLVALUE 
    0x56b: v56b = ISZERO v569
    0x56c: v56c(0x574) = CONST 
    0x56f: JUMPI v56c(0x574), v56b

    Begin block 0x570
    prev=[0x568], succ=[]
    =================================
    0x570: v570(0x0) = CONST 
    0x573: REVERT v570(0x0), v570(0x0)

    Begin block 0x574
    prev=[0x568], succ=[0x9a1]
    =================================
    0x576: v576(0x57d) = CONST 
    0x579: v579(0x9a1) = CONST 
    0x57c: JUMP v579(0x9a1)

    Begin block 0x9a1
    prev=[0x574], succ=[0x57d]
    =================================
    0x9a2: v9a2(0x7) = CONST 
    0x9a4: v9a4(0x0) = CONST 
    0x9a7: v9a7 = SLOAD v9a2(0x7)
    0x9a9: v9a9(0x100) = CONST 
    0x9ac: v9ac(0x1) = EXP v9a9(0x100), v9a4(0x0)
    0x9ae: v9ae = DIV v9a7, v9ac(0x1)
    0x9af: v9af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c4: v9c4 = AND v9af(0xffffffffffffffffffffffffffffffffffffffff), v9ae
    0x9c6: JUMP v576(0x57d)

    Begin block 0x57d
    prev=[0x9a1], succ=[]
    =================================
    0x57e: v57e(0x40) = CONST 
    0x580: v580 = MLOAD v57e(0x40)
    0x583: v583(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x598: v598 = AND v583(0xffffffffffffffffffffffffffffffffffffffff), v9c4
    0x599: v599(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ae: v5ae = AND v599(0xffffffffffffffffffffffffffffffffffffffff), v598
    0x5b0: MSTORE v580, v5ae
    0x5b1: v5b1(0x20) = CONST 
    0x5b3: v5b3 = ADD v5b1(0x20), v580
    0x5b7: v5b7(0x40) = CONST 
    0x5b9: v5b9 = MLOAD v5b7(0x40)
    0x5bc: v5bc = SUB v5b3, v5b9
    0x5be: RETURN v5b9, v5bc

}

function checkBalance()() public {
    Begin block 0x5bf
    prev=[], succ=[0x5c7, 0x5cb]
    =================================
    0x5c0: v5c0 = CALLVALUE 
    0x5c2: v5c2 = ISZERO v5c0
    0x5c3: v5c3(0x5cb) = CONST 
    0x5c6: JUMPI v5c3(0x5cb), v5c2

    Begin block 0x5c7
    prev=[0x5bf], succ=[]
    =================================
    0x5c7: v5c7(0x0) = CONST 
    0x5ca: REVERT v5c7(0x0), v5c7(0x0)

    Begin block 0x5cb
    prev=[0x5bf], succ=[0x5d4]
    =================================
    0x5cd: v5cd(0x5d4) = CONST 
    0x5d0: v5d0(0x9c7) = CONST 
    0x5d3: v5d3_0 = CALLPRIVATE v5d0(0x9c7), v5cd(0x5d4)

    Begin block 0x5d4
    prev=[0x5cb], succ=[]
    =================================
    0x5d5: v5d5(0x40) = CONST 
    0x5d7: v5d7 = MLOAD v5d5(0x40)
    0x5db: MSTORE v5d7, v5d3_0
    0x5dc: v5dc(0x20) = CONST 
    0x5de: v5de = ADD v5dc(0x20), v5d7
    0x5e2: v5e2(0x40) = CONST 
    0x5e4: v5e4 = MLOAD v5e2(0x40)
    0x5e7: v5e7 = SUB v5de, v5e4
    0x5e9: RETURN v5e4, v5e7

}

function step()() public {
    Begin block 0x5ea
    prev=[], succ=[0x5f2, 0x5f6]
    =================================
    0x5eb: v5eb = CALLVALUE 
    0x5ed: v5ed = ISZERO v5eb
    0x5ee: v5ee(0x5f6) = CONST 
    0x5f1: JUMPI v5ee(0x5f6), v5ed

    Begin block 0x5f2
    prev=[0x5ea], succ=[]
    =================================
    0x5f2: v5f2(0x0) = CONST 
    0x5f5: REVERT v5f2(0x0), v5f2(0x0)

    Begin block 0x5f6
    prev=[0x5ea], succ=[0x9d7]
    =================================
    0x5f8: v5f8(0x5ff) = CONST 
    0x5fb: v5fb(0x9d7) = CONST 
    0x5fe: JUMP v5fb(0x9d7)

    Begin block 0x9d7
    prev=[0x5f6], succ=[0x5ff]
    =================================
    0x9d8: v9d8(0x4) = CONST 
    0x9da: v9da = SLOAD v9d8(0x4)
    0x9dc: JUMP v5f8(0x5ff)

    Begin block 0x5ff
    prev=[0x9d7], succ=[]
    =================================
    0x600: v600(0x40) = CONST 
    0x602: v602 = MLOAD v600(0x40)
    0x606: MSTORE v602, v9da
    0x607: v607(0x20) = CONST 
    0x609: v609 = ADD v607(0x20), v602
    0x60d: v60d(0x40) = CONST 
    0x60f: v60f = MLOAD v60d(0x40)
    0x612: v612 = SUB v609, v60f
    0x614: RETURN v60f, v612

}

function getBalance(address)() public {
    Begin block 0x615
    prev=[], succ=[0x61d, 0x621]
    =================================
    0x616: v616 = CALLVALUE 
    0x618: v618 = ISZERO v616
    0x619: v619(0x621) = CONST 
    0x61c: JUMPI v619(0x621), v618

    Begin block 0x61d
    prev=[0x615], succ=[]
    =================================
    0x61d: v61d(0x0) = CONST 
    0x620: REVERT v61d(0x0), v61d(0x0)

    Begin block 0x621
    prev=[0x615], succ=[0x656]
    =================================
    0x623: v623(0x656) = CONST 
    0x626: v626(0x4) = CONST 
    0x629: v629 = CALLDATASIZE 
    0x62a: v62a = SUB v629, v626(0x4)
    0x62c: v62c = ADD v626(0x4), v62a
    0x630: v630 = CALLDATALOAD v626(0x4)
    0x631: v631(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x646: v646 = AND v631(0xffffffffffffffffffffffffffffffffffffffff), v630
    0x648: v648(0x20) = CONST 
    0x64a: v64a(0x24) = ADD v648(0x20), v626(0x4)
    0x652: v652(0x9dd) = CONST 
    0x655: v655_0 = CALLPRIVATE v652(0x9dd), v646, v623(0x656)

    Begin block 0x656
    prev=[0x621], succ=[]
    =================================
    0x657: v657(0x40) = CONST 
    0x659: v659 = MLOAD v657(0x40)
    0x65d: MSTORE v659, v655_0
    0x65e: v65e(0x20) = CONST 
    0x660: v660 = ADD v65e(0x20), v659
    0x664: v664(0x40) = CONST 
    0x666: v666 = MLOAD v664(0x40)
    0x669: v669 = SUB v660, v666
    0x66b: RETURN v666, v669

}

function 0x66c(v66carg0) private {
    Begin block 0x66c
    prev=[], succ=[0x6b9, 0x6bd]
    =================================
    0x66d: v66d(0x0) = CONST 
    0x670: v670(0x0) = CONST 
    0x672: v672(0x1) = CONST 
    0x674: v674(0x0) = CONST 
    0x676: v676 = CALLER 
    0x677: v677(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68c: v68c = AND v677(0xffffffffffffffffffffffffffffffffffffffff), v676
    0x68d: v68d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6a2: v6a2 = AND v68d(0xffffffffffffffffffffffffffffffffffffffff), v68c
    0x6a4: MSTORE v674(0x0), v6a2
    0x6a5: v6a5(0x20) = CONST 
    0x6a7: v6a7(0x20) = ADD v6a5(0x20), v674(0x0)
    0x6aa: MSTORE v6a7(0x20), v672(0x1)
    0x6ab: v6ab(0x20) = CONST 
    0x6ad: v6ad(0x40) = ADD v6ab(0x20), v6a7(0x20)
    0x6ae: v6ae(0x0) = CONST 
    0x6b0: v6b0 = SHA3 v6ae(0x0), v6ad(0x40)
    0x6b1: v6b1 = SLOAD v6b0
    0x6b2: v6b2 = GT v6b1, v670(0x0)
    0x6b3: v6b3 = ISZERO v6b2
    0x6b4: v6b4 = ISZERO v6b3
    0x6b5: v6b5(0x6bd) = CONST 
    0x6b8: JUMPI v6b5(0x6bd), v6b4

    Begin block 0x6b9
    prev=[0x66c], succ=[]
    =================================
    0x6b9: v6b9(0x0) = CONST 
    0x6bc: REVERT v6b9(0x0), v6b9(0x0)

    Begin block 0x6bd
    prev=[0x66c], succ=[0x6c6]
    =================================
    0x6be: v6be(0x6c6) = CONST 
    0x6c1: v6c1 = CALLER 
    0x6c2: v6c2(0x9dd) = CONST 
    0x6c5: v6c5_0 = CALLPRIVATE v6c2(0x9dd), v6c1, v6be(0x6c6)

    Begin block 0x6c6
    prev=[0x6bd], succ=[0x6e8, 0x841]
    =================================
    0x6ca: v6ca = ADDRESS 
    0x6cb: v6cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e0: v6e0 = AND v6cb(0xffffffffffffffffffffffffffffffffffffffff), v6ca
    0x6e1: v6e1 = BALANCE v6e0
    0x6e2: v6e2 = GT v6e1, v6c5_0
    0x6e3: v6e3 = ISZERO v6e2
    0x6e4: v6e4(0x841) = CONST 
    0x6e7: JUMPI v6e4(0x841), v6e3

    Begin block 0x6e8
    prev=[0x6c6], succ=[0x6f1, 0x7e3c]
    =================================
    0x6e8: v6e8(0x0) = CONST 
    0x6eb: v6eb = GT v6c5_0, v6e8(0x0)
    0x6ec: v6ec = ISZERO v6eb
    0x6ed: v6ed(0x7e3c) = CONST 
    0x6f0: JUMPI v6ed(0x7e3c), v6ec

    Begin block 0x6f1
    prev=[0x6e8], succ=[0x742]
    =================================
    0x6f1: v6f1(0x742) = CONST 
    0x6f5: v6f5(0x2) = CONST 
    0x6f7: v6f7(0x0) = CONST 
    0x6f9: v6f9 = CALLER 
    0x6fa: v6fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x70f: v70f = AND v6fa(0xffffffffffffffffffffffffffffffffffffffff), v6f9
    0x710: v710(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x725: v725 = AND v710(0xffffffffffffffffffffffffffffffffffffffff), v70f
    0x727: MSTORE v6f7(0x0), v725
    0x728: v728(0x20) = CONST 
    0x72a: v72a(0x20) = ADD v728(0x20), v6f7(0x0)
    0x72d: MSTORE v72a(0x20), v6f5(0x2)
    0x72e: v72e(0x20) = CONST 
    0x730: v730(0x40) = ADD v72e(0x20), v72a(0x20)
    0x731: v731(0x0) = CONST 
    0x733: v733 = SHA3 v731(0x0), v730(0x40)
    0x734: v734 = SLOAD v733
    0x735: v735(0x84a) = CONST 
    0x73b: v73b(0xffffffff) = CONST 
    0x740: v740(0x84a) = AND v73b(0xffffffff), v735(0x84a)
    0x741: v741_0 = CALLPRIVATE v740(0x84a), v6c5_0, v734, v6f1(0x742)

    Begin block 0x742
    prev=[0x6f1], succ=[0x7c2, 0x7cb]
    =================================
    0x743: v743(0x2) = CONST 
    0x745: v745(0x0) = CONST 
    0x747: v747 = CALLER 
    0x748: v748(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75d: v75d = AND v748(0xffffffffffffffffffffffffffffffffffffffff), v747
    0x75e: v75e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x773: v773 = AND v75e(0xffffffffffffffffffffffffffffffffffffffff), v75d
    0x775: MSTORE v745(0x0), v773
    0x776: v776(0x20) = CONST 
    0x778: v778(0x20) = ADD v776(0x20), v745(0x0)
    0x77b: MSTORE v778(0x20), v743(0x2)
    0x77c: v77c(0x20) = CONST 
    0x77e: v77e(0x40) = ADD v77c(0x20), v778(0x20)
    0x77f: v77f(0x0) = CONST 
    0x781: v781 = SHA3 v77f(0x0), v77e(0x40)
    0x784: SSTORE v781, v741_0
    0x786: v786 = CALLER 
    0x787: v787(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79c: v79c = AND v787(0xffffffffffffffffffffffffffffffffffffffff), v786
    0x79d: v79d(0x8fc) = CONST 
    0x7a3: v7a3 = ISZERO v6c5_0
    0x7a4: v7a4 = MUL v7a3, v79d(0x8fc)
    0x7a6: v7a6(0x40) = CONST 
    0x7a8: v7a8 = MLOAD v7a6(0x40)
    0x7a9: v7a9(0x0) = CONST 
    0x7ab: v7ab(0x40) = CONST 
    0x7ad: v7ad = MLOAD v7ab(0x40)
    0x7b0: v7b0 = SUB v7a8, v7ad
    0x7b5: v7b5 = CALL v7a4, v79c, v6c5_0, v7ad, v7b0, v7ad, v7a9(0x0)
    0x7bb: v7bb = ISZERO v7b5
    0x7bd: v7bd = ISZERO v7bb
    0x7be: v7be(0x7cb) = CONST 
    0x7c1: JUMPI v7be(0x7cb), v7bd

    Begin block 0x7c2
    prev=[0x742], succ=[]
    =================================
    0x7c2: v7c2 = RETURNDATASIZE 
    0x7c3: v7c3(0x0) = CONST 
    0x7c6: RETURNDATACOPY v7c3(0x0), v7c3(0x0), v7c2
    0x7c7: v7c7 = RETURNDATASIZE 
    0x7c8: v7c8(0x0) = CONST 
    0x7ca: REVERT v7c8(0x0), v7c7

    Begin block 0x7cb
    prev=[0x742], succ=[0x7ead]
    =================================
    0x7cd: v7cd(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0x7ee: v7ee = CALLER 
    0x7f0: v7f0(0x40) = CONST 
    0x7f2: v7f2 = MLOAD v7f0(0x40)
    0x7f5: v7f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x80a: v80a = AND v7f5(0xffffffffffffffffffffffffffffffffffffffff), v7ee
    0x80b: v80b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x820: v820 = AND v80b(0xffffffffffffffffffffffffffffffffffffffff), v80a
    0x822: MSTORE v7f2, v820
    0x823: v823(0x20) = CONST 
    0x825: v825 = ADD v823(0x20), v7f2
    0x828: MSTORE v825, v6c5_0
    0x829: v829(0x20) = CONST 
    0x82b: v82b = ADD v829(0x20), v825
    0x830: v830(0x40) = CONST 
    0x832: v832 = MLOAD v830(0x40)
    0x835: v835 = SUB v82b, v832
    0x837: LOG1 v832, v835, v7cd(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364)
    0x2aee: v2aee(0x7ead) = CONST 
    0x2b0e: JUMP v2aee(0x7ead)

    Begin block 0x7ead
    prev=[0x7cb], succ=[0x7f41]
    =================================
    0x7eae: v7eae(0x1) = CONST 
    0x7eb2: v7eb2(0x7f41) = CONST 
    0x7eb5: JUMP v7eb2(0x7f41)

    Begin block 0x7f41
    prev=[0x7ead], succ=[]
    =================================
    0x7f44: RETURNPRIVATE v66carg0, v7eae(0x1)

    Begin block 0x7e3c
    prev=[0x6e8], succ=[0x7f1e]
    =================================
    0x7e3d: v7e3d(0x1) = CONST 
    0x7e41: v7e41(0x7f1e) = CONST 
    0x7e44: JUMP v7e41(0x7f1e)

    Begin block 0x7f1e
    prev=[0x7e3c], succ=[]
    =================================
    0x7f21: RETURNPRIVATE v66carg0, v7e3d(0x1)

    Begin block 0x841
    prev=[0x6c6], succ=[0x7ed5]
    =================================
    0x842: v842(0x0) = CONST 
    0x34ee: v34ee(0x7ed5) = CONST 
    0x350e: JUMP v34ee(0x7ed5)

    Begin block 0x7ed5
    prev=[0x841], succ=[]
    =================================
    0x7ed8: RETURNPRIVATE v66carg0, v842(0x0)

}

function 0x84a(v84aarg0, v84aarg1, v84aarg2) private {
    Begin block 0x84a
    prev=[], succ=[0x85d, 0x85e]
    =================================
    0x84b: v84b(0x0) = CONST 
    0x850: v850 = ADD v84aarg1, v84aarg0
    0x855: v855 = LT v850, v84aarg1
    0x856: v856 = ISZERO v855
    0x857: v857 = ISZERO v856
    0x858: v858 = ISZERO v857
    0x859: v859(0x85e) = CONST 
    0x85c: JUMPI v859(0x85e), v858

    Begin block 0x85d
    prev=[0x84a], succ=[]
    =================================
    0x85d: THROW 

    Begin block 0x85e
    prev=[0x84a], succ=[]
    =================================
    0x867: RETURNPRIVATE v84aarg2, v850

}

function 0x868(v868arg0, v868arg1, v868arg2) private {
    Begin block 0x868
    prev=[], succ=[0x875, 0x876]
    =================================
    0x869: v869(0x0) = CONST 
    0x86f: v86f = ISZERO v868arg0
    0x870: v870 = ISZERO v86f
    0x871: v871(0x876) = CONST 
    0x874: JUMPI v871(0x876), v870

    Begin block 0x875
    prev=[0x868], succ=[]
    =================================
    0x875: THROW 

    Begin block 0x876
    prev=[0x868], succ=[]
    =================================
    0x877: v877 = DIV v868arg1, v868arg0
    0x882: RETURNPRIVATE v868arg2, v877

}

function 0x883(v883arg0, v883arg1, v883arg2) private {
    Begin block 0x883
    prev=[], succ=[0x890, 0x898]
    =================================
    0x884: v884(0x0) = CONST 
    0x887: v887(0x0) = CONST 
    0x88a: v88a = EQ v883arg1, v887(0x0)
    0x88b: v88b = ISZERO v88a
    0x88c: v88c(0x898) = CONST 
    0x88f: JUMPI v88c(0x898), v88b

    Begin block 0x890
    prev=[0x883], succ=[0x7e87]
    =================================
    0x890: v890(0x0) = CONST 
    0x894: v894(0x7e87) = CONST 
    0x897: JUMP v894(0x7e87)

    Begin block 0x7e87
    prev=[0x890], succ=[]
    =================================
    0x7e8d: RETURNPRIVATE v883arg2, v890(0x0)

    Begin block 0x898
    prev=[0x883], succ=[0x8a8, 0x8a9]
    =================================
    0x89b: v89b = MUL v883arg1, v883arg0
    0x8a2: v8a2 = ISZERO v883arg1
    0x8a3: v8a3 = ISZERO v8a2
    0x8a4: v8a4(0x8a9) = CONST 
    0x8a7: JUMPI v8a4(0x8a9), v8a3

    Begin block 0x8a8
    prev=[0x898], succ=[]
    =================================
    0x8a8: THROW 

    Begin block 0x8a9
    prev=[0x898], succ=[0x8b2, 0x8b3]
    =================================
    0x8aa: v8aa = DIV v89b, v883arg1
    0x8ab: v8ab = EQ v8aa, v883arg0
    0x8ac: v8ac = ISZERO v8ab
    0x8ad: v8ad = ISZERO v8ac
    0x8ae: v8ae(0x8b3) = CONST 
    0x8b1: JUMPI v8ae(0x8b3), v8ad

    Begin block 0x8b2
    prev=[0x8a9], succ=[]
    =================================
    0x8b2: THROW 

    Begin block 0x8b3
    prev=[0x8a9], succ=[0x7ef8]
    =================================
    0x3eee: v3eee(0x7ef8) = CONST 
    0x3f0e: JUMP v3eee(0x7ef8)

    Begin block 0x7ef8
    prev=[0x8b3], succ=[]
    =================================
    0x7efe: RETURNPRIVATE v883arg2, v89b

}

function 0x9c7(v9c7arg0) private {
    Begin block 0x9c7
    prev=[], succ=[0x9d2]
    =================================
    0x9c8: v9c8(0x0) = CONST 
    0x9ca: v9ca(0x9d2) = CONST 
    0x9cd: v9cd = CALLER 
    0x9ce: v9ce(0x9dd) = CONST 
    0x9d1: v9d1_0 = CALLPRIVATE v9ce(0x9dd), v9cd, v9ca(0x9d2)

    Begin block 0x9d2
    prev=[0x9c7], succ=[]
    =================================
    0x9d6: RETURNPRIVATE v9c7arg0, v9d1_0

}

function 0x9dd(v9ddarg0, v9ddarg1) private {
    Begin block 0x9dd
    prev=[], succ=[0xa3c]
    =================================
    0x9de: v9de(0x0) = CONST 
    0x9e1: v9e1(0x0) = CONST 
    0x9e4: v9e4(0x0) = CONST 
    0x9e6: v9e6(0xa4a) = CONST 
    0x9e9: v9e9(0x3c) = CONST 
    0x9eb: v9eb(0xa3c) = CONST 
    0x9ee: v9ee(0x1) = CONST 
    0x9f0: v9f0(0x0) = CONST 
    0x9f3: v9f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa08: va08 = AND v9f3(0xffffffffffffffffffffffffffffffffffffffff), v9ddarg0
    0xa09: va09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1e: va1e = AND va09(0xffffffffffffffffffffffffffffffffffffffff), va08
    0xa20: MSTORE v9f0(0x0), va1e
    0xa21: va21(0x20) = CONST 
    0xa23: va23(0x20) = ADD va21(0x20), v9f0(0x0)
    0xa26: MSTORE va23(0x20), v9ee(0x1)
    0xa27: va27(0x20) = CONST 
    0xa29: va29(0x40) = ADD va27(0x20), va23(0x20)
    0xa2a: va2a(0x0) = CONST 
    0xa2c: va2c = SHA3 va2a(0x0), va29(0x40)
    0xa2d: va2d = SLOAD va2c
    0xa2e: va2e = TIMESTAMP 
    0xa2f: va2f(0xb3e) = CONST 
    0xa35: va35(0xffffffff) = CONST 
    0xa3a: va3a(0xb3e) = AND va35(0xffffffff), va2f(0xb3e)
    0xa3b: va3b_0 = CALLPRIVATE va3a(0xb3e), va2d, va2e, v9eb(0xa3c)

    Begin block 0xa3c
    prev=[0x9dd], succ=[0xa4a]
    =================================
    0xa3d: va3d(0x868) = CONST 
    0xa43: va43(0xffffffff) = CONST 
    0xa48: va48(0x868) = AND va43(0xffffffff), va3d(0x868)
    0xa49: va49_0 = CALLPRIVATE va48(0x868), v9e9(0x3c), va3b_0, v9e6(0xa4a)

    Begin block 0xa4a
    prev=[0xa3c], succ=[0xaa4]
    =================================
    0xa4d: va4d(0xab2) = CONST 
    0xa50: va50(0x64) = CONST 
    0xa52: va52(0xaa4) = CONST 
    0xa55: va55(0x4) = CONST 
    0xa57: va57 = SLOAD va55(0x4)
    0xa58: va58(0x0) = CONST 
    0xa5c: va5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa71: va71 = AND va5c(0xffffffffffffffffffffffffffffffffffffffff), v9ddarg0
    0xa72: va72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa87: va87 = AND va72(0xffffffffffffffffffffffffffffffffffffffff), va71
    0xa89: MSTORE va58(0x0), va87
    0xa8a: va8a(0x20) = CONST 
    0xa8c: va8c(0x20) = ADD va8a(0x20), va58(0x0)
    0xa8f: MSTORE va8c(0x20), va58(0x0)
    0xa90: va90(0x20) = CONST 
    0xa92: va92(0x40) = ADD va90(0x20), va8c(0x20)
    0xa93: va93(0x0) = CONST 
    0xa95: va95 = SHA3 va93(0x0), va92(0x40)
    0xa96: va96 = SLOAD va95
    0xa97: va97(0x883) = CONST 
    0xa9d: va9d(0xffffffff) = CONST 
    0xaa2: vaa2(0x883) = AND va9d(0xffffffff), va97(0x883)
    0xaa3: vaa3_0 = CALLPRIVATE vaa2(0x883), va57, va96, va52(0xaa4)

    Begin block 0xaa4
    prev=[0xa4a], succ=[0xab2]
    =================================
    0xaa5: vaa5(0x868) = CONST 
    0xaab: vaab(0xffffffff) = CONST 
    0xab0: vab0(0x868) = AND vaab(0xffffffff), vaa5(0x868)
    0xab1: vab1_0 = CALLPRIVATE vab0(0x868), va50(0x64), vaa3_0, va4d(0xab2)

    Begin block 0xab2
    prev=[0xaa4], succ=[0xace]
    =================================
    0xab5: vab5(0xadc) = CONST 
    0xab8: vab8(0x11940) = CONST 
    0xabc: vabc(0xace) = CONST 
    0xac1: vac1(0x883) = CONST 
    0xac7: vac7(0xffffffff) = CONST 
    0xacc: vacc(0x883) = AND vac7(0xffffffff), vac1(0x883)
    0xacd: vacd_0 = CALLPRIVATE vacc(0x883), va49_0, vab1_0, vabc(0xace)

    Begin block 0xace
    prev=[0xab2], succ=[0xadc]
    =================================
    0xacf: vacf(0x868) = CONST 
    0xad5: vad5(0xffffffff) = CONST 
    0xada: vada(0x868) = AND vad5(0xffffffff), vacf(0x868)
    0xadb: vadb_0 = CALLPRIVATE vada(0x868), vab8(0x11940), vacd_0, vab5(0xadc)

    Begin block 0xadc
    prev=[0xace], succ=[0xb30]
    =================================
    0xadf: vadf(0xb30) = CONST 
    0xae2: vae2(0x2) = CONST 
    0xae4: vae4(0x0) = CONST 
    0xae7: vae7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafc: vafc = AND vae7(0xffffffffffffffffffffffffffffffffffffffff), v9ddarg0
    0xafd: vafd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb12: vb12 = AND vafd(0xffffffffffffffffffffffffffffffffffffffff), vafc
    0xb14: MSTORE vae4(0x0), vb12
    0xb15: vb15(0x20) = CONST 
    0xb17: vb17(0x20) = ADD vb15(0x20), vae4(0x0)
    0xb1a: MSTORE vb17(0x20), vae2(0x2)
    0xb1b: vb1b(0x20) = CONST 
    0xb1d: vb1d(0x40) = ADD vb1b(0x20), vb17(0x20)
    0xb1e: vb1e(0x0) = CONST 
    0xb20: vb20 = SHA3 vb1e(0x0), vb1d(0x40)
    0xb21: vb21 = SLOAD vb20
    0xb23: vb23(0xb3e) = CONST 
    0xb29: vb29(0xffffffff) = CONST 
    0xb2e: vb2e(0xb3e) = AND vb29(0xffffffff), vb23(0xb3e)
    0xb2f: vb2f_0 = CALLPRIVATE vb2e(0xb3e), vb21, vadb_0, vadf(0xb30)

    Begin block 0xb30
    prev=[0xadc], succ=[]
    =================================
    0xb3d: RETURNPRIVATE v9ddarg1, vb2f_0

}

function fallback()() public {
    Begin block 0xa4
    prev=[], succ=[0xb1, 0xb5]
    =================================
    0xa5: va5(0x3) = CONST 
    0xa7: va7 = SLOAD va5(0x3)
    0xa8: va8 = CALLVALUE 
    0xa9: va9 = LT va8, va7
    0xaa: vaa = ISZERO va9
    0xab: vab = ISZERO vaa
    0xac: vac = ISZERO vab
    0xad: vad(0xb5) = CONST 
    0xb0: JUMPI vad(0xb5), vac

    Begin block 0xb1
    prev=[0xa4], succ=[]
    =================================
    0xb1: vb1(0x0) = CONST 
    0xb4: REVERT vb1(0x0), vb1(0x0)

    Begin block 0xb5
    prev=[0xa4], succ=[0xfd, 0x150]
    =================================
    0xb6: vb6(0x0) = CONST 
    0xb9: vb9(0x0) = CONST 
    0xbb: vbb = CALLER 
    0xbc: vbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd1: vd1 = AND vbc(0xffffffffffffffffffffffffffffffffffffffff), vbb
    0xd2: vd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7: ve7 = AND vd2(0xffffffffffffffffffffffffffffffffffffffff), vd1
    0xe9: MSTORE vb9(0x0), ve7
    0xea: vea(0x20) = CONST 
    0xec: vec(0x20) = ADD vea(0x20), vb9(0x0)
    0xef: MSTORE vec(0x20), vb6(0x0)
    0xf0: vf0(0x20) = CONST 
    0xf2: vf2(0x40) = ADD vf0(0x20), vec(0x20)
    0xf3: vf3(0x0) = CONST 
    0xf5: vf5 = SHA3 vf3(0x0), vf2(0x40)
    0xf6: vf6 = SLOAD vf5
    0xf7: vf7 = GT vf6, vb6(0x0)
    0xf8: vf8 = ISZERO vf7
    0xf9: vf9(0x150) = CONST 
    0xfc: JUMPI vf9(0x150), vf8

    Begin block 0xfd
    prev=[0xb5], succ=[0x104]
    =================================
    0xfd: vfd(0x104) = CONST 
    0x100: v100(0x66c) = CONST 
    0x103: v103_0 = CALLPRIVATE v100(0x66c), vfd(0x104)

    Begin block 0x104
    prev=[0xfd], succ=[0x10a, 0x14f]
    =================================
    0x105: v105 = ISZERO v103_0
    0x106: v106(0x14f) = CONST 
    0x109: JUMPI v106(0x14f), v105

    Begin block 0x10a
    prev=[0x104], succ=[0x14f]
    =================================
    0x10a: v10a(0x0) = CONST 
    0x10c: v10c(0x2) = CONST 
    0x10e: v10e(0x0) = CONST 
    0x110: v110 = CALLER 
    0x111: v111(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126: v126 = AND v111(0xffffffffffffffffffffffffffffffffffffffff), v110
    0x127: v127(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c: v13c = AND v127(0xffffffffffffffffffffffffffffffffffffffff), v126
    0x13e: MSTORE v10e(0x0), v13c
    0x13f: v13f(0x20) = CONST 
    0x141: v141(0x20) = ADD v13f(0x20), v10e(0x0)
    0x144: MSTORE v141(0x20), v10c(0x2)
    0x145: v145(0x20) = CONST 
    0x147: v147(0x40) = ADD v145(0x20), v141(0x20)
    0x148: v148(0x0) = CONST 
    0x14a: v14a = SHA3 v148(0x0), v147(0x40)
    0x14d: SSTORE v14a, v10a(0x0)
    0x16ee: v16ee(0x14f) = CONST 
    0x170e: JUMP v16ee(0x14f)

    Begin block 0x14f
    prev=[0x104, 0x10a], succ=[0x150]
    =================================
    0x20ee: v20ee(0x150) = CONST 
    0x210e: JUMP v20ee(0x150)

    Begin block 0x150
    prev=[0xb5, 0x14f], succ=[0x1a1]
    =================================
    0x151: v151(0x1a1) = CONST 
    0x154: v154 = CALLVALUE 
    0x155: v155(0x0) = CONST 
    0x158: v158 = CALLER 
    0x159: v159(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e: v16e = AND v159(0xffffffffffffffffffffffffffffffffffffffff), v158
    0x16f: v16f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x184: v184 = AND v16f(0xffffffffffffffffffffffffffffffffffffffff), v16e
    0x186: MSTORE v155(0x0), v184
    0x187: v187(0x20) = CONST 
    0x189: v189(0x20) = ADD v187(0x20), v155(0x0)
    0x18c: MSTORE v189(0x20), v155(0x0)
    0x18d: v18d(0x20) = CONST 
    0x18f: v18f(0x40) = ADD v18d(0x20), v189(0x20)
    0x190: v190(0x0) = CONST 
    0x192: v192 = SHA3 v190(0x0), v18f(0x40)
    0x193: v193 = SLOAD v192
    0x194: v194(0x84a) = CONST 
    0x19a: v19a(0xffffffff) = CONST 
    0x19f: v19f(0x84a) = AND v19a(0xffffffff), v194(0x84a)
    0x1a0: v1a0_0 = CALLPRIVATE v19f(0x84a), v154, v193, v151(0x1a1)

    Begin block 0x1a1
    prev=[0x150], succ=[0x27c]
    =================================
    0x1a2: v1a2(0x0) = CONST 
    0x1a5: v1a5 = CALLER 
    0x1a6: v1a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bb: v1bb = AND v1a6(0xffffffffffffffffffffffffffffffffffffffff), v1a5
    0x1bc: v1bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d1: v1d1 = AND v1bc(0xffffffffffffffffffffffffffffffffffffffff), v1bb
    0x1d3: MSTORE v1a2(0x0), v1d1
    0x1d4: v1d4(0x20) = CONST 
    0x1d6: v1d6(0x20) = ADD v1d4(0x20), v1a2(0x0)
    0x1d9: MSTORE v1d6(0x20), v1a2(0x0)
    0x1da: v1da(0x20) = CONST 
    0x1dc: v1dc(0x40) = ADD v1da(0x20), v1d6(0x20)
    0x1dd: v1dd(0x0) = CONST 
    0x1df: v1df = SHA3 v1dd(0x0), v1dc(0x40)
    0x1e2: SSTORE v1df, v1a0_0
    0x1e4: v1e4 = TIMESTAMP 
    0x1e5: v1e5(0x1) = CONST 
    0x1e7: v1e7(0x0) = CONST 
    0x1e9: v1e9 = CALLER 
    0x1ea: v1ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ff: v1ff = AND v1ea(0xffffffffffffffffffffffffffffffffffffffff), v1e9
    0x200: v200(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x215: v215 = AND v200(0xffffffffffffffffffffffffffffffffffffffff), v1ff
    0x217: MSTORE v1e7(0x0), v215
    0x218: v218(0x20) = CONST 
    0x21a: v21a(0x20) = ADD v218(0x20), v1e7(0x0)
    0x21d: MSTORE v21a(0x20), v1e5(0x1)
    0x21e: v21e(0x20) = CONST 
    0x220: v220(0x40) = ADD v21e(0x20), v21a(0x20)
    0x221: v221(0x0) = CONST 
    0x223: v223 = SHA3 v221(0x0), v220(0x40)
    0x226: SSTORE v223, v1e4
    0x228: v228(0x5) = CONST 
    0x22a: v22a(0x0) = CONST 
    0x22d: v22d = SLOAD v228(0x5)
    0x22f: v22f(0x100) = CONST 
    0x232: v232(0x1) = EXP v22f(0x100), v22a(0x0)
    0x234: v234 = DIV v22d, v232(0x1)
    0x235: v235(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24a: v24a = AND v235(0xffffffffffffffffffffffffffffffffffffffff), v234
    0x24b: v24b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x260: v260 = AND v24b(0xffffffffffffffffffffffffffffffffffffffff), v24a
    0x261: v261(0x8fc) = CONST 
    0x264: v264(0x28a) = CONST 
    0x267: v267(0x5) = CONST 
    0x269: v269(0x27c) = CONST 
    0x26c: v26c(0x64) = CONST 
    0x26e: v26e = CALLVALUE 
    0x26f: v26f(0x868) = CONST 
    0x275: v275(0xffffffff) = CONST 
    0x27a: v27a(0x868) = AND v275(0xffffffff), v26f(0x868)
    0x27b: v27b_0 = CALLPRIVATE v27a(0x868), v26c(0x64), v26e, v269(0x27c)

    Begin block 0x27c
    prev=[0x1a1], succ=[0x28a]
    =================================
    0x27d: v27d(0x883) = CONST 
    0x283: v283(0xffffffff) = CONST 
    0x288: v288(0x883) = AND v283(0xffffffff), v27d(0x883)
    0x289: v289_0 = CALLPRIVATE v288(0x883), v267(0x5), v27b_0, v264(0x28a)

    Begin block 0x28a
    prev=[0x27c], succ=[0x2ac, 0x2b5]
    =================================
    0x28d: v28d = ISZERO v289_0
    0x28e: v28e = MUL v28d, v261(0x8fc)
    0x290: v290(0x40) = CONST 
    0x292: v292 = MLOAD v290(0x40)
    0x293: v293(0x0) = CONST 
    0x295: v295(0x40) = CONST 
    0x297: v297 = MLOAD v295(0x40)
    0x29a: v29a = SUB v292, v297
    0x29f: v29f = CALL v28e, v260, v289_0, v297, v29a, v297, v293(0x0)
    0x2a5: v2a5 = ISZERO v29f
    0x2a7: v2a7 = ISZERO v2a5
    0x2a8: v2a8(0x2b5) = CONST 
    0x2ab: JUMPI v2a8(0x2b5), v2a7

    Begin block 0x2ac
    prev=[0x28a], succ=[]
    =================================
    0x2ac: v2ac = RETURNDATASIZE 
    0x2ad: v2ad(0x0) = CONST 
    0x2b0: RETURNDATACOPY v2ad(0x0), v2ad(0x0), v2ac
    0x2b1: v2b1 = RETURNDATASIZE 
    0x2b2: v2b2(0x0) = CONST 
    0x2b4: REVERT v2b2(0x0), v2b1

    Begin block 0x2b5
    prev=[0x28a], succ=[0x30b]
    =================================
    0x2b7: v2b7(0x8) = CONST 
    0x2b9: v2b9(0x0) = CONST 
    0x2bc: v2bc = SLOAD v2b7(0x8)
    0x2be: v2be(0x100) = CONST 
    0x2c1: v2c1(0x1) = EXP v2be(0x100), v2b9(0x0)
    0x2c3: v2c3 = DIV v2bc, v2c1(0x1)
    0x2c4: v2c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d9: v2d9 = AND v2c4(0xffffffffffffffffffffffffffffffffffffffff), v2c3
    0x2da: v2da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ef: v2ef = AND v2da(0xffffffffffffffffffffffffffffffffffffffff), v2d9
    0x2f0: v2f0(0x8fc) = CONST 
    0x2f3: v2f3(0x319) = CONST 
    0x2f6: v2f6(0x5) = CONST 
    0x2f8: v2f8(0x30b) = CONST 
    0x2fb: v2fb(0x64) = CONST 
    0x2fd: v2fd = CALLVALUE 
    0x2fe: v2fe(0x868) = CONST 
    0x304: v304(0xffffffff) = CONST 
    0x309: v309(0x868) = AND v304(0xffffffff), v2fe(0x868)
    0x30a: v30a_0 = CALLPRIVATE v309(0x868), v2fb(0x64), v2fd, v2f8(0x30b)

    Begin block 0x30b
    prev=[0x2b5], succ=[0x319]
    =================================
    0x30c: v30c(0x883) = CONST 
    0x312: v312(0xffffffff) = CONST 
    0x317: v317(0x883) = AND v312(0xffffffff), v30c(0x883)
    0x318: v318_0 = CALLPRIVATE v317(0x883), v2f6(0x5), v30a_0, v2f3(0x319)

    Begin block 0x319
    prev=[0x30b], succ=[0x33b, 0x344]
    =================================
    0x31c: v31c = ISZERO v318_0
    0x31d: v31d = MUL v31c, v2f0(0x8fc)
    0x31f: v31f(0x40) = CONST 
    0x321: v321 = MLOAD v31f(0x40)
    0x322: v322(0x0) = CONST 
    0x324: v324(0x40) = CONST 
    0x326: v326 = MLOAD v324(0x40)
    0x329: v329 = SUB v321, v326
    0x32e: v32e = CALL v31d, v2ef, v318_0, v326, v329, v326, v322(0x0)
    0x334: v334 = ISZERO v32e
    0x336: v336 = ISZERO v334
    0x337: v337(0x344) = CONST 
    0x33a: JUMPI v337(0x344), v336

    Begin block 0x33b
    prev=[0x319], succ=[]
    =================================
    0x33b: v33b = RETURNDATASIZE 
    0x33c: v33c(0x0) = CONST 
    0x33f: RETURNDATACOPY v33c(0x0), v33c(0x0), v33b
    0x340: v340 = RETURNDATASIZE 
    0x341: v341(0x0) = CONST 
    0x343: REVERT v341(0x0), v340

    Begin block 0x344
    prev=[0x319], succ=[]
    =================================
    0x346: v346(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e) = CONST 
    0x367: v367 = CALLER 
    0x368: v368 = CALLVALUE 
    0x369: v369(0x40) = CONST 
    0x36b: v36b = MLOAD v369(0x40)
    0x36e: v36e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x383: v383 = AND v36e(0xffffffffffffffffffffffffffffffffffffffff), v367
    0x384: v384(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x399: v399 = AND v384(0xffffffffffffffffffffffffffffffffffffffff), v383
    0x39b: MSTORE v36b, v399
    0x39c: v39c(0x20) = CONST 
    0x39e: v39e = ADD v39c(0x20), v36b
    0x3a1: MSTORE v39e, v368
    0x3a2: v3a2(0x20) = CONST 
    0x3a4: v3a4 = ADD v3a2(0x20), v39e
    0x3a9: v3a9(0x40) = CONST 
    0x3ab: v3ab = MLOAD v3a9(0x40)
    0x3ae: v3ae = SUB v3a4, v3ab
    0x3b0: LOG1 v3ab, v3ae, v346(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e)
    0x3b1: STOP 

}

function 0xb3e(vb3earg0, vb3earg1, vb3earg2) private {
    Begin block 0xb3e
    prev=[], succ=[0xb4b, 0xb4c]
    =================================
    0xb3f: vb3f(0x0) = CONST 
    0xb43: vb43 = GT vb3earg0, vb3earg1
    0xb44: vb44 = ISZERO vb43
    0xb45: vb45 = ISZERO vb44
    0xb46: vb46 = ISZERO vb45
    0xb47: vb47(0xb4c) = CONST 
    0xb4a: JUMPI vb47(0xb4c), vb46

    Begin block 0xb4b
    prev=[0xb3e], succ=[]
    =================================
    0xb4b: THROW 

    Begin block 0xb4c
    prev=[0xb3e], succ=[]
    =================================
    0xb4f: vb4f = SUB vb3earg1, vb3earg0
    0xb56: RETURNPRIVATE vb3earg2, vb4f

}

