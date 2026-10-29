// ---- Gigahorse recovered facts ----
// Contract: b04_contract_144
// Public functions (15):
//   bounty()  [0x943dfef1]
//   bountyManager()  [0xb36b9ffd]
//   checkBalance()  [0xc71daccb]
//   checkInvestments(address)  [0x835c1154]
//   checkReferral(address)  [0xc19f80e]
//   checkWithdrawals(address)  [0x9d9fcc72]
//   fallback()  [0x00000000]
//   getBalance(address)  [0xf8b2cb4f]
//   minimum()  [0x52d6804d]
//   owner()  [0x8da5cb5b]
//   ownerWallet()  [0x9335dcb7]
//   step()  [0xe25fe175]
//   transferOwnership(address,address)  [0x6d435421]
//   updateReferral(address,uint256)  [0xd3cde1a5]
//   withdraw()  [0x3ccfd60b]
// Storage (10 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
// Access-guarded functions (3):
//   fallback() guarded by 0x0
//   transferOwnership(address,address) guarded by stor0x7_0_19 [owner/access-guarded]
//   updateReferral(address,uint256) guarded by stor0x8_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x352a0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2bca0: v2bca0(0x352a0) = CONST 
    0x2bcc0: JUMPI v2bca0(0x352a0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x35ca0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xc19f80e) = CONST 
    0x3c: v3c = EQ v37(0xc19f80e), v35
    0x2c6a0: v2c6a0(0x35ca0) = CONST 
    0x2c6c0: JUMPI v2c6a0(0x35ca0), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x366a0]
    =================================
    0x42: v42(0x3ccfd60b) = CONST 
    0x47: v47 = EQ v42(0x3ccfd60b), v35
    0x2d0a0: v2d0a0(0x366a0) = CONST 
    0x2d0c0: JUMPI v2d0a0(0x366a0), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x370a0]
    =================================
    0x4d: v4d(0x52d6804d) = CONST 
    0x52: v52 = EQ v4d(0x52d6804d), v35
    0x2daa0: v2daa0(0x370a0) = CONST 
    0x2dac0: JUMPI v2daa0(0x370a0), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x37aa0]
    =================================
    0x58: v58(0x6d435421) = CONST 
    0x5d: v5d = EQ v58(0x6d435421), v35
    0x2e4a0: v2e4a0(0x37aa0) = CONST 
    0x2e4c0: JUMPI v2e4a0(0x37aa0), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x384a0]
    =================================
    0x63: v63(0x835c1154) = CONST 
    0x68: v68 = EQ v63(0x835c1154), v35
    0x2eea0: v2eea0(0x384a0) = CONST 
    0x2eec0: JUMPI v2eea0(0x384a0), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x38ea0]
    =================================
    0x6e: v6e(0x8da5cb5b) = CONST 
    0x73: v73 = EQ v6e(0x8da5cb5b), v35
    0x2f8a0: v2f8a0(0x38ea0) = CONST 
    0x2f8c0: JUMPI v2f8a0(0x38ea0), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x398a0]
    =================================
    0x79: v79(0x9335dcb7) = CONST 
    0x7e: v7e = EQ v79(0x9335dcb7), v35
    0x302a0: v302a0(0x398a0) = CONST 
    0x302c0: JUMPI v302a0(0x398a0), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x3a2a0]
    =================================
    0x84: v84(0x943dfef1) = CONST 
    0x89: v89 = EQ v84(0x943dfef1), v35
    0x30ca0: v30ca0(0x3a2a0) = CONST 
    0x30cc0: JUMPI v30ca0(0x3a2a0), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x3aca0]
    =================================
    0x8f: v8f(0x9d9fcc72) = CONST 
    0x94: v94 = EQ v8f(0x9d9fcc72), v35
    0x316a0: v316a0(0x3aca0) = CONST 
    0x316c0: JUMPI v316a0(0x3aca0), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x3b6a0]
    =================================
    0x9a: v9a(0xb36b9ffd) = CONST 
    0x9f: v9f = EQ v9a(0xb36b9ffd), v35
    0x320a0: v320a0(0x3b6a0) = CONST 
    0x320c0: JUMPI v320a0(0x3b6a0), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3c0a0]
    =================================
    0xa5: va5(0xc71daccb) = CONST 
    0xaa: vaa = EQ va5(0xc71daccb), v35
    0x32aa0: v32aa0(0x3c0a0) = CONST 
    0x32ac0: JUMPI v32aa0(0x3c0a0), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3caa0]
    =================================
    0xb0: vb0(0xd3cde1a5) = CONST 
    0xb5: vb5 = EQ vb0(0xd3cde1a5), v35
    0x334a0: v334a0(0x3caa0) = CONST 
    0x334c0: JUMPI v334a0(0x3caa0), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x3d4a0]
    =================================
    0xbb: vbb(0xe25fe175) = CONST 
    0xc0: vc0 = EQ vbb(0xe25fe175), v35
    0x33ea0: v33ea0(0x3d4a0) = CONST 
    0x33ec0: JUMPI v33ea0(0x3d4a0), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0x352a0, 0x3dea0]
    =================================
    0xc6: vc6(0xf8b2cb4f) = CONST 
    0xcb: vcb = EQ vc6(0xf8b2cb4f), v35
    0x348a0: v348a0(0x3dea0) = CONST 
    0x348c0: JUMPI v348a0(0x3dea0), vcb

    Begin block 0x352a0
    prev=[0x0, 0xc5], succ=[]
    =================================
    0x352c0: v352c0(0xd0) = CONST 
    0x352e0: CALLPRIVATE v352c0(0xd0)

    Begin block 0x3dea0
    prev=[0xc5], succ=[]
    =================================
    0x3dec0: v3dec0(0x75f) = CONST 
    0x3dee0: CALLPRIVATE v3dec0(0x75f)

    Begin block 0x3d4a0
    prev=[0xba], succ=[]
    =================================
    0x3d4c0: v3d4c0(0x734) = CONST 
    0x3d4e0: CALLPRIVATE v3d4c0(0x734)

    Begin block 0x3caa0
    prev=[0xaf], succ=[]
    =================================
    0x3cac0: v3cac0(0x6e7) = CONST 
    0x3cae0: CALLPRIVATE v3cac0(0x6e7)

    Begin block 0x3c0a0
    prev=[0xa4], succ=[]
    =================================
    0x3c0c0: v3c0c0(0x6bc) = CONST 
    0x3c0e0: CALLPRIVATE v3c0c0(0x6bc)

    Begin block 0x3b6a0
    prev=[0x99], succ=[]
    =================================
    0x3b6c0: v3b6c0(0x665) = CONST 
    0x3b6e0: CALLPRIVATE v3b6c0(0x665)

    Begin block 0x3aca0
    prev=[0x8e], succ=[]
    =================================
    0x3acc0: v3acc0(0x60e) = CONST 
    0x3ace0: CALLPRIVATE v3acc0(0x60e)

    Begin block 0x3a2a0
    prev=[0x83], succ=[]
    =================================
    0x3a2c0: v3a2c0(0x5f7) = CONST 
    0x3a2e0: CALLPRIVATE v3a2c0(0x5f7)

    Begin block 0x398a0
    prev=[0x78], succ=[]
    =================================
    0x398c0: v398c0(0x5a0) = CONST 
    0x398e0: CALLPRIVATE v398c0(0x5a0)

    Begin block 0x38ea0
    prev=[0x6d], succ=[]
    =================================
    0x38ec0: v38ec0(0x549) = CONST 
    0x38ee0: CALLPRIVATE v38ec0(0x549)

    Begin block 0x384a0
    prev=[0x62], succ=[]
    =================================
    0x384c0: v384c0(0x4f2) = CONST 
    0x384e0: CALLPRIVATE v384c0(0x4f2)

    Begin block 0x37aa0
    prev=[0x57], succ=[]
    =================================
    0x37ac0: v37ac0(0x48f) = CONST 
    0x37ae0: CALLPRIVATE v37ac0(0x48f)

    Begin block 0x370a0
    prev=[0x4c], succ=[]
    =================================
    0x370c0: v370c0(0x464) = CONST 
    0x370e0: CALLPRIVATE v370c0(0x464)

    Begin block 0x366a0
    prev=[0x41], succ=[]
    =================================
    0x366c0: v366c0(0x435) = CONST 
    0x366e0: CALLPRIVATE v366c0(0x435)

    Begin block 0x35ca0
    prev=[0xd], succ=[]
    =================================
    0x35cc0: v35cc0(0x3de) = CONST 
    0x35ce0: CALLPRIVATE v35cc0(0x3de)

}

function 0x1093(v1093arg0, v1093arg1, v1093arg2) private {
    Begin block 0x1093
    prev=[], succ=[0x10a0, 0x10a1]
    =================================
    0x1094: v1094(0x0) = CONST 
    0x1098: v1098 = GT v1093arg0, v1093arg1
    0x1099: v1099 = ISZERO v1098
    0x109a: v109a = ISZERO v1099
    0x109b: v109b = ISZERO v109a
    0x109c: v109c(0x10a1) = CONST 
    0x109f: JUMPI v109c(0x10a1), v109b

    Begin block 0x10a0
    prev=[0x1093], succ=[]
    =================================
    0x10a0: THROW 

    Begin block 0x10a1
    prev=[0x1093], succ=[]
    =================================
    0x10a4: v10a4 = SUB v1093arg1, v1093arg0
    0x10ab: RETURNPRIVATE v1093arg2, v10a4

}

function checkReferral(address)() public {
    Begin block 0x3de
    prev=[], succ=[0x3e6, 0x3ea]
    =================================
    0x3df: v3df = CALLVALUE 
    0x3e1: v3e1 = ISZERO v3df
    0x3e2: v3e2(0x3ea) = CONST 
    0x3e5: JUMPI v3e2(0x3ea), v3e1

    Begin block 0x3e6
    prev=[0x3de], succ=[]
    =================================
    0x3e6: v3e6(0x0) = CONST 
    0x3e9: REVERT v3e6(0x0), v3e6(0x0)

    Begin block 0x3ea
    prev=[0x3de], succ=[0x41f]
    =================================
    0x3ec: v3ec(0x41f) = CONST 
    0x3ef: v3ef(0x4) = CONST 
    0x3f2: v3f2 = CALLDATASIZE 
    0x3f3: v3f3 = SUB v3f2, v3ef(0x4)
    0x3f5: v3f5 = ADD v3ef(0x4), v3f3
    0x3f9: v3f9 = CALLDATALOAD v3ef(0x4)
    0x3fa: v3fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x40f: v40f = AND v3fa(0xffffffffffffffffffffffffffffffffffffffff), v3f9
    0x411: v411(0x20) = CONST 
    0x413: v413(0x24) = ADD v411(0x20), v3ef(0x4)
    0x41b: v41b(0xa08) = CONST 
    0x41e: v41e_0 = CALLPRIVATE v41b(0xa08), v40f, v3ec(0x41f)

    Begin block 0x41f
    prev=[0x3ea], succ=[]
    =================================
    0x420: v420(0x40) = CONST 
    0x422: v422 = MLOAD v420(0x40)
    0x426: MSTORE v422, v41e_0
    0x427: v427(0x20) = CONST 
    0x429: v429 = ADD v427(0x20), v422
    0x42d: v42d(0x40) = CONST 
    0x42f: v42f = MLOAD v42d(0x40)
    0x432: v432 = SUB v429, v42f
    0x434: RETURN v42f, v432

}

function withdraw()() public {
    Begin block 0x435
    prev=[], succ=[0x43d, 0x441]
    =================================
    0x436: v436 = CALLVALUE 
    0x438: v438 = ISZERO v436
    0x439: v439(0x441) = CONST 
    0x43c: JUMPI v439(0x441), v438

    Begin block 0x43d
    prev=[0x435], succ=[]
    =================================
    0x43d: v43d(0x0) = CONST 
    0x440: REVERT v43d(0x0), v43d(0x0)

    Begin block 0x441
    prev=[0x435], succ=[0x44a]
    =================================
    0x443: v443(0x44a) = CONST 
    0x446: v446(0x7b6) = CONST 
    0x449: v449_0 = CALLPRIVATE v446(0x7b6), v443(0x44a)

    Begin block 0x44a
    prev=[0x441], succ=[]
    =================================
    0x44b: v44b(0x40) = CONST 
    0x44d: v44d = MLOAD v44b(0x40)
    0x450: v450 = ISZERO v449_0
    0x451: v451 = ISZERO v450
    0x452: v452 = ISZERO v451
    0x453: v453 = ISZERO v452
    0x455: MSTORE v44d, v453
    0x456: v456(0x20) = CONST 
    0x458: v458 = ADD v456(0x20), v44d
    0x45c: v45c(0x40) = CONST 
    0x45e: v45e = MLOAD v45c(0x40)
    0x461: v461 = SUB v458, v45e
    0x463: RETURN v45e, v461

}

function minimum()() public {
    Begin block 0x464
    prev=[], succ=[0x46c, 0x470]
    =================================
    0x465: v465 = CALLVALUE 
    0x467: v467 = ISZERO v465
    0x468: v468(0x470) = CONST 
    0x46b: JUMPI v468(0x470), v467

    Begin block 0x46c
    prev=[0x464], succ=[]
    =================================
    0x46c: v46c(0x0) = CONST 
    0x46f: REVERT v46c(0x0), v46c(0x0)

    Begin block 0x470
    prev=[0x464], succ=[0xa51]
    =================================
    0x472: v472(0x479) = CONST 
    0x475: v475(0xa51) = CONST 
    0x478: JUMP v475(0xa51)

    Begin block 0xa51
    prev=[0x470], succ=[0x479]
    =================================
    0xa52: va52(0x4) = CONST 
    0xa54: va54 = SLOAD va52(0x4)
    0xa56: JUMP v472(0x479)

    Begin block 0x479
    prev=[0xa51], succ=[]
    =================================
    0x47a: v47a(0x40) = CONST 
    0x47c: v47c = MLOAD v47a(0x40)
    0x480: MSTORE v47c, va54
    0x481: v481(0x20) = CONST 
    0x483: v483 = ADD v481(0x20), v47c
    0x487: v487(0x40) = CONST 
    0x489: v489 = MLOAD v487(0x40)
    0x48c: v48c = SUB v483, v489
    0x48e: RETURN v489, v48c

}

function transferOwnership(address,address)() public {
    Begin block 0x48f
    prev=[], succ=[0x497, 0x49b]
    =================================
    0x490: v490 = CALLVALUE 
    0x492: v492 = ISZERO v490
    0x493: v493(0x49b) = CONST 
    0x496: JUMPI v493(0x49b), v492

    Begin block 0x497
    prev=[0x48f], succ=[]
    =================================
    0x497: v497(0x0) = CONST 
    0x49a: REVERT v497(0x0), v497(0x0)

    Begin block 0x49b
    prev=[0x48f], succ=[0xa57]
    =================================
    0x49d: v49d(0x4f0) = CONST 
    0x4a0: v4a0(0x4) = CONST 
    0x4a3: v4a3 = CALLDATASIZE 
    0x4a4: v4a4 = SUB v4a3, v4a0(0x4)
    0x4a6: v4a6 = ADD v4a0(0x4), v4a4
    0x4aa: v4aa = CALLDATALOAD v4a0(0x4)
    0x4ab: v4ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c0: v4c0 = AND v4ab(0xffffffffffffffffffffffffffffffffffffffff), v4aa
    0x4c2: v4c2(0x20) = CONST 
    0x4c4: v4c4(0x24) = ADD v4c2(0x20), v4a0(0x4)
    0x4ca: v4ca = CALLDATALOAD v4c4(0x24)
    0x4cb: v4cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e0: v4e0 = AND v4cb(0xffffffffffffffffffffffffffffffffffffffff), v4ca
    0x4e2: v4e2(0x20) = CONST 
    0x4e4: v4e4(0x44) = ADD v4e2(0x20), v4c4(0x24)
    0x4ec: v4ec(0xa57) = CONST 
    0x4ef: JUMP v4ec(0xa57)

    Begin block 0xa57
    prev=[0x49b], succ=[0xaaf, 0xab3]
    =================================
    0xa58: va58(0x7) = CONST 
    0xa5a: va5a(0x0) = CONST 
    0xa5d: va5d = SLOAD va58(0x7)
    0xa5f: va5f(0x100) = CONST 
    0xa62: va62(0x1) = EXP va5f(0x100), va5a(0x0)
    0xa64: va64 = DIV va5d, va62(0x1)
    0xa65: va65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7a: va7a = AND va65(0xffffffffffffffffffffffffffffffffffffffff), va64
    0xa7b: va7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa90: va90 = AND va7b(0xffffffffffffffffffffffffffffffffffffffff), va7a
    0xa91: va91 = CALLER 
    0xa92: va92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa7: vaa7 = AND va92(0xffffffffffffffffffffffffffffffffffffffff), va91
    0xaa8: vaa8 = EQ vaa7, va90
    0xaa9: vaa9 = ISZERO vaa8
    0xaaa: vaaa = ISZERO vaa9
    0xaab: vaab(0xab3) = CONST 
    0xaae: JUMPI vaab(0xab3), vaaa

    Begin block 0xaaf
    prev=[0xa57], succ=[]
    =================================
    0xaaf: vaaf(0x0) = CONST 
    0xab2: REVERT vaaf(0x0), vaaf(0x0)

    Begin block 0xab3
    prev=[0xa57], succ=[0xaeb, 0xaef]
    =================================
    0xab4: vab4(0x0) = CONST 
    0xab6: vab6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xacb: vacb(0x0) = AND vab6(0xffffffffffffffffffffffffffffffffffffffff), vab4(0x0)
    0xacd: vacd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae2: vae2 = AND vacd(0xffffffffffffffffffffffffffffffffffffffff), v4c0
    0xae3: vae3 = EQ vae2, vacb(0x0)
    0xae4: vae4 = ISZERO vae3
    0xae5: vae5 = ISZERO vae4
    0xae6: vae6 = ISZERO vae5
    0xae7: vae7(0xaef) = CONST 
    0xaea: JUMPI vae7(0xaef), vae6

    Begin block 0xaeb
    prev=[0xab3], succ=[]
    =================================
    0xaeb: vaeb(0x0) = CONST 
    0xaee: REVERT vaeb(0x0), vaeb(0x0)

    Begin block 0xaef
    prev=[0xab3], succ=[0x4f0]
    =================================
    0xaf1: vaf1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb06: vb06 = AND vaf1(0xffffffffffffffffffffffffffffffffffffffff), v4c0
    0xb07: vb07(0x7) = CONST 
    0xb09: vb09(0x0) = CONST 
    0xb0c: vb0c = SLOAD vb07(0x7)
    0xb0e: vb0e(0x100) = CONST 
    0xb11: vb11(0x1) = EXP vb0e(0x100), vb09(0x0)
    0xb13: vb13 = DIV vb0c, vb11(0x1)
    0xb14: vb14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb29: vb29 = AND vb14(0xffffffffffffffffffffffffffffffffffffffff), vb13
    0xb2a: vb2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3f: vb3f = AND vb2a(0xffffffffffffffffffffffffffffffffffffffff), vb29
    0xb40: vb40(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xb61: vb61(0x40) = CONST 
    0xb63: vb63 = MLOAD vb61(0x40)
    0xb64: vb64(0x40) = CONST 
    0xb66: vb66 = MLOAD vb64(0x40)
    0xb69: vb69 = SUB vb63, vb66
    0xb6b: LOG3 vb66, vb69, vb40(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vb3f, vb06
    0xb6d: vb6d(0x7) = CONST 
    0xb6f: vb6f(0x0) = CONST 
    0xb71: vb71(0x100) = CONST 
    0xb74: vb74(0x1) = EXP vb71(0x100), vb6f(0x0)
    0xb76: vb76 = SLOAD vb6d(0x7)
    0xb78: vb78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8d: vb8d(0xffffffffffffffffffffffffffffffffffffffff) = MUL vb78(0xffffffffffffffffffffffffffffffffffffffff), vb74(0x1)
    0xb8e: vb8e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb8d(0xffffffffffffffffffffffffffffffffffffffff)
    0xb8f: vb8f = AND vb8e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb76
    0xb92: vb92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba7: vba7 = AND vb92(0xffffffffffffffffffffffffffffffffffffffff), v4c0
    0xba8: vba8 = MUL vba7, vb74(0x1)
    0xba9: vba9 = OR vba8, vb8f
    0xbab: SSTORE vb6d(0x7), vba9
    0xbae: vbae(0x6) = CONST 
    0xbb0: vbb0(0x0) = CONST 
    0xbb2: vbb2(0x100) = CONST 
    0xbb5: vbb5(0x1) = EXP vbb2(0x100), vbb0(0x0)
    0xbb7: vbb7 = SLOAD vbae(0x6)
    0xbb9: vbb9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbce: vbce(0xffffffffffffffffffffffffffffffffffffffff) = MUL vbb9(0xffffffffffffffffffffffffffffffffffffffff), vbb5(0x1)
    0xbcf: vbcf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vbce(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd0: vbd0 = AND vbcf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vbb7
    0xbd3: vbd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe8: vbe8 = AND vbd3(0xffffffffffffffffffffffffffffffffffffffff), v4e0
    0xbe9: vbe9 = MUL vbe8, vbb5(0x1)
    0xbea: vbea = OR vbe9, vbd0
    0xbec: SSTORE vbae(0x6), vbea
    0xbf0: JUMP v49d(0x4f0)

    Begin block 0x4f0
    prev=[0xaef], succ=[]
    =================================
    0x4f1: STOP 

}

function checkInvestments(address)() public {
    Begin block 0x4f2
    prev=[], succ=[0x4fa, 0x4fe]
    =================================
    0x4f3: v4f3 = CALLVALUE 
    0x4f5: v4f5 = ISZERO v4f3
    0x4f6: v4f6(0x4fe) = CONST 
    0x4f9: JUMPI v4f6(0x4fe), v4f5

    Begin block 0x4fa
    prev=[0x4f2], succ=[]
    =================================
    0x4fa: v4fa(0x0) = CONST 
    0x4fd: REVERT v4fa(0x0), v4fa(0x0)

    Begin block 0x4fe
    prev=[0x4f2], succ=[0xbf1]
    =================================
    0x500: v500(0x533) = CONST 
    0x503: v503(0x4) = CONST 
    0x506: v506 = CALLDATASIZE 
    0x507: v507 = SUB v506, v503(0x4)
    0x509: v509 = ADD v503(0x4), v507
    0x50d: v50d = CALLDATALOAD v503(0x4)
    0x50e: v50e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x523: v523 = AND v50e(0xffffffffffffffffffffffffffffffffffffffff), v50d
    0x525: v525(0x20) = CONST 
    0x527: v527(0x24) = ADD v525(0x20), v503(0x4)
    0x52f: v52f(0xbf1) = CONST 
    0x532: JUMP v52f(0xbf1)

    Begin block 0xbf1
    prev=[0x4fe], succ=[0x533]
    =================================
    0xbf2: vbf2(0x0) = CONST 
    0xbf5: vbf5(0x0) = CONST 
    0xbf8: vbf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0d: vc0d = AND vbf8(0xffffffffffffffffffffffffffffffffffffffff), v523
    0xc0e: vc0e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc23: vc23 = AND vc0e(0xffffffffffffffffffffffffffffffffffffffff), vc0d
    0xc25: MSTORE vbf5(0x0), vc23
    0xc26: vc26(0x20) = CONST 
    0xc28: vc28(0x20) = ADD vc26(0x20), vbf5(0x0)
    0xc2b: MSTORE vc28(0x20), vbf2(0x0)
    0xc2c: vc2c(0x20) = CONST 
    0xc2e: vc2e(0x40) = ADD vc2c(0x20), vc28(0x20)
    0xc2f: vc2f(0x0) = CONST 
    0xc31: vc31 = SHA3 vc2f(0x0), vc2e(0x40)
    0xc32: vc32 = SLOAD vc31
    0xc38: JUMP v500(0x533)

    Begin block 0x533
    prev=[0xbf1], succ=[]
    =================================
    0x534: v534(0x40) = CONST 
    0x536: v536 = MLOAD v534(0x40)
    0x53a: MSTORE v536, vc32
    0x53b: v53b(0x20) = CONST 
    0x53d: v53d = ADD v53b(0x20), v536
    0x541: v541(0x40) = CONST 
    0x543: v543 = MLOAD v541(0x40)
    0x546: v546 = SUB v53d, v543
    0x548: RETURN v543, v546

}

function owner()() public {
    Begin block 0x549
    prev=[], succ=[0x551, 0x555]
    =================================
    0x54a: v54a = CALLVALUE 
    0x54c: v54c = ISZERO v54a
    0x54d: v54d(0x555) = CONST 
    0x550: JUMPI v54d(0x555), v54c

    Begin block 0x551
    prev=[0x549], succ=[]
    =================================
    0x551: v551(0x0) = CONST 
    0x554: REVERT v551(0x0), v551(0x0)

    Begin block 0x555
    prev=[0x549], succ=[0xc39]
    =================================
    0x557: v557(0x55e) = CONST 
    0x55a: v55a(0xc39) = CONST 
    0x55d: JUMP v55a(0xc39)

    Begin block 0xc39
    prev=[0x555], succ=[0x55e]
    =================================
    0xc3a: vc3a(0x7) = CONST 
    0xc3c: vc3c(0x0) = CONST 
    0xc3f: vc3f = SLOAD vc3a(0x7)
    0xc41: vc41(0x100) = CONST 
    0xc44: vc44(0x1) = EXP vc41(0x100), vc3c(0x0)
    0xc46: vc46 = DIV vc3f, vc44(0x1)
    0xc47: vc47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5c: vc5c = AND vc47(0xffffffffffffffffffffffffffffffffffffffff), vc46
    0xc5e: JUMP v557(0x55e)

    Begin block 0x55e
    prev=[0xc39], succ=[]
    =================================
    0x55f: v55f(0x40) = CONST 
    0x561: v561 = MLOAD v55f(0x40)
    0x564: v564(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x579: v579 = AND v564(0xffffffffffffffffffffffffffffffffffffffff), vc5c
    0x57a: v57a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x58f: v58f = AND v57a(0xffffffffffffffffffffffffffffffffffffffff), v579
    0x591: MSTORE v561, v58f
    0x592: v592(0x20) = CONST 
    0x594: v594 = ADD v592(0x20), v561
    0x598: v598(0x40) = CONST 
    0x59a: v59a = MLOAD v598(0x40)
    0x59d: v59d = SUB v594, v59a
    0x59f: RETURN v59a, v59d

}

function ownerWallet()() public {
    Begin block 0x5a0
    prev=[], succ=[0x5a8, 0x5ac]
    =================================
    0x5a1: v5a1 = CALLVALUE 
    0x5a3: v5a3 = ISZERO v5a1
    0x5a4: v5a4(0x5ac) = CONST 
    0x5a7: JUMPI v5a4(0x5ac), v5a3

    Begin block 0x5a8
    prev=[0x5a0], succ=[]
    =================================
    0x5a8: v5a8(0x0) = CONST 
    0x5ab: REVERT v5a8(0x0), v5a8(0x0)

    Begin block 0x5ac
    prev=[0x5a0], succ=[0xc5f]
    =================================
    0x5ae: v5ae(0x5b5) = CONST 
    0x5b1: v5b1(0xc5f) = CONST 
    0x5b4: JUMP v5b1(0xc5f)

    Begin block 0xc5f
    prev=[0x5ac], succ=[0x5b5]
    =================================
    0xc60: vc60(0x6) = CONST 
    0xc62: vc62(0x0) = CONST 
    0xc65: vc65 = SLOAD vc60(0x6)
    0xc67: vc67(0x100) = CONST 
    0xc6a: vc6a(0x1) = EXP vc67(0x100), vc62(0x0)
    0xc6c: vc6c = DIV vc65, vc6a(0x1)
    0xc6d: vc6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc82: vc82 = AND vc6d(0xffffffffffffffffffffffffffffffffffffffff), vc6c
    0xc84: JUMP v5ae(0x5b5)

    Begin block 0x5b5
    prev=[0xc5f], succ=[]
    =================================
    0x5b6: v5b6(0x40) = CONST 
    0x5b8: v5b8 = MLOAD v5b6(0x40)
    0x5bb: v5bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d0: v5d0 = AND v5bb(0xffffffffffffffffffffffffffffffffffffffff), vc82
    0x5d1: v5d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e6: v5e6 = AND v5d1(0xffffffffffffffffffffffffffffffffffffffff), v5d0
    0x5e8: MSTORE v5b8, v5e6
    0x5e9: v5e9(0x20) = CONST 
    0x5eb: v5eb = ADD v5e9(0x20), v5b8
    0x5ef: v5ef(0x40) = CONST 
    0x5f1: v5f1 = MLOAD v5ef(0x40)
    0x5f4: v5f4 = SUB v5eb, v5f1
    0x5f6: RETURN v5f1, v5f4

}

function bounty()() public {
    Begin block 0x5f7
    prev=[], succ=[0x5ff, 0x603]
    =================================
    0x5f8: v5f8 = CALLVALUE 
    0x5fa: v5fa = ISZERO v5f8
    0x5fb: v5fb(0x603) = CONST 
    0x5fe: JUMPI v5fb(0x603), v5fa

    Begin block 0x5ff
    prev=[0x5f7], succ=[]
    =================================
    0x5ff: v5ff(0x0) = CONST 
    0x602: REVERT v5ff(0x0), v5ff(0x0)

    Begin block 0x603
    prev=[0x5f7], succ=[0x60c]
    =================================
    0x605: v605(0x60c) = CONST 
    0x608: v608(0xc85) = CONST 
    0x60b: CALLPRIVATE v608(0xc85), v605(0x60c)

    Begin block 0x60c
    prev=[0x603], succ=[]
    =================================
    0x60d: STOP 

}

function checkWithdrawals(address)() public {
    Begin block 0x60e
    prev=[], succ=[0x616, 0x61a]
    =================================
    0x60f: v60f = CALLVALUE 
    0x611: v611 = ISZERO v60f
    0x612: v612(0x61a) = CONST 
    0x615: JUMPI v612(0x61a), v611

    Begin block 0x616
    prev=[0x60e], succ=[]
    =================================
    0x616: v616(0x0) = CONST 
    0x619: REVERT v616(0x0), v616(0x0)

    Begin block 0x61a
    prev=[0x60e], succ=[0xdb8]
    =================================
    0x61c: v61c(0x64f) = CONST 
    0x61f: v61f(0x4) = CONST 
    0x622: v622 = CALLDATASIZE 
    0x623: v623 = SUB v622, v61f(0x4)
    0x625: v625 = ADD v61f(0x4), v623
    0x629: v629 = CALLDATALOAD v61f(0x4)
    0x62a: v62a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x63f: v63f = AND v62a(0xffffffffffffffffffffffffffffffffffffffff), v629
    0x641: v641(0x20) = CONST 
    0x643: v643(0x24) = ADD v641(0x20), v61f(0x4)
    0x64b: v64b(0xdb8) = CONST 
    0x64e: JUMP v64b(0xdb8)

    Begin block 0xdb8
    prev=[0x61a], succ=[0x64f]
    =================================
    0xdb9: vdb9(0x0) = CONST 
    0xdbb: vdbb(0x2) = CONST 
    0xdbd: vdbd(0x0) = CONST 
    0xdc0: vdc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd5: vdd5 = AND vdc0(0xffffffffffffffffffffffffffffffffffffffff), v63f
    0xdd6: vdd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdeb: vdeb = AND vdd6(0xffffffffffffffffffffffffffffffffffffffff), vdd5
    0xded: MSTORE vdbd(0x0), vdeb
    0xdee: vdee(0x20) = CONST 
    0xdf0: vdf0(0x20) = ADD vdee(0x20), vdbd(0x0)
    0xdf3: MSTORE vdf0(0x20), vdbb(0x2)
    0xdf4: vdf4(0x20) = CONST 
    0xdf6: vdf6(0x40) = ADD vdf4(0x20), vdf0(0x20)
    0xdf7: vdf7(0x0) = CONST 
    0xdf9: vdf9 = SHA3 vdf7(0x0), vdf6(0x40)
    0xdfa: vdfa = SLOAD vdf9
    0xe00: JUMP v61c(0x64f)

    Begin block 0x64f
    prev=[0xdb8], succ=[]
    =================================
    0x650: v650(0x40) = CONST 
    0x652: v652 = MLOAD v650(0x40)
    0x656: MSTORE v652, vdfa
    0x657: v657(0x20) = CONST 
    0x659: v659 = ADD v657(0x20), v652
    0x65d: v65d(0x40) = CONST 
    0x65f: v65f = MLOAD v65d(0x40)
    0x662: v662 = SUB v659, v65f
    0x664: RETURN v65f, v662

}

function bountyManager()() public {
    Begin block 0x665
    prev=[], succ=[0x66d, 0x671]
    =================================
    0x666: v666 = CALLVALUE 
    0x668: v668 = ISZERO v666
    0x669: v669(0x671) = CONST 
    0x66c: JUMPI v669(0x671), v668

    Begin block 0x66d
    prev=[0x665], succ=[]
    =================================
    0x66d: v66d(0x0) = CONST 
    0x670: REVERT v66d(0x0), v66d(0x0)

    Begin block 0x671
    prev=[0x665], succ=[0xe01]
    =================================
    0x673: v673(0x67a) = CONST 
    0x676: v676(0xe01) = CONST 
    0x679: JUMP v676(0xe01)

    Begin block 0xe01
    prev=[0x671], succ=[0x67a]
    =================================
    0xe02: ve02(0x8) = CONST 
    0xe04: ve04(0x0) = CONST 
    0xe07: ve07 = SLOAD ve02(0x8)
    0xe09: ve09(0x100) = CONST 
    0xe0c: ve0c(0x1) = EXP ve09(0x100), ve04(0x0)
    0xe0e: ve0e = DIV ve07, ve0c(0x1)
    0xe0f: ve0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe24: ve24 = AND ve0f(0xffffffffffffffffffffffffffffffffffffffff), ve0e
    0xe26: JUMP v673(0x67a)

    Begin block 0x67a
    prev=[0xe01], succ=[]
    =================================
    0x67b: v67b(0x40) = CONST 
    0x67d: v67d = MLOAD v67b(0x40)
    0x680: v680(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x695: v695 = AND v680(0xffffffffffffffffffffffffffffffffffffffff), ve24
    0x696: v696(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ab: v6ab = AND v696(0xffffffffffffffffffffffffffffffffffffffff), v695
    0x6ad: MSTORE v67d, v6ab
    0x6ae: v6ae(0x20) = CONST 
    0x6b0: v6b0 = ADD v6ae(0x20), v67d
    0x6b4: v6b4(0x40) = CONST 
    0x6b6: v6b6 = MLOAD v6b4(0x40)
    0x6b9: v6b9 = SUB v6b0, v6b6
    0x6bb: RETURN v6b6, v6b9

}

function checkBalance()() public {
    Begin block 0x6bc
    prev=[], succ=[0x6c4, 0x6c8]
    =================================
    0x6bd: v6bd = CALLVALUE 
    0x6bf: v6bf = ISZERO v6bd
    0x6c0: v6c0(0x6c8) = CONST 
    0x6c3: JUMPI v6c0(0x6c8), v6bf

    Begin block 0x6c4
    prev=[0x6bc], succ=[]
    =================================
    0x6c4: v6c4(0x0) = CONST 
    0x6c7: REVERT v6c4(0x0), v6c4(0x0)

    Begin block 0x6c8
    prev=[0x6bc], succ=[0x6d1]
    =================================
    0x6ca: v6ca(0x6d1) = CONST 
    0x6cd: v6cd(0xe27) = CONST 
    0x6d0: v6d0_0 = CALLPRIVATE v6cd(0xe27), v6ca(0x6d1)

    Begin block 0x6d1
    prev=[0x6c8], succ=[]
    =================================
    0x6d2: v6d2(0x40) = CONST 
    0x6d4: v6d4 = MLOAD v6d2(0x40)
    0x6d8: MSTORE v6d4, v6d0_0
    0x6d9: v6d9(0x20) = CONST 
    0x6db: v6db = ADD v6d9(0x20), v6d4
    0x6df: v6df(0x40) = CONST 
    0x6e1: v6e1 = MLOAD v6df(0x40)
    0x6e4: v6e4 = SUB v6db, v6e1
    0x6e6: RETURN v6e1, v6e4

}

function updateReferral(address,uint256)() public {
    Begin block 0x6e7
    prev=[], succ=[0x6ef, 0x6f3]
    =================================
    0x6e8: v6e8 = CALLVALUE 
    0x6ea: v6ea = ISZERO v6e8
    0x6eb: v6eb(0x6f3) = CONST 
    0x6ee: JUMPI v6eb(0x6f3), v6ea

    Begin block 0x6ef
    prev=[0x6e7], succ=[]
    =================================
    0x6ef: v6ef(0x0) = CONST 
    0x6f2: REVERT v6ef(0x0), v6ef(0x0)

    Begin block 0x6f3
    prev=[0x6e7], succ=[0xe37]
    =================================
    0x6f5: v6f5(0x732) = CONST 
    0x6f8: v6f8(0x4) = CONST 
    0x6fb: v6fb = CALLDATASIZE 
    0x6fc: v6fc = SUB v6fb, v6f8(0x4)
    0x6fe: v6fe = ADD v6f8(0x4), v6fc
    0x702: v702 = CALLDATALOAD v6f8(0x4)
    0x703: v703(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x718: v718 = AND v703(0xffffffffffffffffffffffffffffffffffffffff), v702
    0x71a: v71a(0x20) = CONST 
    0x71c: v71c(0x24) = ADD v71a(0x20), v6f8(0x4)
    0x722: v722 = CALLDATALOAD v71c(0x24)
    0x724: v724(0x20) = CONST 
    0x726: v726(0x44) = ADD v724(0x20), v71c(0x24)
    0x72e: v72e(0xe37) = CONST 
    0x731: JUMP v72e(0xe37)

    Begin block 0xe37
    prev=[0x6f3], succ=[0xe8f, 0xe93]
    =================================
    0xe38: ve38(0x8) = CONST 
    0xe3a: ve3a(0x0) = CONST 
    0xe3d: ve3d = SLOAD ve38(0x8)
    0xe3f: ve3f(0x100) = CONST 
    0xe42: ve42(0x1) = EXP ve3f(0x100), ve3a(0x0)
    0xe44: ve44 = DIV ve3d, ve42(0x1)
    0xe45: ve45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5a: ve5a = AND ve45(0xffffffffffffffffffffffffffffffffffffffff), ve44
    0xe5b: ve5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe70: ve70 = AND ve5b(0xffffffffffffffffffffffffffffffffffffffff), ve5a
    0xe71: ve71 = CALLER 
    0xe72: ve72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe87: ve87 = AND ve72(0xffffffffffffffffffffffffffffffffffffffff), ve71
    0xe88: ve88 = EQ ve87, ve70
    0xe89: ve89 = ISZERO ve88
    0xe8a: ve8a = ISZERO ve89
    0xe8b: ve8b(0xe93) = CONST 
    0xe8e: JUMPI ve8b(0xe93), ve8a

    Begin block 0xe8f
    prev=[0xe37], succ=[]
    =================================
    0xe8f: ve8f(0x0) = CONST 
    0xe92: REVERT ve8f(0x0), ve8f(0x0)

    Begin block 0xe93
    prev=[0xe37], succ=[0xee5]
    =================================
    0xe94: ve94(0xee5) = CONST 
    0xe98: ve98(0x3) = CONST 
    0xe9a: ve9a(0x0) = CONST 
    0xe9d: ve9d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb2: veb2 = AND ve9d(0xffffffffffffffffffffffffffffffffffffffff), v718
    0xeb3: veb3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec8: vec8 = AND veb3(0xffffffffffffffffffffffffffffffffffffffff), veb2
    0xeca: MSTORE ve9a(0x0), vec8
    0xecb: vecb(0x20) = CONST 
    0xecd: vecd(0x20) = ADD vecb(0x20), ve9a(0x0)
    0xed0: MSTORE vecd(0x20), ve98(0x3)
    0xed1: ved1(0x20) = CONST 
    0xed3: ved3(0x40) = ADD ved1(0x20), vecd(0x20)
    0xed4: ved4(0x0) = CONST 
    0xed6: ved6 = SHA3 ved4(0x0), ved3(0x40)
    0xed7: ved7 = SLOAD ved6
    0xed8: ved8(0x994) = CONST 
    0xede: vede(0xffffffff) = CONST 
    0xee3: vee3(0x994) = AND vede(0xffffffff), ved8(0x994)
    0xee4: vee4_0 = CALLPRIVATE vee3(0x994), v722, ved7, ve94(0xee5)

    Begin block 0xee5
    prev=[0xe93], succ=[0x732]
    =================================
    0xee6: vee6(0x3) = CONST 
    0xee8: vee8(0x0) = CONST 
    0xeeb: veeb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf00: vf00 = AND veeb(0xffffffffffffffffffffffffffffffffffffffff), v718
    0xf01: vf01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf16: vf16 = AND vf01(0xffffffffffffffffffffffffffffffffffffffff), vf00
    0xf18: MSTORE vee8(0x0), vf16
    0xf19: vf19(0x20) = CONST 
    0xf1b: vf1b(0x20) = ADD vf19(0x20), vee8(0x0)
    0xf1e: MSTORE vf1b(0x20), vee6(0x3)
    0xf1f: vf1f(0x20) = CONST 
    0xf21: vf21(0x40) = ADD vf1f(0x20), vf1b(0x20)
    0xf22: vf22(0x0) = CONST 
    0xf24: vf24 = SHA3 vf22(0x0), vf21(0x40)
    0xf27: SSTORE vf24, vee4_0
    0xf2b: JUMP v6f5(0x732)

    Begin block 0x732
    prev=[0xee5], succ=[]
    =================================
    0x733: STOP 

}

function step()() public {
    Begin block 0x734
    prev=[], succ=[0x73c, 0x740]
    =================================
    0x735: v735 = CALLVALUE 
    0x737: v737 = ISZERO v735
    0x738: v738(0x740) = CONST 
    0x73b: JUMPI v738(0x740), v737

    Begin block 0x73c
    prev=[0x734], succ=[]
    =================================
    0x73c: v73c(0x0) = CONST 
    0x73f: REVERT v73c(0x0), v73c(0x0)

    Begin block 0x740
    prev=[0x734], succ=[0xf2c]
    =================================
    0x742: v742(0x749) = CONST 
    0x745: v745(0xf2c) = CONST 
    0x748: JUMP v745(0xf2c)

    Begin block 0xf2c
    prev=[0x740], succ=[0x749]
    =================================
    0xf2d: vf2d(0x5) = CONST 
    0xf2f: vf2f = SLOAD vf2d(0x5)
    0xf31: JUMP v742(0x749)

    Begin block 0x749
    prev=[0xf2c], succ=[]
    =================================
    0x74a: v74a(0x40) = CONST 
    0x74c: v74c = MLOAD v74a(0x40)
    0x750: MSTORE v74c, vf2f
    0x751: v751(0x20) = CONST 
    0x753: v753 = ADD v751(0x20), v74c
    0x757: v757(0x40) = CONST 
    0x759: v759 = MLOAD v757(0x40)
    0x75c: v75c = SUB v753, v759
    0x75e: RETURN v759, v75c

}

function getBalance(address)() public {
    Begin block 0x75f
    prev=[], succ=[0x767, 0x76b]
    =================================
    0x760: v760 = CALLVALUE 
    0x762: v762 = ISZERO v760
    0x763: v763(0x76b) = CONST 
    0x766: JUMPI v763(0x76b), v762

    Begin block 0x767
    prev=[0x75f], succ=[]
    =================================
    0x767: v767(0x0) = CONST 
    0x76a: REVERT v767(0x0), v767(0x0)

    Begin block 0x76b
    prev=[0x75f], succ=[0x7a0]
    =================================
    0x76d: v76d(0x7a0) = CONST 
    0x770: v770(0x4) = CONST 
    0x773: v773 = CALLDATASIZE 
    0x774: v774 = SUB v773, v770(0x4)
    0x776: v776 = ADD v770(0x4), v774
    0x77a: v77a = CALLDATALOAD v770(0x4)
    0x77b: v77b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x790: v790 = AND v77b(0xffffffffffffffffffffffffffffffffffffffff), v77a
    0x792: v792(0x20) = CONST 
    0x794: v794(0x24) = ADD v792(0x20), v770(0x4)
    0x79c: v79c(0xf32) = CONST 
    0x79f: v79f_0 = CALLPRIVATE v79c(0xf32), v790, v76d(0x7a0)

    Begin block 0x7a0
    prev=[0x76b], succ=[]
    =================================
    0x7a1: v7a1(0x40) = CONST 
    0x7a3: v7a3 = MLOAD v7a1(0x40)
    0x7a7: MSTORE v7a3, v79f_0
    0x7a8: v7a8(0x20) = CONST 
    0x7aa: v7aa = ADD v7a8(0x20), v7a3
    0x7ae: v7ae(0x40) = CONST 
    0x7b0: v7b0 = MLOAD v7ae(0x40)
    0x7b3: v7b3 = SUB v7aa, v7b0
    0x7b5: RETURN v7b0, v7b3

}

function 0x7b6(v7b6arg0) private {
    Begin block 0x7b6
    prev=[], succ=[0x803, 0x807]
    =================================
    0x7b7: v7b7(0x0) = CONST 
    0x7ba: v7ba(0x0) = CONST 
    0x7bc: v7bc(0x1) = CONST 
    0x7be: v7be(0x0) = CONST 
    0x7c0: v7c0 = CALLER 
    0x7c1: v7c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d6: v7d6 = AND v7c1(0xffffffffffffffffffffffffffffffffffffffff), v7c0
    0x7d7: v7d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ec: v7ec = AND v7d7(0xffffffffffffffffffffffffffffffffffffffff), v7d6
    0x7ee: MSTORE v7be(0x0), v7ec
    0x7ef: v7ef(0x20) = CONST 
    0x7f1: v7f1(0x20) = ADD v7ef(0x20), v7be(0x0)
    0x7f4: MSTORE v7f1(0x20), v7bc(0x1)
    0x7f5: v7f5(0x20) = CONST 
    0x7f7: v7f7(0x40) = ADD v7f5(0x20), v7f1(0x20)
    0x7f8: v7f8(0x0) = CONST 
    0x7fa: v7fa = SHA3 v7f8(0x0), v7f7(0x40)
    0x7fb: v7fb = SLOAD v7fa
    0x7fc: v7fc = GT v7fb, v7ba(0x0)
    0x7fd: v7fd = ISZERO v7fc
    0x7fe: v7fe = ISZERO v7fd
    0x7ff: v7ff(0x807) = CONST 
    0x802: JUMPI v7ff(0x807), v7fe

    Begin block 0x803
    prev=[0x7b6], succ=[]
    =================================
    0x803: v803(0x0) = CONST 
    0x806: REVERT v803(0x0), v803(0x0)

    Begin block 0x807
    prev=[0x7b6], succ=[0x810]
    =================================
    0x808: v808(0x810) = CONST 
    0x80b: v80b = CALLER 
    0x80c: v80c(0xf32) = CONST 
    0x80f: v80f_0 = CALLPRIVATE v80c(0xf32), v80b, v808(0x810)

    Begin block 0x810
    prev=[0x807], succ=[0x832, 0x98b]
    =================================
    0x814: v814 = ADDRESS 
    0x815: v815(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82a: v82a = AND v815(0xffffffffffffffffffffffffffffffffffffffff), v814
    0x82b: v82b = BALANCE v82a
    0x82c: v82c = GT v82b, v80f_0
    0x82d: v82d = ISZERO v82c
    0x82e: v82e(0x98b) = CONST 
    0x831: JUMPI v82e(0x98b), v82d

    Begin block 0x832
    prev=[0x810], succ=[0x83b, 0xbbfc]
    =================================
    0x832: v832(0x0) = CONST 
    0x835: v835 = GT v80f_0, v832(0x0)
    0x836: v836 = ISZERO v835
    0x837: v837(0xbbfc) = CONST 
    0x83a: JUMPI v837(0xbbfc), v836

    Begin block 0x83b
    prev=[0x832], succ=[0x88c]
    =================================
    0x83b: v83b(0x88c) = CONST 
    0x83f: v83f(0x2) = CONST 
    0x841: v841(0x0) = CONST 
    0x843: v843 = CALLER 
    0x844: v844(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x859: v859 = AND v844(0xffffffffffffffffffffffffffffffffffffffff), v843
    0x85a: v85a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86f: v86f = AND v85a(0xffffffffffffffffffffffffffffffffffffffff), v859
    0x871: MSTORE v841(0x0), v86f
    0x872: v872(0x20) = CONST 
    0x874: v874(0x20) = ADD v872(0x20), v841(0x0)
    0x877: MSTORE v874(0x20), v83f(0x2)
    0x878: v878(0x20) = CONST 
    0x87a: v87a(0x40) = ADD v878(0x20), v874(0x20)
    0x87b: v87b(0x0) = CONST 
    0x87d: v87d = SHA3 v87b(0x0), v87a(0x40)
    0x87e: v87e = SLOAD v87d
    0x87f: v87f(0x994) = CONST 
    0x885: v885(0xffffffff) = CONST 
    0x88a: v88a(0x994) = AND v885(0xffffffff), v87f(0x994)
    0x88b: v88b_0 = CALLPRIVATE v88a(0x994), v80f_0, v87e, v83b(0x88c)

    Begin block 0x88c
    prev=[0x83b], succ=[0x90c, 0x915]
    =================================
    0x88d: v88d(0x2) = CONST 
    0x88f: v88f(0x0) = CONST 
    0x891: v891 = CALLER 
    0x892: v892(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a7: v8a7 = AND v892(0xffffffffffffffffffffffffffffffffffffffff), v891
    0x8a8: v8a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bd: v8bd = AND v8a8(0xffffffffffffffffffffffffffffffffffffffff), v8a7
    0x8bf: MSTORE v88f(0x0), v8bd
    0x8c0: v8c0(0x20) = CONST 
    0x8c2: v8c2(0x20) = ADD v8c0(0x20), v88f(0x0)
    0x8c5: MSTORE v8c2(0x20), v88d(0x2)
    0x8c6: v8c6(0x20) = CONST 
    0x8c8: v8c8(0x40) = ADD v8c6(0x20), v8c2(0x20)
    0x8c9: v8c9(0x0) = CONST 
    0x8cb: v8cb = SHA3 v8c9(0x0), v8c8(0x40)
    0x8ce: SSTORE v8cb, v88b_0
    0x8d0: v8d0 = CALLER 
    0x8d1: v8d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8e6: v8e6 = AND v8d1(0xffffffffffffffffffffffffffffffffffffffff), v8d0
    0x8e7: v8e7(0x8fc) = CONST 
    0x8ed: v8ed = ISZERO v80f_0
    0x8ee: v8ee = MUL v8ed, v8e7(0x8fc)
    0x8f0: v8f0(0x40) = CONST 
    0x8f2: v8f2 = MLOAD v8f0(0x40)
    0x8f3: v8f3(0x0) = CONST 
    0x8f5: v8f5(0x40) = CONST 
    0x8f7: v8f7 = MLOAD v8f5(0x40)
    0x8fa: v8fa = SUB v8f2, v8f7
    0x8ff: v8ff = CALL v8ee, v8e6, v80f_0, v8f7, v8fa, v8f7, v8f3(0x0)
    0x905: v905 = ISZERO v8ff
    0x907: v907 = ISZERO v905
    0x908: v908(0x915) = CONST 
    0x90b: JUMPI v908(0x915), v907

    Begin block 0x90c
    prev=[0x88c], succ=[]
    =================================
    0x90c: v90c = RETURNDATASIZE 
    0x90d: v90d(0x0) = CONST 
    0x910: RETURNDATACOPY v90d(0x0), v90d(0x0), v90c
    0x911: v911 = RETURNDATASIZE 
    0x912: v912(0x0) = CONST 
    0x914: REVERT v912(0x0), v911

    Begin block 0x915
    prev=[0x88c], succ=[0x10d0f]
    =================================
    0x917: v917(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0x938: v938 = CALLER 
    0x93a: v93a(0x40) = CONST 
    0x93c: v93c = MLOAD v93a(0x40)
    0x93f: v93f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x954: v954 = AND v93f(0xffffffffffffffffffffffffffffffffffffffff), v938
    0x955: v955(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96a: v96a = AND v955(0xffffffffffffffffffffffffffffffffffffffff), v954
    0x96c: MSTORE v93c, v96a
    0x96d: v96d(0x20) = CONST 
    0x96f: v96f = ADD v96d(0x20), v93c
    0x972: MSTORE v96f, v80f_0
    0x973: v973(0x20) = CONST 
    0x975: v975 = ADD v973(0x20), v96f
    0x97a: v97a(0x40) = CONST 
    0x97c: v97c = MLOAD v97a(0x40)
    0x97f: v97f = SUB v975, v97c
    0x981: LOG1 v97c, v97f, v917(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364)
    0x35ce: v35ce(0x10d0f) = CONST 
    0x35ee: JUMP v35ce(0x10d0f)

    Begin block 0x10d0f
    prev=[0x915], succ=[0x15e3d]
    =================================
    0x10d10: v10d10(0x1) = CONST 
    0x10d14: v10d14(0x15e3d) = CONST 
    0x10d17: JUMP v10d14(0x15e3d)

    Begin block 0x15e3d
    prev=[0x10d0f], succ=[]
    =================================
    0x15e40: RETURNPRIVATE v7b6arg0, v10d10(0x1)

    Begin block 0xbbfc
    prev=[0x832], succ=[0x15dd6]
    =================================
    0xbbfd: vbbfd(0x1) = CONST 
    0xbc01: vbc01(0x15dd6) = CONST 
    0xbc04: JUMP vbc01(0x15dd6)

    Begin block 0x15dd6
    prev=[0xbbfc], succ=[]
    =================================
    0x15dd9: RETURNPRIVATE v7b6arg0, vbbfd(0x1)

    Begin block 0x98b
    prev=[0x810], succ=[0x10d37]
    =================================
    0x98c: v98c(0x0) = CONST 
    0x3fce: v3fce(0x10d37) = CONST 
    0x3fee: JUMP v3fce(0x10d37)

    Begin block 0x10d37
    prev=[0x98b], succ=[]
    =================================
    0x10d3a: RETURNPRIVATE v7b6arg0, v98c(0x0)

}

function 0x994(v994arg0, v994arg1, v994arg2) private {
    Begin block 0x994
    prev=[], succ=[0x9a7, 0x9a8]
    =================================
    0x995: v995(0x0) = CONST 
    0x99a: v99a = ADD v994arg1, v994arg0
    0x99f: v99f = LT v99a, v994arg1
    0x9a0: v9a0 = ISZERO v99f
    0x9a1: v9a1 = ISZERO v9a0
    0x9a2: v9a2 = ISZERO v9a1
    0x9a3: v9a3(0x9a8) = CONST 
    0x9a6: JUMPI v9a3(0x9a8), v9a2

    Begin block 0x9a7
    prev=[0x994], succ=[]
    =================================
    0x9a7: THROW 

    Begin block 0x9a8
    prev=[0x994], succ=[]
    =================================
    0x9b1: RETURNPRIVATE v994arg2, v99a

}

function 0x9b2(v9b2arg0, v9b2arg1, v9b2arg2) private {
    Begin block 0x9b2
    prev=[], succ=[0x9bf, 0x9c0]
    =================================
    0x9b3: v9b3(0x0) = CONST 
    0x9b9: v9b9 = ISZERO v9b2arg0
    0x9ba: v9ba = ISZERO v9b9
    0x9bb: v9bb(0x9c0) = CONST 
    0x9be: JUMPI v9bb(0x9c0), v9ba

    Begin block 0x9bf
    prev=[0x9b2], succ=[]
    =================================
    0x9bf: THROW 

    Begin block 0x9c0
    prev=[0x9b2], succ=[]
    =================================
    0x9c1: v9c1 = DIV v9b2arg1, v9b2arg0
    0x9cc: RETURNPRIVATE v9b2arg2, v9c1

}

function 0x9cd(v9cdarg0, v9cdarg1, v9cdarg2) private {
    Begin block 0x9cd
    prev=[], succ=[0x9da, 0x9e2]
    =================================
    0x9ce: v9ce(0x0) = CONST 
    0x9d1: v9d1(0x0) = CONST 
    0x9d4: v9d4 = EQ v9cdarg1, v9d1(0x0)
    0x9d5: v9d5 = ISZERO v9d4
    0x9d6: v9d6(0x9e2) = CONST 
    0x9d9: JUMPI v9d6(0x9e2), v9d5

    Begin block 0x9da
    prev=[0x9cd], succ=[0xbc47]
    =================================
    0x9da: v9da(0x0) = CONST 
    0x9de: v9de(0xbc47) = CONST 
    0x9e1: JUMP v9de(0xbc47)

    Begin block 0xbc47
    prev=[0x9da], succ=[]
    =================================
    0xbc4d: RETURNPRIVATE v9cdarg2, v9da(0x0)

    Begin block 0x9e2
    prev=[0x9cd], succ=[0x9f2, 0x9f3]
    =================================
    0x9e5: v9e5 = MUL v9cdarg1, v9cdarg0
    0x9ec: v9ec = ISZERO v9cdarg1
    0x9ed: v9ed = ISZERO v9ec
    0x9ee: v9ee(0x9f3) = CONST 
    0x9f1: JUMPI v9ee(0x9f3), v9ed

    Begin block 0x9f2
    prev=[0x9e2], succ=[]
    =================================
    0x9f2: THROW 

    Begin block 0x9f3
    prev=[0x9e2], succ=[0x9fc, 0x9fd]
    =================================
    0x9f4: v9f4 = DIV v9e5, v9cdarg1
    0x9f5: v9f5 = EQ v9f4, v9cdarg0
    0x9f6: v9f6 = ISZERO v9f5
    0x9f7: v9f7 = ISZERO v9f6
    0x9f8: v9f8(0x9fd) = CONST 
    0x9fb: JUMPI v9f8(0x9fd), v9f7

    Begin block 0x9fc
    prev=[0x9f3], succ=[]
    =================================
    0x9fc: THROW 

    Begin block 0x9fd
    prev=[0x9f3], succ=[0x10ce9]
    =================================
    0x49ce: v49ce(0x10ce9) = CONST 
    0x49ee: JUMP v49ce(0x10ce9)

    Begin block 0x10ce9
    prev=[0x9fd], succ=[]
    =================================
    0x10cef: RETURNPRIVATE v9cdarg2, v9e5

}

function 0xa08(va08arg0, va08arg1) private {
    Begin block 0xa08
    prev=[], succ=[]
    =================================
    0xa09: va09(0x0) = CONST 
    0xa0b: va0b(0x3) = CONST 
    0xa0d: va0d(0x0) = CONST 
    0xa10: va10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa25: va25 = AND va10(0xffffffffffffffffffffffffffffffffffffffff), va08arg0
    0xa26: va26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3b: va3b = AND va26(0xffffffffffffffffffffffffffffffffffffffff), va25
    0xa3d: MSTORE va0d(0x0), va3b
    0xa3e: va3e(0x20) = CONST 
    0xa40: va40(0x20) = ADD va3e(0x20), va0d(0x0)
    0xa43: MSTORE va40(0x20), va0b(0x3)
    0xa44: va44(0x20) = CONST 
    0xa46: va46(0x40) = ADD va44(0x20), va40(0x20)
    0xa47: va47(0x0) = CONST 
    0xa49: va49 = SHA3 va47(0x0), va46(0x40)
    0xa4a: va4a = SLOAD va49
    0xa50: RETURNPRIVATE va08arg1, va4a

}

function 0xc85(vc85arg0) private {
    Begin block 0xc85
    prev=[], succ=[0xc90]
    =================================
    0xc86: vc86(0x0) = CONST 
    0xc88: vc88(0xc90) = CONST 
    0xc8b: vc8b = CALLER 
    0xc8c: vc8c(0xa08) = CONST 
    0xc8f: vc8f_0 = CALLPRIVATE vc8c(0xa08), vc8b, vc88(0xc90)

    Begin block 0xc90
    prev=[0xc85], succ=[0xc9e, 0xbc6d]
    =================================
    0xc93: vc93(0x4) = CONST 
    0xc95: vc95 = SLOAD vc93(0x4)
    0xc97: vc97 = LT vc8f_0, vc95
    0xc98: vc98 = ISZERO vc97
    0xc99: vc99 = ISZERO vc98
    0xc9a: vc9a(0xbc6d) = CONST 
    0xc9d: JUMPI vc9a(0xbc6d), vc99

    Begin block 0xc9e
    prev=[0xc90], succ=[0xcbd, 0xbc8f]
    =================================
    0xc9f: vc9f = ADDRESS 
    0xca0: vca0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb5: vcb5 = AND vca0(0xffffffffffffffffffffffffffffffffffffffff), vc9f
    0xcb6: vcb6 = BALANCE vcb5
    0xcb7: vcb7 = GT vcb6, vc8f_0
    0xcb8: vcb8 = ISZERO vcb7
    0xcb9: vcb9(0xbc8f) = CONST 
    0xcbc: JUMPI vcb9(0xbc8f), vcb8

    Begin block 0xcbd
    prev=[0xc9e], succ=[0xd3e, 0xd47]
    =================================
    0xcbd: vcbd(0x0) = CONST 
    0xcbf: vcbf(0x3) = CONST 
    0xcc1: vcc1(0x0) = CONST 
    0xcc3: vcc3 = CALLER 
    0xcc4: vcc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd9: vcd9 = AND vcc4(0xffffffffffffffffffffffffffffffffffffffff), vcc3
    0xcda: vcda(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcef: vcef = AND vcda(0xffffffffffffffffffffffffffffffffffffffff), vcd9
    0xcf1: MSTORE vcc1(0x0), vcef
    0xcf2: vcf2(0x20) = CONST 
    0xcf4: vcf4(0x20) = ADD vcf2(0x20), vcc1(0x0)
    0xcf7: MSTORE vcf4(0x20), vcbf(0x3)
    0xcf8: vcf8(0x20) = CONST 
    0xcfa: vcfa(0x40) = ADD vcf8(0x20), vcf4(0x20)
    0xcfb: vcfb(0x0) = CONST 
    0xcfd: vcfd = SHA3 vcfb(0x0), vcfa(0x40)
    0xd00: SSTORE vcfd, vcbd(0x0)
    0xd02: vd02 = CALLER 
    0xd03: vd03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd18: vd18 = AND vd03(0xffffffffffffffffffffffffffffffffffffffff), vd02
    0xd19: vd19(0x8fc) = CONST 
    0xd1f: vd1f = ISZERO vc8f_0
    0xd20: vd20 = MUL vd1f, vd19(0x8fc)
    0xd22: vd22(0x40) = CONST 
    0xd24: vd24 = MLOAD vd22(0x40)
    0xd25: vd25(0x0) = CONST 
    0xd27: vd27(0x40) = CONST 
    0xd29: vd29 = MLOAD vd27(0x40)
    0xd2c: vd2c = SUB vd24, vd29
    0xd31: vd31 = CALL vd20, vd18, vc8f_0, vd29, vd2c, vd29, vd25(0x0)
    0xd37: vd37 = ISZERO vd31
    0xd39: vd39 = ISZERO vd37
    0xd3a: vd3a(0xd47) = CONST 
    0xd3d: JUMPI vd3a(0xd47), vd39

    Begin block 0xd3e
    prev=[0xcbd], succ=[]
    =================================
    0xd3e: vd3e = RETURNDATASIZE 
    0xd3f: vd3f(0x0) = CONST 
    0xd42: RETURNDATACOPY vd3f(0x0), vd3f(0x0), vd3e
    0xd43: vd43 = RETURNDATASIZE 
    0xd44: vd44(0x0) = CONST 
    0xd46: REVERT vd44(0x0), vd43

    Begin block 0xd47
    prev=[0xcbd], succ=[0x10d5a]
    =================================
    0xd49: vd49(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8) = CONST 
    0xd6a: vd6a = CALLER 
    0xd6c: vd6c(0x40) = CONST 
    0xd6e: vd6e = MLOAD vd6c(0x40)
    0xd71: vd71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd86: vd86 = AND vd71(0xffffffffffffffffffffffffffffffffffffffff), vd6a
    0xd87: vd87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd9c: vd9c = AND vd87(0xffffffffffffffffffffffffffffffffffffffff), vd86
    0xd9e: MSTORE vd6e, vd9c
    0xd9f: vd9f(0x20) = CONST 
    0xda1: vda1 = ADD vd9f(0x20), vd6e
    0xda4: MSTORE vda1, vc8f_0
    0xda5: vda5(0x20) = CONST 
    0xda7: vda7 = ADD vda5(0x20), vda1
    0xdac: vdac(0x40) = CONST 
    0xdae: vdae = MLOAD vdac(0x40)
    0xdb1: vdb1 = SUB vda7, vdae
    0xdb3: LOG1 vdae, vdb1, vd49(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8)
    0x53ce: v53ce(0x10d5a) = CONST 
    0x53ee: JUMP v53ce(0x10d5a)

    Begin block 0x10d5a
    prev=[0xd47], succ=[0x15df9]
    =================================
    0x15d74: v15d74(0x15df9) = CONST 
    0x15d94: JUMP v15d74(0x15df9)

    Begin block 0x15df9
    prev=[0x10d5a], succ=[]
    =================================
    0x15dfb: RETURNPRIVATE vc85arg0

    Begin block 0xbc8f
    prev=[0xc9e], succ=[0x15e1b]
    =================================
    0x10ca9: v10ca9(0x15e1b) = CONST 
    0x10cc9: JUMP v10ca9(0x15e1b)

    Begin block 0x15e1b
    prev=[0xbc8f], succ=[]
    =================================
    0x15e1d: RETURNPRIVATE vc85arg0

    Begin block 0xbc6d
    prev=[0xc90], succ=[]
    =================================
    0xbc6f: RETURNPRIVATE vc85arg0

}

function fallback()() public {
    Begin block 0xd0
    prev=[], succ=[0xdd, 0xe1]
    =================================
    0xd1: vd1(0x4) = CONST 
    0xd3: vd3 = SLOAD vd1(0x4)
    0xd4: vd4 = CALLVALUE 
    0xd5: vd5 = LT vd4, vd3
    0xd6: vd6 = ISZERO vd5
    0xd7: vd7 = ISZERO vd6
    0xd8: vd8 = ISZERO vd7
    0xd9: vd9(0xe1) = CONST 
    0xdc: JUMPI vd9(0xe1), vd8

    Begin block 0xdd
    prev=[0xd0], succ=[]
    =================================
    0xdd: vdd(0x0) = CONST 
    0xe0: REVERT vdd(0x0), vdd(0x0)

    Begin block 0xe1
    prev=[0xd0], succ=[0x129, 0x17c]
    =================================
    0xe2: ve2(0x0) = CONST 
    0xe5: ve5(0x0) = CONST 
    0xe7: ve7 = CALLER 
    0xe8: ve8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd: vfd = AND ve8(0xffffffffffffffffffffffffffffffffffffffff), ve7
    0xfe: vfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x113: v113 = AND vfe(0xffffffffffffffffffffffffffffffffffffffff), vfd
    0x115: MSTORE ve5(0x0), v113
    0x116: v116(0x20) = CONST 
    0x118: v118(0x20) = ADD v116(0x20), ve5(0x0)
    0x11b: MSTORE v118(0x20), ve2(0x0)
    0x11c: v11c(0x20) = CONST 
    0x11e: v11e(0x40) = ADD v11c(0x20), v118(0x20)
    0x11f: v11f(0x0) = CONST 
    0x121: v121 = SHA3 v11f(0x0), v11e(0x40)
    0x122: v122 = SLOAD v121
    0x123: v123 = GT v122, ve2(0x0)
    0x124: v124 = ISZERO v123
    0x125: v125(0x17c) = CONST 
    0x128: JUMPI v125(0x17c), v124

    Begin block 0x129
    prev=[0xe1], succ=[0x130]
    =================================
    0x129: v129(0x130) = CONST 
    0x12c: v12c(0x7b6) = CONST 
    0x12f: v12f_0 = CALLPRIVATE v12c(0x7b6), v129(0x130)

    Begin block 0x130
    prev=[0x129], succ=[0x136, 0x17b]
    =================================
    0x131: v131 = ISZERO v12f_0
    0x132: v132(0x17b) = CONST 
    0x135: JUMPI v132(0x17b), v131

    Begin block 0x136
    prev=[0x130], succ=[0x17b]
    =================================
    0x136: v136(0x0) = CONST 
    0x138: v138(0x2) = CONST 
    0x13a: v13a(0x0) = CONST 
    0x13c: v13c = CALLER 
    0x13d: v13d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x152: v152 = AND v13d(0xffffffffffffffffffffffffffffffffffffffff), v13c
    0x153: v153(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x168: v168 = AND v153(0xffffffffffffffffffffffffffffffffffffffff), v152
    0x16a: MSTORE v13a(0x0), v168
    0x16b: v16b(0x20) = CONST 
    0x16d: v16d(0x20) = ADD v16b(0x20), v13a(0x0)
    0x170: MSTORE v16d(0x20), v138(0x2)
    0x171: v171(0x20) = CONST 
    0x173: v173(0x40) = ADD v171(0x20), v16d(0x20)
    0x174: v174(0x0) = CONST 
    0x176: v176 = SHA3 v174(0x0), v173(0x40)
    0x179: SSTORE v176, v136(0x0)
    0x21ce: v21ce(0x17b) = CONST 
    0x21ee: JUMP v21ce(0x17b)

    Begin block 0x17b
    prev=[0x130, 0x136], succ=[0x17c]
    =================================
    0x2bce: v2bce(0x17c) = CONST 
    0x2bee: JUMP v2bce(0x17c)

    Begin block 0x17c
    prev=[0xe1, 0x17b], succ=[0x1cd]
    =================================
    0x17d: v17d(0x1cd) = CONST 
    0x180: v180 = CALLVALUE 
    0x181: v181(0x0) = CONST 
    0x184: v184 = CALLER 
    0x185: v185(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a: v19a = AND v185(0xffffffffffffffffffffffffffffffffffffffff), v184
    0x19b: v19b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b0: v1b0 = AND v19b(0xffffffffffffffffffffffffffffffffffffffff), v19a
    0x1b2: MSTORE v181(0x0), v1b0
    0x1b3: v1b3(0x20) = CONST 
    0x1b5: v1b5(0x20) = ADD v1b3(0x20), v181(0x0)
    0x1b8: MSTORE v1b5(0x20), v181(0x0)
    0x1b9: v1b9(0x20) = CONST 
    0x1bb: v1bb(0x40) = ADD v1b9(0x20), v1b5(0x20)
    0x1bc: v1bc(0x0) = CONST 
    0x1be: v1be = SHA3 v1bc(0x0), v1bb(0x40)
    0x1bf: v1bf = SLOAD v1be
    0x1c0: v1c0(0x994) = CONST 
    0x1c6: v1c6(0xffffffff) = CONST 
    0x1cb: v1cb(0x994) = AND v1c6(0xffffffff), v1c0(0x994)
    0x1cc: v1cc_0 = CALLPRIVATE v1cb(0x994), v180, v1bf, v17d(0x1cd)

    Begin block 0x1cd
    prev=[0x17c], succ=[0x2a8]
    =================================
    0x1ce: v1ce(0x0) = CONST 
    0x1d1: v1d1 = CALLER 
    0x1d2: v1d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e7: v1e7 = AND v1d2(0xffffffffffffffffffffffffffffffffffffffff), v1d1
    0x1e8: v1e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fd: v1fd = AND v1e8(0xffffffffffffffffffffffffffffffffffffffff), v1e7
    0x1ff: MSTORE v1ce(0x0), v1fd
    0x200: v200(0x20) = CONST 
    0x202: v202(0x20) = ADD v200(0x20), v1ce(0x0)
    0x205: MSTORE v202(0x20), v1ce(0x0)
    0x206: v206(0x20) = CONST 
    0x208: v208(0x40) = ADD v206(0x20), v202(0x20)
    0x209: v209(0x0) = CONST 
    0x20b: v20b = SHA3 v209(0x0), v208(0x40)
    0x20e: SSTORE v20b, v1cc_0
    0x210: v210 = TIMESTAMP 
    0x211: v211(0x1) = CONST 
    0x213: v213(0x0) = CONST 
    0x215: v215 = CALLER 
    0x216: v216(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22b: v22b = AND v216(0xffffffffffffffffffffffffffffffffffffffff), v215
    0x22c: v22c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x241: v241 = AND v22c(0xffffffffffffffffffffffffffffffffffffffff), v22b
    0x243: MSTORE v213(0x0), v241
    0x244: v244(0x20) = CONST 
    0x246: v246(0x20) = ADD v244(0x20), v213(0x0)
    0x249: MSTORE v246(0x20), v211(0x1)
    0x24a: v24a(0x20) = CONST 
    0x24c: v24c(0x40) = ADD v24a(0x20), v246(0x20)
    0x24d: v24d(0x0) = CONST 
    0x24f: v24f = SHA3 v24d(0x0), v24c(0x40)
    0x252: SSTORE v24f, v210
    0x254: v254(0x6) = CONST 
    0x256: v256(0x0) = CONST 
    0x259: v259 = SLOAD v254(0x6)
    0x25b: v25b(0x100) = CONST 
    0x25e: v25e(0x1) = EXP v25b(0x100), v256(0x0)
    0x260: v260 = DIV v259, v25e(0x1)
    0x261: v261(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x276: v276 = AND v261(0xffffffffffffffffffffffffffffffffffffffff), v260
    0x277: v277(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28c: v28c = AND v277(0xffffffffffffffffffffffffffffffffffffffff), v276
    0x28d: v28d(0x8fc) = CONST 
    0x290: v290(0x2b6) = CONST 
    0x293: v293(0x5) = CONST 
    0x295: v295(0x2a8) = CONST 
    0x298: v298(0x64) = CONST 
    0x29a: v29a = CALLVALUE 
    0x29b: v29b(0x9b2) = CONST 
    0x2a1: v2a1(0xffffffff) = CONST 
    0x2a6: v2a6(0x9b2) = AND v2a1(0xffffffff), v29b(0x9b2)
    0x2a7: v2a7_0 = CALLPRIVATE v2a6(0x9b2), v298(0x64), v29a, v295(0x2a8)

    Begin block 0x2a8
    prev=[0x1cd], succ=[0x2b6]
    =================================
    0x2a9: v2a9(0x9cd) = CONST 
    0x2af: v2af(0xffffffff) = CONST 
    0x2b4: v2b4(0x9cd) = AND v2af(0xffffffff), v2a9(0x9cd)
    0x2b5: v2b5_0 = CALLPRIVATE v2b4(0x9cd), v293(0x5), v2a7_0, v290(0x2b6)

    Begin block 0x2b6
    prev=[0x2a8], succ=[0x2d8, 0x2e1]
    =================================
    0x2b9: v2b9 = ISZERO v2b5_0
    0x2ba: v2ba = MUL v2b9, v28d(0x8fc)
    0x2bc: v2bc(0x40) = CONST 
    0x2be: v2be = MLOAD v2bc(0x40)
    0x2bf: v2bf(0x0) = CONST 
    0x2c1: v2c1(0x40) = CONST 
    0x2c3: v2c3 = MLOAD v2c1(0x40)
    0x2c6: v2c6 = SUB v2be, v2c3
    0x2cb: v2cb = CALL v2ba, v28c, v2b5_0, v2c3, v2c6, v2c3, v2bf(0x0)
    0x2d1: v2d1 = ISZERO v2cb
    0x2d3: v2d3 = ISZERO v2d1
    0x2d4: v2d4(0x2e1) = CONST 
    0x2d7: JUMPI v2d4(0x2e1), v2d3

    Begin block 0x2d8
    prev=[0x2b6], succ=[]
    =================================
    0x2d8: v2d8 = RETURNDATASIZE 
    0x2d9: v2d9(0x0) = CONST 
    0x2dc: RETURNDATACOPY v2d9(0x0), v2d9(0x0), v2d8
    0x2dd: v2dd = RETURNDATASIZE 
    0x2de: v2de(0x0) = CONST 
    0x2e0: REVERT v2de(0x0), v2dd

    Begin block 0x2e1
    prev=[0x2b6], succ=[0x337]
    =================================
    0x2e3: v2e3(0x9) = CONST 
    0x2e5: v2e5(0x0) = CONST 
    0x2e8: v2e8 = SLOAD v2e3(0x9)
    0x2ea: v2ea(0x100) = CONST 
    0x2ed: v2ed(0x1) = EXP v2ea(0x100), v2e5(0x0)
    0x2ef: v2ef = DIV v2e8, v2ed(0x1)
    0x2f0: v2f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x305: v305 = AND v2f0(0xffffffffffffffffffffffffffffffffffffffff), v2ef
    0x306: v306(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31b: v31b = AND v306(0xffffffffffffffffffffffffffffffffffffffff), v305
    0x31c: v31c(0x8fc) = CONST 
    0x31f: v31f(0x345) = CONST 
    0x322: v322(0x5) = CONST 
    0x324: v324(0x337) = CONST 
    0x327: v327(0x64) = CONST 
    0x329: v329 = CALLVALUE 
    0x32a: v32a(0x9b2) = CONST 
    0x330: v330(0xffffffff) = CONST 
    0x335: v335(0x9b2) = AND v330(0xffffffff), v32a(0x9b2)
    0x336: v336_0 = CALLPRIVATE v335(0x9b2), v327(0x64), v329, v324(0x337)

    Begin block 0x337
    prev=[0x2e1], succ=[0x345]
    =================================
    0x338: v338(0x9cd) = CONST 
    0x33e: v33e(0xffffffff) = CONST 
    0x343: v343(0x9cd) = AND v33e(0xffffffff), v338(0x9cd)
    0x344: v344_0 = CALLPRIVATE v343(0x9cd), v322(0x5), v336_0, v31f(0x345)

    Begin block 0x345
    prev=[0x337], succ=[0x367, 0x370]
    =================================
    0x348: v348 = ISZERO v344_0
    0x349: v349 = MUL v348, v31c(0x8fc)
    0x34b: v34b(0x40) = CONST 
    0x34d: v34d = MLOAD v34b(0x40)
    0x34e: v34e(0x0) = CONST 
    0x350: v350(0x40) = CONST 
    0x352: v352 = MLOAD v350(0x40)
    0x355: v355 = SUB v34d, v352
    0x35a: v35a = CALL v349, v31b, v344_0, v352, v355, v352, v34e(0x0)
    0x360: v360 = ISZERO v35a
    0x362: v362 = ISZERO v360
    0x363: v363(0x370) = CONST 
    0x366: JUMPI v363(0x370), v362

    Begin block 0x367
    prev=[0x345], succ=[]
    =================================
    0x367: v367 = RETURNDATASIZE 
    0x368: v368(0x0) = CONST 
    0x36b: RETURNDATACOPY v368(0x0), v368(0x0), v367
    0x36c: v36c = RETURNDATASIZE 
    0x36d: v36d(0x0) = CONST 
    0x36f: REVERT v36d(0x0), v36c

    Begin block 0x370
    prev=[0x345], succ=[]
    =================================
    0x372: v372(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e) = CONST 
    0x393: v393 = CALLER 
    0x394: v394 = CALLVALUE 
    0x395: v395(0x40) = CONST 
    0x397: v397 = MLOAD v395(0x40)
    0x39a: v39a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3af: v3af = AND v39a(0xffffffffffffffffffffffffffffffffffffffff), v393
    0x3b0: v3b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c5: v3c5 = AND v3b0(0xffffffffffffffffffffffffffffffffffffffff), v3af
    0x3c7: MSTORE v397, v3c5
    0x3c8: v3c8(0x20) = CONST 
    0x3ca: v3ca = ADD v3c8(0x20), v397
    0x3cd: MSTORE v3ca, v394
    0x3ce: v3ce(0x20) = CONST 
    0x3d0: v3d0 = ADD v3ce(0x20), v3ca
    0x3d5: v3d5(0x40) = CONST 
    0x3d7: v3d7 = MLOAD v3d5(0x40)
    0x3da: v3da = SUB v3d0, v3d7
    0x3dc: LOG1 v3d7, v3da, v372(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e)
    0x3dd: STOP 

}

function 0xe27(ve27arg0) private {
    Begin block 0xe27
    prev=[], succ=[0xe32]
    =================================
    0xe28: ve28(0x0) = CONST 
    0xe2a: ve2a(0xe32) = CONST 
    0xe2d: ve2d = CALLER 
    0xe2e: ve2e(0xf32) = CONST 
    0xe31: ve31_0 = CALLPRIVATE ve2e(0xf32), ve2d, ve2a(0xe32)

    Begin block 0xe32
    prev=[0xe27], succ=[]
    =================================
    0xe36: RETURNPRIVATE ve27arg0, ve31_0

}

function 0xf32(vf32arg0, vf32arg1) private {
    Begin block 0xf32
    prev=[], succ=[0xf91]
    =================================
    0xf33: vf33(0x0) = CONST 
    0xf36: vf36(0x0) = CONST 
    0xf39: vf39(0x0) = CONST 
    0xf3b: vf3b(0xf9f) = CONST 
    0xf3e: vf3e(0x3c) = CONST 
    0xf40: vf40(0xf91) = CONST 
    0xf43: vf43(0x1) = CONST 
    0xf45: vf45(0x0) = CONST 
    0xf48: vf48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf5d: vf5d = AND vf48(0xffffffffffffffffffffffffffffffffffffffff), vf32arg0
    0xf5e: vf5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf73: vf73 = AND vf5e(0xffffffffffffffffffffffffffffffffffffffff), vf5d
    0xf75: MSTORE vf45(0x0), vf73
    0xf76: vf76(0x20) = CONST 
    0xf78: vf78(0x20) = ADD vf76(0x20), vf45(0x0)
    0xf7b: MSTORE vf78(0x20), vf43(0x1)
    0xf7c: vf7c(0x20) = CONST 
    0xf7e: vf7e(0x40) = ADD vf7c(0x20), vf78(0x20)
    0xf7f: vf7f(0x0) = CONST 
    0xf81: vf81 = SHA3 vf7f(0x0), vf7e(0x40)
    0xf82: vf82 = SLOAD vf81
    0xf83: vf83 = TIMESTAMP 
    0xf84: vf84(0x1093) = CONST 
    0xf8a: vf8a(0xffffffff) = CONST 
    0xf8f: vf8f(0x1093) = AND vf8a(0xffffffff), vf84(0x1093)
    0xf90: vf90_0 = CALLPRIVATE vf8f(0x1093), vf82, vf83, vf40(0xf91)

    Begin block 0xf91
    prev=[0xf32], succ=[0xf9f]
    =================================
    0xf92: vf92(0x9b2) = CONST 
    0xf98: vf98(0xffffffff) = CONST 
    0xf9d: vf9d(0x9b2) = AND vf98(0xffffffff), vf92(0x9b2)
    0xf9e: vf9e_0 = CALLPRIVATE vf9d(0x9b2), vf3e(0x3c), vf90_0, vf3b(0xf9f)

    Begin block 0xf9f
    prev=[0xf91], succ=[0xff9]
    =================================
    0xfa2: vfa2(0x1007) = CONST 
    0xfa5: vfa5(0x64) = CONST 
    0xfa7: vfa7(0xff9) = CONST 
    0xfaa: vfaa(0x5) = CONST 
    0xfac: vfac = SLOAD vfaa(0x5)
    0xfad: vfad(0x0) = CONST 
    0xfb1: vfb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc6: vfc6 = AND vfb1(0xffffffffffffffffffffffffffffffffffffffff), vf32arg0
    0xfc7: vfc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfdc: vfdc = AND vfc7(0xffffffffffffffffffffffffffffffffffffffff), vfc6
    0xfde: MSTORE vfad(0x0), vfdc
    0xfdf: vfdf(0x20) = CONST 
    0xfe1: vfe1(0x20) = ADD vfdf(0x20), vfad(0x0)
    0xfe4: MSTORE vfe1(0x20), vfad(0x0)
    0xfe5: vfe5(0x20) = CONST 
    0xfe7: vfe7(0x40) = ADD vfe5(0x20), vfe1(0x20)
    0xfe8: vfe8(0x0) = CONST 
    0xfea: vfea = SHA3 vfe8(0x0), vfe7(0x40)
    0xfeb: vfeb = SLOAD vfea
    0xfec: vfec(0x9cd) = CONST 
    0xff2: vff2(0xffffffff) = CONST 
    0xff7: vff7(0x9cd) = AND vff2(0xffffffff), vfec(0x9cd)
    0xff8: vff8_0 = CALLPRIVATE vff7(0x9cd), vfac, vfeb, vfa7(0xff9)

    Begin block 0xff9
    prev=[0xf9f], succ=[0x1007]
    =================================
    0xffa: vffa(0x9b2) = CONST 
    0x1000: v1000(0xffffffff) = CONST 
    0x1005: v1005(0x9b2) = AND v1000(0xffffffff), vffa(0x9b2)
    0x1006: v1006_0 = CALLPRIVATE v1005(0x9b2), vfa5(0x64), vff8_0, vfa2(0x1007)

    Begin block 0x1007
    prev=[0xff9], succ=[0x1023]
    =================================
    0x100a: v100a(0x1031) = CONST 
    0x100d: v100d(0x11940) = CONST 
    0x1011: v1011(0x1023) = CONST 
    0x1016: v1016(0x9cd) = CONST 
    0x101c: v101c(0xffffffff) = CONST 
    0x1021: v1021(0x9cd) = AND v101c(0xffffffff), v1016(0x9cd)
    0x1022: v1022_0 = CALLPRIVATE v1021(0x9cd), vf9e_0, v1006_0, v1011(0x1023)

    Begin block 0x1023
    prev=[0x1007], succ=[0x1031]
    =================================
    0x1024: v1024(0x9b2) = CONST 
    0x102a: v102a(0xffffffff) = CONST 
    0x102f: v102f(0x9b2) = AND v102a(0xffffffff), v1024(0x9b2)
    0x1030: v1030_0 = CALLPRIVATE v102f(0x9b2), v100d(0x11940), v1022_0, v100a(0x1031)

    Begin block 0x1031
    prev=[0x1023], succ=[0x1085]
    =================================
    0x1034: v1034(0x1085) = CONST 
    0x1037: v1037(0x2) = CONST 
    0x1039: v1039(0x0) = CONST 
    0x103c: v103c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1051: v1051 = AND v103c(0xffffffffffffffffffffffffffffffffffffffff), vf32arg0
    0x1052: v1052(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1067: v1067 = AND v1052(0xffffffffffffffffffffffffffffffffffffffff), v1051
    0x1069: MSTORE v1039(0x0), v1067
    0x106a: v106a(0x20) = CONST 
    0x106c: v106c(0x20) = ADD v106a(0x20), v1039(0x0)
    0x106f: MSTORE v106c(0x20), v1037(0x2)
    0x1070: v1070(0x20) = CONST 
    0x1072: v1072(0x40) = ADD v1070(0x20), v106c(0x20)
    0x1073: v1073(0x0) = CONST 
    0x1075: v1075 = SHA3 v1073(0x0), v1072(0x40)
    0x1076: v1076 = SLOAD v1075
    0x1078: v1078(0x1093) = CONST 
    0x107e: v107e(0xffffffff) = CONST 
    0x1083: v1083(0x1093) = AND v107e(0xffffffff), v1078(0x1093)
    0x1084: v1084_0 = CALLPRIVATE v1083(0x1093), v1076, v1030_0, v1034(0x1085)

    Begin block 0x1085
    prev=[0x1031], succ=[]
    =================================
    0x1092: RETURNPRIVATE vf32arg1, v1084_0

}

