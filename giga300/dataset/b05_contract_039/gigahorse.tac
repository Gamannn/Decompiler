// ---- Gigahorse recovered facts ----
// Contract: b05_contract_039
// Public functions (11):
//   changeRate(uint256)  [0x74e7493b]
//   currentRate()  [0xf9f8bdb7]
//   fallback()  [0x00000000]
//   finish()  [0xd56b2889]
//   getEther(uint256)  [0xf04961ba]
//   limitTokenForSale()  [0x5f6d329]
//   owner()  [0x8da5cb5b]
//   remainTokens()  [0xce0befcf]
//   token()  [0xfc0c546a]
//   transferOwnership(address)  [0xf2fde38b]
//   wallet()  [0x521eb273]
// Storage (5 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
// Access-guarded functions (4):
//   changeRate(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   finish() guarded by stor0x0_0_19 [owner/access-guarded]
//   getEther(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xcc74]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x5e74: v5e74(0xcc74) = CONST 
    0x5e94: JUMPI v5e74(0xcc74), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0xd674]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x5f6d329) = CONST 
    0x3c: v3c = EQ v37(0x5f6d329), v35
    0x6874: v6874(0xd674) = CONST 
    0x6894: JUMPI v6874(0xd674), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xe074]
    =================================
    0x42: v42(0x521eb273) = CONST 
    0x47: v47 = EQ v42(0x521eb273), v35
    0x7274: v7274(0xe074) = CONST 
    0x7294: JUMPI v7274(0xe074), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xea74]
    =================================
    0x4d: v4d(0x74e7493b) = CONST 
    0x52: v52 = EQ v4d(0x74e7493b), v35
    0x7c74: v7c74(0xea74) = CONST 
    0x7c94: JUMPI v7c74(0xea74), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xf474]
    =================================
    0x58: v58(0x8da5cb5b) = CONST 
    0x5d: v5d = EQ v58(0x8da5cb5b), v35
    0x8674: v8674(0xf474) = CONST 
    0x8694: JUMPI v8674(0xf474), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xfe74]
    =================================
    0x63: v63(0xce0befcf) = CONST 
    0x68: v68 = EQ v63(0xce0befcf), v35
    0x9074: v9074(0xfe74) = CONST 
    0x9094: JUMPI v9074(0xfe74), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x10874]
    =================================
    0x6e: v6e(0xd56b2889) = CONST 
    0x73: v73 = EQ v6e(0xd56b2889), v35
    0x9a74: v9a74(0x10874) = CONST 
    0x9a94: JUMPI v9a74(0x10874), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x11274]
    =================================
    0x79: v79(0xf04961ba) = CONST 
    0x7e: v7e = EQ v79(0xf04961ba), v35
    0xa474: va474(0x11274) = CONST 
    0xa494: JUMPI va474(0x11274), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x11c74]
    =================================
    0x84: v84(0xf2fde38b) = CONST 
    0x89: v89 = EQ v84(0xf2fde38b), v35
    0xae74: vae74(0x11c74) = CONST 
    0xae94: JUMPI vae74(0x11c74), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x12674]
    =================================
    0x8f: v8f(0xf9f8bdb7) = CONST 
    0x94: v94 = EQ v8f(0xf9f8bdb7), v35
    0xb874: vb874(0x12674) = CONST 
    0xb894: JUMPI vb874(0x12674), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xcc74, 0x13074]
    =================================
    0x9a: v9a(0xfc0c546a) = CONST 
    0x9f: v9f = EQ v9a(0xfc0c546a), v35
    0xc274: vc274(0x13074) = CONST 
    0xc294: JUMPI vc274(0x13074), v9f

    Begin block 0xcc74
    prev=[0x0, 0x99], succ=[]
    =================================
    0xcc94: vcc94(0xa4) = CONST 
    0xccb4: CALLPRIVATE vcc94(0xa4)

    Begin block 0x13074
    prev=[0x99], succ=[]
    =================================
    0x13094: v13094(0x4a8) = CONST 
    0x130b4: CALLPRIVATE v13094(0x4a8)

    Begin block 0x12674
    prev=[0x8e], succ=[]
    =================================
    0x12694: v12694(0x47d) = CONST 
    0x126b4: CALLPRIVATE v12694(0x47d)

    Begin block 0x11c74
    prev=[0x83], succ=[]
    =================================
    0x11c94: v11c94(0x43a) = CONST 
    0x11cb4: CALLPRIVATE v11c94(0x43a)

    Begin block 0x11274
    prev=[0x78], succ=[]
    =================================
    0x11294: v11294(0x40d) = CONST 
    0x112b4: CALLPRIVATE v11294(0x40d)

    Begin block 0x10874
    prev=[0x6d], succ=[]
    =================================
    0x10894: v10894(0x3f6) = CONST 
    0x108b4: CALLPRIVATE v10894(0x3f6)

    Begin block 0xfe74
    prev=[0x62], succ=[]
    =================================
    0xfe94: vfe94(0x3cb) = CONST 
    0xfeb4: CALLPRIVATE vfe94(0x3cb)

    Begin block 0xf474
    prev=[0x57], succ=[]
    =================================
    0xf494: vf494(0x374) = CONST 
    0xf4b4: CALLPRIVATE vf494(0x374)

    Begin block 0xea74
    prev=[0x4c], succ=[]
    =================================
    0xea94: vea94(0x347) = CONST 
    0xeab4: CALLPRIVATE vea94(0x347)

    Begin block 0xe074
    prev=[0x41], succ=[]
    =================================
    0xe094: ve094(0x2f0) = CONST 
    0xe0b4: CALLPRIVATE ve094(0x2f0)

    Begin block 0xd674
    prev=[0xd], succ=[]
    =================================
    0xd694: vd694(0x2c5) = CONST 
    0xd6b4: CALLPRIVATE vd694(0x2c5)

}

function limitTokenForSale()() public {
    Begin block 0x2c5
    prev=[], succ=[0x2cd, 0x2d1]
    =================================
    0x2c6: v2c6 = CALLVALUE 
    0x2c8: v2c8 = ISZERO v2c6
    0x2c9: v2c9(0x2d1) = CONST 
    0x2cc: JUMPI v2c9(0x2d1), v2c8

    Begin block 0x2cd
    prev=[0x2c5], succ=[]
    =================================
    0x2cd: v2cd(0x0) = CONST 
    0x2d0: REVERT v2cd(0x0), v2cd(0x0)

    Begin block 0x2d1
    prev=[0x2c5], succ=[0x537]
    =================================
    0x2d3: v2d3(0x2da) = CONST 
    0x2d6: v2d6(0x537) = CONST 
    0x2d9: JUMP v2d6(0x537)

    Begin block 0x537
    prev=[0x2d1], succ=[0x2da]
    =================================
    0x538: v538(0x4) = CONST 
    0x53a: v53a = SLOAD v538(0x4)
    0x53c: JUMP v2d3(0x2da)

    Begin block 0x2da
    prev=[0x537], succ=[]
    =================================
    0x2db: v2db(0x40) = CONST 
    0x2dd: v2dd = MLOAD v2db(0x40)
    0x2e1: MSTORE v2dd, v53a
    0x2e2: v2e2(0x20) = CONST 
    0x2e4: v2e4 = ADD v2e2(0x20), v2dd
    0x2e8: v2e8(0x40) = CONST 
    0x2ea: v2ea = MLOAD v2e8(0x40)
    0x2ed: v2ed = SUB v2e4, v2ea
    0x2ef: RETURN v2ea, v2ed

}

function wallet()() public {
    Begin block 0x2f0
    prev=[], succ=[0x2f8, 0x2fc]
    =================================
    0x2f1: v2f1 = CALLVALUE 
    0x2f3: v2f3 = ISZERO v2f1
    0x2f4: v2f4(0x2fc) = CONST 
    0x2f7: JUMPI v2f4(0x2fc), v2f3

    Begin block 0x2f8
    prev=[0x2f0], succ=[]
    =================================
    0x2f8: v2f8(0x0) = CONST 
    0x2fb: REVERT v2f8(0x0), v2f8(0x0)

    Begin block 0x2fc
    prev=[0x2f0], succ=[0x53d]
    =================================
    0x2fe: v2fe(0x305) = CONST 
    0x301: v301(0x53d) = CONST 
    0x304: JUMP v301(0x53d)

    Begin block 0x53d
    prev=[0x2fc], succ=[0x305]
    =================================
    0x53e: v53e(0x2) = CONST 
    0x540: v540(0x0) = CONST 
    0x543: v543 = SLOAD v53e(0x2)
    0x545: v545(0x100) = CONST 
    0x548: v548(0x1) = EXP v545(0x100), v540(0x0)
    0x54a: v54a = DIV v543, v548(0x1)
    0x54b: v54b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x560: v560 = AND v54b(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0x562: JUMP v2fe(0x305)

    Begin block 0x305
    prev=[0x53d], succ=[]
    =================================
    0x306: v306(0x40) = CONST 
    0x308: v308 = MLOAD v306(0x40)
    0x30b: v30b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x320: v320 = AND v30b(0xffffffffffffffffffffffffffffffffffffffff), v560
    0x321: v321(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x336: v336 = AND v321(0xffffffffffffffffffffffffffffffffffffffff), v320
    0x338: MSTORE v308, v336
    0x339: v339(0x20) = CONST 
    0x33b: v33b = ADD v339(0x20), v308
    0x33f: v33f(0x40) = CONST 
    0x341: v341 = MLOAD v33f(0x40)
    0x344: v344 = SUB v33b, v341
    0x346: RETURN v341, v344

}

function changeRate(uint256)() public {
    Begin block 0x347
    prev=[], succ=[0x34f, 0x353]
    =================================
    0x348: v348 = CALLVALUE 
    0x34a: v34a = ISZERO v348
    0x34b: v34b(0x353) = CONST 
    0x34e: JUMPI v34b(0x353), v34a

    Begin block 0x34f
    prev=[0x347], succ=[]
    =================================
    0x34f: v34f(0x0) = CONST 
    0x352: REVERT v34f(0x0), v34f(0x0)

    Begin block 0x353
    prev=[0x347], succ=[0x563]
    =================================
    0x355: v355(0x372) = CONST 
    0x358: v358(0x4) = CONST 
    0x35b: v35b = CALLDATASIZE 
    0x35c: v35c = SUB v35b, v358(0x4)
    0x35e: v35e = ADD v358(0x4), v35c
    0x362: v362 = CALLDATALOAD v358(0x4)
    0x364: v364(0x20) = CONST 
    0x366: v366(0x24) = ADD v364(0x20), v358(0x4)
    0x36e: v36e(0x563) = CONST 
    0x371: JUMP v36e(0x563)

    Begin block 0x563
    prev=[0x353], succ=[0x5ba, 0x5be]
    =================================
    0x564: v564(0x0) = CONST 
    0x568: v568 = SLOAD v564(0x0)
    0x56a: v56a(0x100) = CONST 
    0x56d: v56d(0x1) = EXP v56a(0x100), v564(0x0)
    0x56f: v56f = DIV v568, v56d(0x1)
    0x570: v570(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x585: v585 = AND v570(0xffffffffffffffffffffffffffffffffffffffff), v56f
    0x586: v586(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59b: v59b = AND v586(0xffffffffffffffffffffffffffffffffffffffff), v585
    0x59c: v59c = CALLER 
    0x59d: v59d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b2: v5b2 = AND v59d(0xffffffffffffffffffffffffffffffffffffffff), v59c
    0x5b3: v5b3 = EQ v5b2, v59b
    0x5b4: v5b4 = ISZERO v5b3
    0x5b5: v5b5 = ISZERO v5b4
    0x5b6: v5b6(0x5be) = CONST 
    0x5b9: JUMPI v5b6(0x5be), v5b5

    Begin block 0x5ba
    prev=[0x563], succ=[]
    =================================
    0x5ba: v5ba(0x0) = CONST 
    0x5bd: REVERT v5ba(0x0), v5ba(0x0)

    Begin block 0x5be
    prev=[0x563], succ=[0x5c9, 0x5cd]
    =================================
    0x5bf: v5bf(0x0) = CONST 
    0x5c2: v5c2 = GT v362, v5bf(0x0)
    0x5c3: v5c3 = ISZERO v5c2
    0x5c4: v5c4 = ISZERO v5c3
    0x5c5: v5c5(0x5cd) = CONST 
    0x5c8: JUMPI v5c5(0x5cd), v5c4

    Begin block 0x5c9
    prev=[0x5be], succ=[]
    =================================
    0x5c9: v5c9(0x0) = CONST 
    0x5cc: REVERT v5c9(0x0), v5c9(0x0)

    Begin block 0x5cd
    prev=[0x5be], succ=[0x372]
    =================================
    0x5cf: v5cf(0x3) = CONST 
    0x5d3: SSTORE v5cf(0x3), v362
    0x5d5: v5d5 = CALLER 
    0x5d6: v5d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5eb: v5eb = AND v5d6(0xffffffffffffffffffffffffffffffffffffffff), v5d5
    0x5ec: v5ec(0xae6f5501f9804864e67131319de4074394eb6002e205e3a057e44899930b401c) = CONST 
    0x60e: v60e(0x40) = CONST 
    0x610: v610 = MLOAD v60e(0x40)
    0x614: MSTORE v610, v362
    0x615: v615(0x20) = CONST 
    0x617: v617 = ADD v615(0x20), v610
    0x61b: v61b(0x40) = CONST 
    0x61d: v61d = MLOAD v61b(0x40)
    0x620: v620 = SUB v617, v61d
    0x622: LOG2 v61d, v620, v5ec(0xae6f5501f9804864e67131319de4074394eb6002e205e3a057e44899930b401c), v5eb
    0x624: JUMP v355(0x372)

    Begin block 0x372
    prev=[0x5cd], succ=[]
    =================================
    0x373: STOP 

}

function owner()() public {
    Begin block 0x374
    prev=[], succ=[0x37c, 0x380]
    =================================
    0x375: v375 = CALLVALUE 
    0x377: v377 = ISZERO v375
    0x378: v378(0x380) = CONST 
    0x37b: JUMPI v378(0x380), v377

    Begin block 0x37c
    prev=[0x374], succ=[]
    =================================
    0x37c: v37c(0x0) = CONST 
    0x37f: REVERT v37c(0x0), v37c(0x0)

    Begin block 0x380
    prev=[0x374], succ=[0x625]
    =================================
    0x382: v382(0x389) = CONST 
    0x385: v385(0x625) = CONST 
    0x388: JUMP v385(0x625)

    Begin block 0x625
    prev=[0x380], succ=[0x389]
    =================================
    0x626: v626(0x0) = CONST 
    0x62a: v62a = SLOAD v626(0x0)
    0x62c: v62c(0x100) = CONST 
    0x62f: v62f(0x1) = EXP v62c(0x100), v626(0x0)
    0x631: v631 = DIV v62a, v62f(0x1)
    0x632: v632(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x647: v647 = AND v632(0xffffffffffffffffffffffffffffffffffffffff), v631
    0x649: JUMP v382(0x389)

    Begin block 0x389
    prev=[0x625], succ=[]
    =================================
    0x38a: v38a(0x40) = CONST 
    0x38c: v38c = MLOAD v38a(0x40)
    0x38f: v38f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a4: v3a4 = AND v38f(0xffffffffffffffffffffffffffffffffffffffff), v647
    0x3a5: v3a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ba: v3ba = AND v3a5(0xffffffffffffffffffffffffffffffffffffffff), v3a4
    0x3bc: MSTORE v38c, v3ba
    0x3bd: v3bd(0x20) = CONST 
    0x3bf: v3bf = ADD v3bd(0x20), v38c
    0x3c3: v3c3(0x40) = CONST 
    0x3c5: v3c5 = MLOAD v3c3(0x40)
    0x3c8: v3c8 = SUB v3bf, v3c5
    0x3ca: RETURN v3c5, v3c8

}

function remainTokens()() public {
    Begin block 0x3cb
    prev=[], succ=[0x3d3, 0x3d7]
    =================================
    0x3cc: v3cc = CALLVALUE 
    0x3ce: v3ce = ISZERO v3cc
    0x3cf: v3cf(0x3d7) = CONST 
    0x3d2: JUMPI v3cf(0x3d7), v3ce

    Begin block 0x3d3
    prev=[0x3cb], succ=[]
    =================================
    0x3d3: v3d3(0x0) = CONST 
    0x3d6: REVERT v3d3(0x0), v3d3(0x0)

    Begin block 0x3d7
    prev=[0x3cb], succ=[0x3e0]
    =================================
    0x3d9: v3d9(0x3e0) = CONST 
    0x3dc: v3dc(0x64a) = CONST 
    0x3df: v3df_0 = CALLPRIVATE v3dc(0x64a), v3d9(0x3e0)

    Begin block 0x3e0
    prev=[0x3d7], succ=[]
    =================================
    0x3e1: v3e1(0x40) = CONST 
    0x3e3: v3e3 = MLOAD v3e1(0x40)
    0x3e7: MSTORE v3e3, v3df_0
    0x3e8: v3e8(0x20) = CONST 
    0x3ea: v3ea = ADD v3e8(0x20), v3e3
    0x3ee: v3ee(0x40) = CONST 
    0x3f0: v3f0 = MLOAD v3ee(0x40)
    0x3f3: v3f3 = SUB v3ea, v3f0
    0x3f5: RETURN v3f0, v3f3

}

function finish()() public {
    Begin block 0x3f6
    prev=[], succ=[0x3fe, 0x402]
    =================================
    0x3f7: v3f7 = CALLVALUE 
    0x3f9: v3f9 = ISZERO v3f7
    0x3fa: v3fa(0x402) = CONST 
    0x3fd: JUMPI v3fa(0x402), v3f9

    Begin block 0x3fe
    prev=[0x3f6], succ=[]
    =================================
    0x3fe: v3fe(0x0) = CONST 
    0x401: REVERT v3fe(0x0), v3fe(0x0)

    Begin block 0x402
    prev=[0x3f6], succ=[0x749]
    =================================
    0x404: v404(0x40b) = CONST 
    0x407: v407(0x749) = CONST 
    0x40a: JUMP v407(0x749)

    Begin block 0x749
    prev=[0x402], succ=[0x7a2, 0x7a6]
    =================================
    0x74a: v74a(0x0) = CONST 
    0x74d: v74d(0x0) = CONST 
    0x750: v750 = SLOAD v74a(0x0)
    0x752: v752(0x100) = CONST 
    0x755: v755(0x1) = EXP v752(0x100), v74d(0x0)
    0x757: v757 = DIV v750, v755(0x1)
    0x758: v758(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76d: v76d = AND v758(0xffffffffffffffffffffffffffffffffffffffff), v757
    0x76e: v76e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x783: v783 = AND v76e(0xffffffffffffffffffffffffffffffffffffffff), v76d
    0x784: v784 = CALLER 
    0x785: v785(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79a: v79a = AND v785(0xffffffffffffffffffffffffffffffffffffffff), v784
    0x79b: v79b = EQ v79a, v783
    0x79c: v79c = ISZERO v79b
    0x79d: v79d = ISZERO v79c
    0x79e: v79e(0x7a6) = CONST 
    0x7a1: JUMPI v79e(0x7a6), v79d

    Begin block 0x7a2
    prev=[0x749], succ=[]
    =================================
    0x7a2: v7a2(0x0) = CONST 
    0x7a5: REVERT v7a2(0x0), v7a2(0x0)

    Begin block 0x7a6
    prev=[0x749], succ=[0x7ae]
    =================================
    0x7a7: v7a7(0x7ae) = CONST 
    0x7aa: v7aa(0x64a) = CONST 
    0x7ad: v7ad_0 = CALLPRIVATE v7aa(0x64a), v7a7(0x7ae)

    Begin block 0x7ae
    prev=[0x7a6], succ=[0x892, 0x896]
    =================================
    0x7b1: v7b1(0x1) = CONST 
    0x7b3: v7b3(0x0) = CONST 
    0x7b6: v7b6 = SLOAD v7b1(0x1)
    0x7b8: v7b8(0x100) = CONST 
    0x7bb: v7bb(0x1) = EXP v7b8(0x100), v7b3(0x0)
    0x7bd: v7bd = DIV v7b6, v7bb(0x1)
    0x7be: v7be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d3: v7d3 = AND v7be(0xffffffffffffffffffffffffffffffffffffffff), v7bd
    0x7d4: v7d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7e9: v7e9 = AND v7d4(0xffffffffffffffffffffffffffffffffffffffff), v7d3
    0x7ea: v7ea(0xa9059cbb) = CONST 
    0x7ef: v7ef(0x0) = CONST 
    0x7f3: v7f3 = SLOAD v7ef(0x0)
    0x7f5: v7f5(0x100) = CONST 
    0x7f8: v7f8(0x1) = EXP v7f5(0x100), v7ef(0x0)
    0x7fa: v7fa = DIV v7f3, v7f8(0x1)
    0x7fb: v7fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x810: v810 = AND v7fb(0xffffffffffffffffffffffffffffffffffffffff), v7fa
    0x812: v812(0x40) = CONST 
    0x814: v814 = MLOAD v812(0x40)
    0x816: v816(0xffffffff) = CONST 
    0x81b: v81b(0xa9059cbb) = AND v816(0xffffffff), v7ea(0xa9059cbb)
    0x81c: v81c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x83a: v83a(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v81c(0x100000000000000000000000000000000000000000000000000000000), v81b(0xa9059cbb)
    0x83c: MSTORE v814, v83a(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x83d: v83d(0x4) = CONST 
    0x83f: v83f = ADD v83d(0x4), v814
    0x842: v842(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x857: v857 = AND v842(0xffffffffffffffffffffffffffffffffffffffff), v810
    0x858: v858(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86d: v86d = AND v858(0xffffffffffffffffffffffffffffffffffffffff), v857
    0x86f: MSTORE v83f, v86d
    0x870: v870(0x20) = CONST 
    0x872: v872 = ADD v870(0x20), v83f
    0x875: MSTORE v872, v7ad_0
    0x876: v876(0x20) = CONST 
    0x878: v878 = ADD v876(0x20), v872
    0x87d: v87d(0x0) = CONST 
    0x87f: v87f(0x40) = CONST 
    0x881: v881 = MLOAD v87f(0x40)
    0x884: v884 = SUB v878, v881
    0x886: v886(0x0) = CONST 
    0x88a: v88a = EXTCODESIZE v7e9
    0x88b: v88b = ISZERO v88a
    0x88d: v88d = ISZERO v88b
    0x88e: v88e(0x896) = CONST 
    0x891: JUMPI v88e(0x896), v88d

    Begin block 0x892
    prev=[0x7ae], succ=[]
    =================================
    0x892: v892(0x0) = CONST 
    0x895: REVERT v892(0x0), v892(0x0)

    Begin block 0x896
    prev=[0x7ae], succ=[0x8a1, 0x8aa]
    =================================
    0x898: v898 = GAS 
    0x899: v899 = CALL v898, v7e9, v886(0x0), v881, v884, v881, v87d(0x0)
    0x89a: v89a = ISZERO v899
    0x89c: v89c = ISZERO v89a
    0x89d: v89d(0x8aa) = CONST 
    0x8a0: JUMPI v89d(0x8aa), v89c

    Begin block 0x8a1
    prev=[0x896], succ=[]
    =================================
    0x8a1: v8a1 = RETURNDATASIZE 
    0x8a2: v8a2(0x0) = CONST 
    0x8a5: RETURNDATACOPY v8a2(0x0), v8a2(0x0), v8a1
    0x8a6: v8a6 = RETURNDATASIZE 
    0x8a7: v8a7(0x0) = CONST 
    0x8a9: REVERT v8a7(0x0), v8a6

    Begin block 0x8aa
    prev=[0x896], succ=[0x40b]
    =================================
    0x8af: v8af(0xd15ca2e22c7ba7d7fc55eb381f8e0d0b7e5e8bed3d8bb7c97e0acdc2b76b9581) = CONST 
    0x8d0: v8d0(0x40) = CONST 
    0x8d2: v8d2 = MLOAD v8d0(0x40)
    0x8d3: v8d3(0x40) = CONST 
    0x8d5: v8d5 = MLOAD v8d3(0x40)
    0x8d8: v8d8 = SUB v8d2, v8d5
    0x8da: LOG1 v8d5, v8d8, v8af(0xd15ca2e22c7ba7d7fc55eb381f8e0d0b7e5e8bed3d8bb7c97e0acdc2b76b9581)
    0x8dc: JUMP v404(0x40b)

    Begin block 0x40b
    prev=[0x8aa], succ=[]
    =================================
    0x40c: STOP 

}

function getEther(uint256)() public {
    Begin block 0x40d
    prev=[], succ=[0x415, 0x419]
    =================================
    0x40e: v40e = CALLVALUE 
    0x410: v410 = ISZERO v40e
    0x411: v411(0x419) = CONST 
    0x414: JUMPI v411(0x419), v410

    Begin block 0x415
    prev=[0x40d], succ=[]
    =================================
    0x415: v415(0x0) = CONST 
    0x418: REVERT v415(0x0), v415(0x0)

    Begin block 0x419
    prev=[0x40d], succ=[0x8dd]
    =================================
    0x41b: v41b(0x438) = CONST 
    0x41e: v41e(0x4) = CONST 
    0x421: v421 = CALLDATASIZE 
    0x422: v422 = SUB v421, v41e(0x4)
    0x424: v424 = ADD v41e(0x4), v422
    0x428: v428 = CALLDATALOAD v41e(0x4)
    0x42a: v42a(0x20) = CONST 
    0x42c: v42c(0x24) = ADD v42a(0x20), v41e(0x4)
    0x434: v434(0x8dd) = CONST 
    0x437: JUMP v434(0x8dd)

    Begin block 0x8dd
    prev=[0x419], succ=[0x934, 0x938]
    =================================
    0x8de: v8de(0x0) = CONST 
    0x8e2: v8e2 = SLOAD v8de(0x0)
    0x8e4: v8e4(0x100) = CONST 
    0x8e7: v8e7(0x1) = EXP v8e4(0x100), v8de(0x0)
    0x8e9: v8e9 = DIV v8e2, v8e7(0x1)
    0x8ea: v8ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ff: v8ff = AND v8ea(0xffffffffffffffffffffffffffffffffffffffff), v8e9
    0x900: v900(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x915: v915 = AND v900(0xffffffffffffffffffffffffffffffffffffffff), v8ff
    0x916: v916 = CALLER 
    0x917: v917(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92c: v92c = AND v917(0xffffffffffffffffffffffffffffffffffffffff), v916
    0x92d: v92d = EQ v92c, v915
    0x92e: v92e = ISZERO v92d
    0x92f: v92f = ISZERO v92e
    0x930: v930(0x938) = CONST 
    0x933: JUMPI v930(0x938), v92f

    Begin block 0x934
    prev=[0x8dd], succ=[]
    =================================
    0x934: v934(0x0) = CONST 
    0x937: REVERT v934(0x0), v934(0x0)

    Begin block 0x938
    prev=[0x8dd], succ=[0x95a, 0x95e]
    =================================
    0x939: v939 = ADDRESS 
    0x93a: v93a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94f: v94f = AND v93a(0xffffffffffffffffffffffffffffffffffffffff), v939
    0x950: v950 = BALANCE v94f
    0x952: v952 = GT v428, v950
    0x953: v953 = ISZERO v952
    0x954: v954 = ISZERO v953
    0x955: v955 = ISZERO v954
    0x956: v956(0x95e) = CONST 
    0x959: JUMPI v956(0x95e), v955

    Begin block 0x95a
    prev=[0x938], succ=[]
    =================================
    0x95a: v95a(0x0) = CONST 
    0x95d: REVERT v95a(0x0), v95a(0x0)

    Begin block 0x95e
    prev=[0x938], succ=[0x9bd, 0x9c6]
    =================================
    0x95f: v95f(0x2) = CONST 
    0x961: v961(0x0) = CONST 
    0x964: v964 = SLOAD v95f(0x2)
    0x966: v966(0x100) = CONST 
    0x969: v969(0x1) = EXP v966(0x100), v961(0x0)
    0x96b: v96b = DIV v964, v969(0x1)
    0x96c: v96c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x981: v981 = AND v96c(0xffffffffffffffffffffffffffffffffffffffff), v96b
    0x982: v982(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x997: v997 = AND v982(0xffffffffffffffffffffffffffffffffffffffff), v981
    0x998: v998(0x8fc) = CONST 
    0x99e: v99e = ISZERO v428
    0x99f: v99f = MUL v99e, v998(0x8fc)
    0x9a1: v9a1(0x40) = CONST 
    0x9a3: v9a3 = MLOAD v9a1(0x40)
    0x9a4: v9a4(0x0) = CONST 
    0x9a6: v9a6(0x40) = CONST 
    0x9a8: v9a8 = MLOAD v9a6(0x40)
    0x9ab: v9ab = SUB v9a3, v9a8
    0x9b0: v9b0 = CALL v99f, v997, v428, v9a8, v9ab, v9a8, v9a4(0x0)
    0x9b6: v9b6 = ISZERO v9b0
    0x9b8: v9b8 = ISZERO v9b6
    0x9b9: v9b9(0x9c6) = CONST 
    0x9bc: JUMPI v9b9(0x9c6), v9b8

    Begin block 0x9bd
    prev=[0x95e], succ=[]
    =================================
    0x9bd: v9bd = RETURNDATASIZE 
    0x9be: v9be(0x0) = CONST 
    0x9c1: RETURNDATACOPY v9be(0x0), v9be(0x0), v9bd
    0x9c2: v9c2 = RETURNDATASIZE 
    0x9c3: v9c3(0x0) = CONST 
    0x9c5: REVERT v9c3(0x0), v9c2

    Begin block 0x9c6
    prev=[0x95e], succ=[0x438]
    =================================
    0x9c8: v9c8(0xba6a2b9c1d4e25144a19f151b7bd95b921ed48daa1814ba24129cb519c3d472d) = CONST 
    0x9ea: v9ea(0x40) = CONST 
    0x9ec: v9ec = MLOAD v9ea(0x40)
    0x9f0: MSTORE v9ec, v428
    0x9f1: v9f1(0x20) = CONST 
    0x9f3: v9f3 = ADD v9f1(0x20), v9ec
    0x9f7: v9f7(0x40) = CONST 
    0x9f9: v9f9 = MLOAD v9f7(0x40)
    0x9fc: v9fc = SUB v9f3, v9f9
    0x9fe: LOG1 v9f9, v9fc, v9c8(0xba6a2b9c1d4e25144a19f151b7bd95b921ed48daa1814ba24129cb519c3d472d)
    0xa00: JUMP v41b(0x438)

    Begin block 0x438
    prev=[0x9c6], succ=[]
    =================================
    0x439: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x43a
    prev=[], succ=[0x442, 0x446]
    =================================
    0x43b: v43b = CALLVALUE 
    0x43d: v43d = ISZERO v43b
    0x43e: v43e(0x446) = CONST 
    0x441: JUMPI v43e(0x446), v43d

    Begin block 0x442
    prev=[0x43a], succ=[]
    =================================
    0x442: v442(0x0) = CONST 
    0x445: REVERT v442(0x0), v442(0x0)

    Begin block 0x446
    prev=[0x43a], succ=[0xa01]
    =================================
    0x448: v448(0x47b) = CONST 
    0x44b: v44b(0x4) = CONST 
    0x44e: v44e = CALLDATASIZE 
    0x44f: v44f = SUB v44e, v44b(0x4)
    0x451: v451 = ADD v44b(0x4), v44f
    0x455: v455 = CALLDATALOAD v44b(0x4)
    0x456: v456(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x46b: v46b = AND v456(0xffffffffffffffffffffffffffffffffffffffff), v455
    0x46d: v46d(0x20) = CONST 
    0x46f: v46f(0x24) = ADD v46d(0x20), v44b(0x4)
    0x477: v477(0xa01) = CONST 
    0x47a: JUMP v477(0xa01)

    Begin block 0xa01
    prev=[0x446], succ=[0xa58, 0xa5c]
    =================================
    0xa02: va02(0x0) = CONST 
    0xa06: va06 = SLOAD va02(0x0)
    0xa08: va08(0x100) = CONST 
    0xa0b: va0b(0x1) = EXP va08(0x100), va02(0x0)
    0xa0d: va0d = DIV va06, va0b(0x1)
    0xa0e: va0e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa23: va23 = AND va0e(0xffffffffffffffffffffffffffffffffffffffff), va0d
    0xa24: va24(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa39: va39 = AND va24(0xffffffffffffffffffffffffffffffffffffffff), va23
    0xa3a: va3a = CALLER 
    0xa3b: va3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa50: va50 = AND va3b(0xffffffffffffffffffffffffffffffffffffffff), va3a
    0xa51: va51 = EQ va50, va39
    0xa52: va52 = ISZERO va51
    0xa53: va53 = ISZERO va52
    0xa54: va54(0xa5c) = CONST 
    0xa57: JUMPI va54(0xa5c), va53

    Begin block 0xa58
    prev=[0xa01], succ=[]
    =================================
    0xa58: va58(0x0) = CONST 
    0xa5b: REVERT va58(0x0), va58(0x0)

    Begin block 0xa5c
    prev=[0xa01], succ=[0xa94, 0xa98]
    =================================
    0xa5d: va5d(0x0) = CONST 
    0xa5f: va5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa74: va74(0x0) = AND va5f(0xffffffffffffffffffffffffffffffffffffffff), va5d(0x0)
    0xa76: va76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8b: va8b = AND va76(0xffffffffffffffffffffffffffffffffffffffff), v46b
    0xa8c: va8c = EQ va8b, va74(0x0)
    0xa8d: va8d = ISZERO va8c
    0xa8e: va8e = ISZERO va8d
    0xa8f: va8f = ISZERO va8e
    0xa90: va90(0xa98) = CONST 
    0xa93: JUMPI va90(0xa98), va8f

    Begin block 0xa94
    prev=[0xa5c], succ=[]
    =================================
    0xa94: va94(0x0) = CONST 
    0xa97: REVERT va94(0x0), va94(0x0)

    Begin block 0xa98
    prev=[0xa5c], succ=[0x47b]
    =================================
    0xa9a: va9a(0x0) = CONST 
    0xa9d: va9d(0x100) = CONST 
    0xaa0: vaa0(0x1) = EXP va9d(0x100), va9a(0x0)
    0xaa2: vaa2 = SLOAD va9a(0x0)
    0xaa4: vaa4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab9: vab9(0xffffffffffffffffffffffffffffffffffffffff) = MUL vaa4(0xffffffffffffffffffffffffffffffffffffffff), vaa0(0x1)
    0xaba: vaba(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vab9(0xffffffffffffffffffffffffffffffffffffffff)
    0xabb: vabb = AND vaba(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vaa2
    0xabe: vabe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad3: vad3 = AND vabe(0xffffffffffffffffffffffffffffffffffffffff), v46b
    0xad4: vad4 = MUL vad3, vaa0(0x1)
    0xad5: vad5 = OR vad4, vabb
    0xad7: SSTORE va9a(0x0), vad5
    0xada: vada(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaef: vaef = AND vada(0xffffffffffffffffffffffffffffffffffffffff), v46b
    0xaf0: vaf0(0x0) = CONST 
    0xaf4: vaf4 = SLOAD vaf0(0x0)
    0xaf6: vaf6(0x100) = CONST 
    0xaf9: vaf9(0x1) = EXP vaf6(0x100), vaf0(0x0)
    0xafb: vafb = DIV vaf4, vaf9(0x1)
    0xafc: vafc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb11: vb11 = AND vafc(0xffffffffffffffffffffffffffffffffffffffff), vafb
    0xb12: vb12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb27: vb27 = AND vb12(0xffffffffffffffffffffffffffffffffffffffff), vb11
    0xb28: vb28(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xb49: vb49(0x40) = CONST 
    0xb4b: vb4b = MLOAD vb49(0x40)
    0xb4c: vb4c(0x40) = CONST 
    0xb4e: vb4e = MLOAD vb4c(0x40)
    0xb51: vb51 = SUB vb4b, vb4e
    0xb53: LOG3 vb4e, vb51, vb28(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vb27, vaef
    0xb55: JUMP v448(0x47b)

    Begin block 0x47b
    prev=[0xa98], succ=[]
    =================================
    0x47c: STOP 

}

function currentRate()() public {
    Begin block 0x47d
    prev=[], succ=[0x485, 0x489]
    =================================
    0x47e: v47e = CALLVALUE 
    0x480: v480 = ISZERO v47e
    0x481: v481(0x489) = CONST 
    0x484: JUMPI v481(0x489), v480

    Begin block 0x485
    prev=[0x47d], succ=[]
    =================================
    0x485: v485(0x0) = CONST 
    0x488: REVERT v485(0x0), v485(0x0)

    Begin block 0x489
    prev=[0x47d], succ=[0xb56]
    =================================
    0x48b: v48b(0x492) = CONST 
    0x48e: v48e(0xb56) = CONST 
    0x491: JUMP v48e(0xb56)

    Begin block 0xb56
    prev=[0x489], succ=[0x492]
    =================================
    0xb57: vb57(0x3) = CONST 
    0xb59: vb59 = SLOAD vb57(0x3)
    0xb5b: JUMP v48b(0x492)

    Begin block 0x492
    prev=[0xb56], succ=[]
    =================================
    0x493: v493(0x40) = CONST 
    0x495: v495 = MLOAD v493(0x40)
    0x499: MSTORE v495, vb59
    0x49a: v49a(0x20) = CONST 
    0x49c: v49c = ADD v49a(0x20), v495
    0x4a0: v4a0(0x40) = CONST 
    0x4a2: v4a2 = MLOAD v4a0(0x40)
    0x4a5: v4a5 = SUB v49c, v4a2
    0x4a7: RETURN v4a2, v4a5

}

function token()() public {
    Begin block 0x4a8
    prev=[], succ=[0x4b0, 0x4b4]
    =================================
    0x4a9: v4a9 = CALLVALUE 
    0x4ab: v4ab = ISZERO v4a9
    0x4ac: v4ac(0x4b4) = CONST 
    0x4af: JUMPI v4ac(0x4b4), v4ab

    Begin block 0x4b0
    prev=[0x4a8], succ=[]
    =================================
    0x4b0: v4b0(0x0) = CONST 
    0x4b3: REVERT v4b0(0x0), v4b0(0x0)

    Begin block 0x4b4
    prev=[0x4a8], succ=[0xb5c]
    =================================
    0x4b6: v4b6(0x4bd) = CONST 
    0x4b9: v4b9(0xb5c) = CONST 
    0x4bc: JUMP v4b9(0xb5c)

    Begin block 0xb5c
    prev=[0x4b4], succ=[0x4bd]
    =================================
    0xb5d: vb5d(0x1) = CONST 
    0xb5f: vb5f(0x0) = CONST 
    0xb62: vb62 = SLOAD vb5d(0x1)
    0xb64: vb64(0x100) = CONST 
    0xb67: vb67(0x1) = EXP vb64(0x100), vb5f(0x0)
    0xb69: vb69 = DIV vb62, vb67(0x1)
    0xb6a: vb6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7f: vb7f = AND vb6a(0xffffffffffffffffffffffffffffffffffffffff), vb69
    0xb81: JUMP v4b6(0x4bd)

    Begin block 0x4bd
    prev=[0xb5c], succ=[]
    =================================
    0x4be: v4be(0x40) = CONST 
    0x4c0: v4c0 = MLOAD v4be(0x40)
    0x4c3: v4c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d8: v4d8 = AND v4c3(0xffffffffffffffffffffffffffffffffffffffff), vb7f
    0x4d9: v4d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ee: v4ee = AND v4d9(0xffffffffffffffffffffffffffffffffffffffff), v4d8
    0x4f0: MSTORE v4c0, v4ee
    0x4f1: v4f1(0x20) = CONST 
    0x4f3: v4f3 = ADD v4f1(0x20), v4c0
    0x4f7: v4f7(0x40) = CONST 
    0x4f9: v4f9 = MLOAD v4f7(0x40)
    0x4fc: v4fc = SUB v4f3, v4f9
    0x4fe: RETURN v4f9, v4fc

}

function 0x4ff(v4ffarg0, v4ffarg1, v4ffarg2) private {
    Begin block 0x4ff
    prev=[], succ=[0x50a, 0x512]
    =================================
    0x500: v500(0x0) = CONST 
    0x504: v504 = EQ v4ffarg1, v500(0x0)
    0x505: v505 = ISZERO v504
    0x506: v506(0x512) = CONST 
    0x509: JUMPI v506(0x512), v505

    Begin block 0x50a
    prev=[0x4ff], succ=[0x2f00]
    =================================
    0x50a: v50a(0x0) = CONST 
    0x50e: v50e(0x2f00) = CONST 
    0x511: JUMP v50e(0x2f00)

    Begin block 0x2f00
    prev=[0x50a], succ=[]
    =================================
    0x2f05: RETURNPRIVATE v4ffarg2, v50a(0x0)

    Begin block 0x512
    prev=[0x4ff], succ=[0x522, 0x523]
    =================================
    0x515: v515 = MUL v4ffarg1, v4ffarg0
    0x51c: v51c = ISZERO v4ffarg1
    0x51d: v51d = ISZERO v51c
    0x51e: v51e(0x523) = CONST 
    0x521: JUMPI v51e(0x523), v51d

    Begin block 0x522
    prev=[0x512], succ=[]
    =================================
    0x522: THROW 

    Begin block 0x523
    prev=[0x512], succ=[0x52c, 0x52d]
    =================================
    0x524: v524 = DIV v515, v4ffarg1
    0x525: v525 = EQ v524, v4ffarg0
    0x526: v526 = ISZERO v525
    0x527: v527 = ISZERO v526
    0x528: v528(0x52d) = CONST 
    0x52b: JUMPI v528(0x52d), v527

    Begin block 0x52c
    prev=[0x523], succ=[]
    =================================
    0x52c: THROW 

    Begin block 0x52d
    prev=[0x523], succ=[0x2f25]
    =================================
    0x1750: v1750(0x2f25) = CONST 
    0x1770: JUMP v1750(0x2f25)

    Begin block 0x2f25
    prev=[0x52d], succ=[]
    =================================
    0x2f2a: RETURNPRIVATE v4ffarg2, v515

}

function 0x64a(v64aarg0) private {
    Begin block 0x64a
    prev=[], succ=[0x705, 0x709]
    =================================
    0x64b: v64b(0x0) = CONST 
    0x64d: v64d(0x1) = CONST 
    0x64f: v64f(0x0) = CONST 
    0x652: v652 = SLOAD v64d(0x1)
    0x654: v654(0x100) = CONST 
    0x657: v657(0x1) = EXP v654(0x100), v64f(0x0)
    0x659: v659 = DIV v652, v657(0x1)
    0x65a: v65a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x66f: v66f = AND v65a(0xffffffffffffffffffffffffffffffffffffffff), v659
    0x670: v670(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x685: v685 = AND v670(0xffffffffffffffffffffffffffffffffffffffff), v66f
    0x686: v686(0x70a08231) = CONST 
    0x68b: v68b = ADDRESS 
    0x68c: v68c(0x40) = CONST 
    0x68e: v68e = MLOAD v68c(0x40)
    0x690: v690(0xffffffff) = CONST 
    0x695: v695(0x70a08231) = AND v690(0xffffffff), v686(0x70a08231)
    0x696: v696(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x6b4: v6b4(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v696(0x100000000000000000000000000000000000000000000000000000000), v695(0x70a08231)
    0x6b6: MSTORE v68e, v6b4(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x6b7: v6b7(0x4) = CONST 
    0x6b9: v6b9 = ADD v6b7(0x4), v68e
    0x6bc: v6bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6d1: v6d1 = AND v6bc(0xffffffffffffffffffffffffffffffffffffffff), v68b
    0x6d2: v6d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e7: v6e7 = AND v6d2(0xffffffffffffffffffffffffffffffffffffffff), v6d1
    0x6e9: MSTORE v6b9, v6e7
    0x6ea: v6ea(0x20) = CONST 
    0x6ec: v6ec = ADD v6ea(0x20), v6b9
    0x6f0: v6f0(0x20) = CONST 
    0x6f2: v6f2(0x40) = CONST 
    0x6f4: v6f4 = MLOAD v6f2(0x40)
    0x6f7: v6f7 = SUB v6ec, v6f4
    0x6f9: v6f9(0x0) = CONST 
    0x6fd: v6fd = EXTCODESIZE v685
    0x6fe: v6fe = ISZERO v6fd
    0x700: v700 = ISZERO v6fe
    0x701: v701(0x709) = CONST 
    0x704: JUMPI v701(0x709), v700

    Begin block 0x705
    prev=[0x64a], succ=[]
    =================================
    0x705: v705(0x0) = CONST 
    0x708: REVERT v705(0x0), v705(0x0)

    Begin block 0x709
    prev=[0x64a], succ=[0x714, 0x71d]
    =================================
    0x70b: v70b = GAS 
    0x70c: v70c = CALL v70b, v685, v6f9(0x0), v6f4, v6f7, v6f4, v6f0(0x20)
    0x70d: v70d = ISZERO v70c
    0x70f: v70f = ISZERO v70d
    0x710: v710(0x71d) = CONST 
    0x713: JUMPI v710(0x71d), v70f

    Begin block 0x714
    prev=[0x709], succ=[]
    =================================
    0x714: v714 = RETURNDATASIZE 
    0x715: v715(0x0) = CONST 
    0x718: RETURNDATACOPY v715(0x0), v715(0x0), v714
    0x719: v719 = RETURNDATASIZE 
    0x71a: v71a(0x0) = CONST 
    0x71c: REVERT v71a(0x0), v719

    Begin block 0x71d
    prev=[0x709], succ=[0x72f, 0x733]
    =================================
    0x722: v722(0x40) = CONST 
    0x724: v724 = MLOAD v722(0x40)
    0x725: v725 = RETURNDATASIZE 
    0x726: v726(0x20) = CONST 
    0x729: v729 = LT v725, v726(0x20)
    0x72a: v72a = ISZERO v729
    0x72b: v72b(0x733) = CONST 
    0x72e: JUMPI v72b(0x733), v72a

    Begin block 0x72f
    prev=[0x71d], succ=[]
    =================================
    0x72f: v72f(0x0) = CONST 
    0x732: REVERT v72f(0x0), v72f(0x0)

    Begin block 0x733
    prev=[0x71d], succ=[]
    =================================
    0x735: v735 = ADD v724, v725
    0x739: v739 = MLOAD v724
    0x73b: v73b(0x20) = CONST 
    0x73d: v73d = ADD v73b(0x20), v724
    0x748: RETURNPRIVATE v64aarg0, v739

}

function fallback()() public {
    Begin block 0xa4
    prev=[], succ=[0xb0, 0xb4]
    =================================
    0xa5: va5(0x0) = CONST 
    0xa8: va8 = CALLVALUE 
    0xa9: va9 = GT va8, va5(0x0)
    0xaa: vaa = ISZERO va9
    0xab: vab = ISZERO vaa
    0xac: vac(0xb4) = CONST 
    0xaf: JUMPI vac(0xb4), vab

    Begin block 0xb0
    prev=[0xa4], succ=[]
    =================================
    0xb0: vb0(0x0) = CONST 
    0xb3: REVERT vb0(0x0), vb0(0x0)

    Begin block 0xb4
    prev=[0xa4], succ=[0x16d, 0x171]
    =================================
    0xb5: vb5(0x1) = CONST 
    0xb7: vb7(0x0) = CONST 
    0xba: vba = SLOAD vb5(0x1)
    0xbc: vbc(0x100) = CONST 
    0xbf: vbf(0x1) = EXP vbc(0x100), vb7(0x0)
    0xc1: vc1 = DIV vba, vbf(0x1)
    0xc2: vc2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd7: vd7 = AND vc2(0xffffffffffffffffffffffffffffffffffffffff), vc1
    0xd8: vd8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed: ved = AND vd8(0xffffffffffffffffffffffffffffffffffffffff), vd7
    0xee: vee(0x70a08231) = CONST 
    0xf3: vf3 = ADDRESS 
    0xf4: vf4(0x40) = CONST 
    0xf6: vf6 = MLOAD vf4(0x40)
    0xf8: vf8(0xffffffff) = CONST 
    0xfd: vfd(0x70a08231) = AND vf8(0xffffffff), vee(0x70a08231)
    0xfe: vfe(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x11c: v11c(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vfe(0x100000000000000000000000000000000000000000000000000000000), vfd(0x70a08231)
    0x11e: MSTORE vf6, v11c(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x11f: v11f(0x4) = CONST 
    0x121: v121 = ADD v11f(0x4), vf6
    0x124: v124(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139: v139 = AND v124(0xffffffffffffffffffffffffffffffffffffffff), vf3
    0x13a: v13a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f: v14f = AND v13a(0xffffffffffffffffffffffffffffffffffffffff), v139
    0x151: MSTORE v121, v14f
    0x152: v152(0x20) = CONST 
    0x154: v154 = ADD v152(0x20), v121
    0x158: v158(0x20) = CONST 
    0x15a: v15a(0x40) = CONST 
    0x15c: v15c = MLOAD v15a(0x40)
    0x15f: v15f = SUB v154, v15c
    0x161: v161(0x0) = CONST 
    0x165: v165 = EXTCODESIZE ved
    0x166: v166 = ISZERO v165
    0x168: v168 = ISZERO v166
    0x169: v169(0x171) = CONST 
    0x16c: JUMPI v169(0x171), v168

    Begin block 0x16d
    prev=[0xb4], succ=[]
    =================================
    0x16d: v16d(0x0) = CONST 
    0x170: REVERT v16d(0x0), v16d(0x0)

    Begin block 0x171
    prev=[0xb4], succ=[0x17c, 0x185]
    =================================
    0x173: v173 = GAS 
    0x174: v174 = CALL v173, ved, v161(0x0), v15c, v15f, v15c, v158(0x20)
    0x175: v175 = ISZERO v174
    0x177: v177 = ISZERO v175
    0x178: v178(0x185) = CONST 
    0x17b: JUMPI v178(0x185), v177

    Begin block 0x17c
    prev=[0x171], succ=[]
    =================================
    0x17c: v17c = RETURNDATASIZE 
    0x17d: v17d(0x0) = CONST 
    0x180: RETURNDATACOPY v17d(0x0), v17d(0x0), v17c
    0x181: v181 = RETURNDATASIZE 
    0x182: v182(0x0) = CONST 
    0x184: REVERT v182(0x0), v181

    Begin block 0x185
    prev=[0x171], succ=[0x197, 0x19b]
    =================================
    0x18a: v18a(0x40) = CONST 
    0x18c: v18c = MLOAD v18a(0x40)
    0x18d: v18d = RETURNDATASIZE 
    0x18e: v18e(0x20) = CONST 
    0x191: v191 = LT v18d, v18e(0x20)
    0x192: v192 = ISZERO v191
    0x193: v193(0x19b) = CONST 
    0x196: JUMPI v193(0x19b), v192

    Begin block 0x197
    prev=[0x185], succ=[]
    =================================
    0x197: v197(0x0) = CONST 
    0x19a: REVERT v197(0x0), v197(0x0)

    Begin block 0x19b
    prev=[0x185], succ=[0x1c1]
    =================================
    0x19d: v19d = ADD v18c, v18d
    0x1a1: v1a1 = MLOAD v18c
    0x1a3: v1a3(0x20) = CONST 
    0x1a5: v1a5 = ADD v1a3(0x20), v18c
    0x1ad: v1ad(0x1c1) = CONST 
    0x1b0: v1b0 = CALLVALUE 
    0x1b1: v1b1(0x3) = CONST 
    0x1b3: v1b3 = SLOAD v1b1(0x3)
    0x1b4: v1b4(0x4ff) = CONST 
    0x1ba: v1ba(0xffffffff) = CONST 
    0x1bf: v1bf(0x4ff) = AND v1ba(0xffffffff), v1b4(0x4ff)
    0x1c0: v1c0_0 = CALLPRIVATE v1bf(0x4ff), v1b0, v1b3, v1ad(0x1c1)

    Begin block 0x1c1
    prev=[0x19b], succ=[0x1ca, 0x1ce]
    =================================
    0x1c2: v1c2 = GT v1c0_0, v1a1
    0x1c3: v1c3 = ISZERO v1c2
    0x1c4: v1c4 = ISZERO v1c3
    0x1c5: v1c5 = ISZERO v1c4
    0x1c6: v1c6(0x1ce) = CONST 
    0x1c9: JUMPI v1c6(0x1ce), v1c5

    Begin block 0x1ca
    prev=[0x1c1], succ=[]
    =================================
    0x1ca: v1ca(0x0) = CONST 
    0x1cd: REVERT v1ca(0x0), v1ca(0x0)

    Begin block 0x1ce
    prev=[0x1c1], succ=[0x1e3]
    =================================
    0x1cf: v1cf(0x1e3) = CONST 
    0x1d2: v1d2 = CALLVALUE 
    0x1d3: v1d3(0x3) = CONST 
    0x1d5: v1d5 = SLOAD v1d3(0x3)
    0x1d6: v1d6(0x4ff) = CONST 
    0x1dc: v1dc(0xffffffff) = CONST 
    0x1e1: v1e1(0x4ff) = AND v1dc(0xffffffff), v1d6(0x4ff)
    0x1e2: v1e2_0 = CALLPRIVATE v1e1(0x4ff), v1d2, v1d5, v1cf(0x1e3)

    Begin block 0x1e3
    prev=[0x1ce], succ=[0x2a6, 0x2aa]
    =================================
    0x1e6: v1e6(0x1) = CONST 
    0x1e8: v1e8(0x0) = CONST 
    0x1eb: v1eb = SLOAD v1e6(0x1)
    0x1ed: v1ed(0x100) = CONST 
    0x1f0: v1f0(0x1) = EXP v1ed(0x100), v1e8(0x0)
    0x1f2: v1f2 = DIV v1eb, v1f0(0x1)
    0x1f3: v1f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x208: v208 = AND v1f3(0xffffffffffffffffffffffffffffffffffffffff), v1f2
    0x209: v209(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21e: v21e = AND v209(0xffffffffffffffffffffffffffffffffffffffff), v208
    0x21f: v21f(0xa9059cbb) = CONST 
    0x224: v224 = CALLER 
    0x226: v226(0x40) = CONST 
    0x228: v228 = MLOAD v226(0x40)
    0x22a: v22a(0xffffffff) = CONST 
    0x22f: v22f(0xa9059cbb) = AND v22a(0xffffffff), v21f(0xa9059cbb)
    0x230: v230(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x24e: v24e(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v230(0x100000000000000000000000000000000000000000000000000000000), v22f(0xa9059cbb)
    0x250: MSTORE v228, v24e(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x251: v251(0x4) = CONST 
    0x253: v253 = ADD v251(0x4), v228
    0x256: v256(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26b: v26b = AND v256(0xffffffffffffffffffffffffffffffffffffffff), v224
    0x26c: v26c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x281: v281 = AND v26c(0xffffffffffffffffffffffffffffffffffffffff), v26b
    0x283: MSTORE v253, v281
    0x284: v284(0x20) = CONST 
    0x286: v286 = ADD v284(0x20), v253
    0x289: MSTORE v286, v1e2_0
    0x28a: v28a(0x20) = CONST 
    0x28c: v28c = ADD v28a(0x20), v286
    0x291: v291(0x0) = CONST 
    0x293: v293(0x40) = CONST 
    0x295: v295 = MLOAD v293(0x40)
    0x298: v298 = SUB v28c, v295
    0x29a: v29a(0x0) = CONST 
    0x29e: v29e = EXTCODESIZE v21e
    0x29f: v29f = ISZERO v29e
    0x2a1: v2a1 = ISZERO v29f
    0x2a2: v2a2(0x2aa) = CONST 
    0x2a5: JUMPI v2a2(0x2aa), v2a1

    Begin block 0x2a6
    prev=[0x1e3], succ=[]
    =================================
    0x2a6: v2a6(0x0) = CONST 
    0x2a9: REVERT v2a6(0x0), v2a6(0x0)

    Begin block 0x2aa
    prev=[0x1e3], succ=[0x2b5, 0x2be]
    =================================
    0x2ac: v2ac = GAS 
    0x2ad: v2ad = CALL v2ac, v21e, v29a(0x0), v295, v298, v295, v291(0x0)
    0x2ae: v2ae = ISZERO v2ad
    0x2b0: v2b0 = ISZERO v2ae
    0x2b1: v2b1(0x2be) = CONST 
    0x2b4: JUMPI v2b1(0x2be), v2b0

    Begin block 0x2b5
    prev=[0x2aa], succ=[]
    =================================
    0x2b5: v2b5 = RETURNDATASIZE 
    0x2b6: v2b6(0x0) = CONST 
    0x2b9: RETURNDATACOPY v2b6(0x0), v2b6(0x0), v2b5
    0x2ba: v2ba = RETURNDATASIZE 
    0x2bb: v2bb(0x0) = CONST 
    0x2bd: REVERT v2bb(0x0), v2ba

    Begin block 0x2be
    prev=[0x2aa], succ=[]
    =================================
    0x2c4: STOP 

}

