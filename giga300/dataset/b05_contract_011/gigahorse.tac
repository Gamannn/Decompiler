// ---- Gigahorse recovered facts ----
// Contract: b05_contract_011
// Public functions (8):
//   amountRaised()  [0x7b3e5e7b]
//   balanceOf(address)  [0x70a08231]
//   beneficiary()  [0x38af3eed]
//   deadline()  [0x29dcb0cf]
//   fallback()  [0x00000000]
//   safeWithdrawal()  [0xfd6b7ef8]
//   tokenBalance()  [0x9e1a4d19]
//   tokenReward()  [0x6e66f6e9]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1a4c0]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x154c0: v154c0(0x1a4c0) = CONST 
    0x154e0: JUMPI v154c0(0x1a4c0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1aec0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x29dcb0cf) = CONST 
    0x3c: v3c = EQ v37(0x29dcb0cf), v35
    0x15ec0: v15ec0(0x1aec0) = CONST 
    0x15ee0: JUMPI v15ec0(0x1aec0), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1b8c0]
    =================================
    0x42: v42(0x38af3eed) = CONST 
    0x47: v47 = EQ v42(0x38af3eed), v35
    0x168c0: v168c0(0x1b8c0) = CONST 
    0x168e0: JUMPI v168c0(0x1b8c0), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1c2c0]
    =================================
    0x4d: v4d(0x6e66f6e9) = CONST 
    0x52: v52 = EQ v4d(0x6e66f6e9), v35
    0x172c0: v172c0(0x1c2c0) = CONST 
    0x172e0: JUMPI v172c0(0x1c2c0), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x1ccc0]
    =================================
    0x58: v58(0x70a08231) = CONST 
    0x5d: v5d = EQ v58(0x70a08231), v35
    0x17cc0: v17cc0(0x1ccc0) = CONST 
    0x17ce0: JUMPI v17cc0(0x1ccc0), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x1d6c0]
    =================================
    0x63: v63(0x7b3e5e7b) = CONST 
    0x68: v68 = EQ v63(0x7b3e5e7b), v35
    0x186c0: v186c0(0x1d6c0) = CONST 
    0x186e0: JUMPI v186c0(0x1d6c0), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x1e0c0]
    =================================
    0x6e: v6e(0x9e1a4d19) = CONST 
    0x73: v73 = EQ v6e(0x9e1a4d19), v35
    0x190c0: v190c0(0x1e0c0) = CONST 
    0x190e0: JUMPI v190c0(0x1e0c0), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x1a4c0, 0x1eac0]
    =================================
    0x79: v79(0xfd6b7ef8) = CONST 
    0x7e: v7e = EQ v79(0xfd6b7ef8), v35
    0x19ac0: v19ac0(0x1eac0) = CONST 
    0x19ae0: JUMPI v19ac0(0x1eac0), v7e

    Begin block 0x1a4c0
    prev=[0x0, 0x78], succ=[]
    =================================
    0x1a4e0: v1a4e0(0x83) = CONST 
    0x1a500: CALLPRIVATE v1a4e0(0x83)

    Begin block 0x1eac0
    prev=[0x78], succ=[]
    =================================
    0x1eae0: v1eae0(0x438) = CONST 
    0x1eb00: CALLPRIVATE v1eae0(0x438)

    Begin block 0x1e0c0
    prev=[0x6d], succ=[]
    =================================
    0x1e0e0: v1e0e0(0x40f) = CONST 
    0x1e100: CALLPRIVATE v1e0e0(0x40f)

    Begin block 0x1d6c0
    prev=[0x62], succ=[]
    =================================
    0x1d6e0: v1d6e0(0x3e6) = CONST 
    0x1d700: CALLPRIVATE v1d6e0(0x3e6)

    Begin block 0x1ccc0
    prev=[0x57], succ=[]
    =================================
    0x1cce0: v1cce0(0x399) = CONST 
    0x1cd00: CALLPRIVATE v1cce0(0x399)

    Begin block 0x1c2c0
    prev=[0x4c], succ=[]
    =================================
    0x1c2e0: v1c2e0(0x344) = CONST 
    0x1c300: CALLPRIVATE v1c2e0(0x344)

    Begin block 0x1b8c0
    prev=[0x41], succ=[]
    =================================
    0x1b8e0: v1b8e0(0x2ef) = CONST 
    0x1b900: CALLPRIVATE v1b8e0(0x2ef)

    Begin block 0x1aec0
    prev=[0xd], succ=[]
    =================================
    0x1aee0: v1aee0(0x2c6) = CONST 
    0x1af00: CALLPRIVATE v1aee0(0x2c6)

}

function deadline()() public {
    Begin block 0x2c6
    prev=[], succ=[0x2cd, 0x2d1]
    =================================
    0x2c7: v2c7 = CALLVALUE 
    0x2c8: v2c8 = ISZERO v2c7
    0x2c9: v2c9(0x2d1) = CONST 
    0x2cc: JUMPI v2c9(0x2d1), v2c8

    Begin block 0x2cd
    prev=[0x2c6], succ=[]
    =================================
    0x2cd: v2cd(0x0) = CONST 
    0x2d0: REVERT v2cd(0x0), v2cd(0x0)

    Begin block 0x2d1
    prev=[0x2c6], succ=[0x481]
    =================================
    0x2d2: v2d2(0x2d9) = CONST 
    0x2d5: v2d5(0x481) = CONST 
    0x2d8: JUMP v2d5(0x481)

    Begin block 0x481
    prev=[0x2d1], succ=[0x2d9]
    =================================
    0x482: v482(0x3) = CONST 
    0x484: v484 = SLOAD v482(0x3)
    0x486: JUMP v2d2(0x2d9)

    Begin block 0x2d9
    prev=[0x481], succ=[]
    =================================
    0x2da: v2da(0x40) = CONST 
    0x2dc: v2dc = MLOAD v2da(0x40)
    0x2e0: MSTORE v2dc, v484
    0x2e1: v2e1(0x20) = CONST 
    0x2e3: v2e3 = ADD v2e1(0x20), v2dc
    0x2e7: v2e7(0x40) = CONST 
    0x2e9: v2e9 = MLOAD v2e7(0x40)
    0x2ec: v2ec = SUB v2e3, v2e9
    0x2ee: RETURN v2e9, v2ec

}

function beneficiary()() public {
    Begin block 0x2ef
    prev=[], succ=[0x2f6, 0x2fa]
    =================================
    0x2f0: v2f0 = CALLVALUE 
    0x2f1: v2f1 = ISZERO v2f0
    0x2f2: v2f2(0x2fa) = CONST 
    0x2f5: JUMPI v2f2(0x2fa), v2f1

    Begin block 0x2f6
    prev=[0x2ef], succ=[]
    =================================
    0x2f6: v2f6(0x0) = CONST 
    0x2f9: REVERT v2f6(0x0), v2f6(0x0)

    Begin block 0x2fa
    prev=[0x2ef], succ=[0x487]
    =================================
    0x2fb: v2fb(0x302) = CONST 
    0x2fe: v2fe(0x487) = CONST 
    0x301: JUMP v2fe(0x487)

    Begin block 0x487
    prev=[0x2fa], succ=[0x302]
    =================================
    0x488: v488(0x0) = CONST 
    0x48c: v48c = SLOAD v488(0x0)
    0x48e: v48e(0x100) = CONST 
    0x491: v491(0x1) = EXP v48e(0x100), v488(0x0)
    0x493: v493 = DIV v48c, v491(0x1)
    0x494: v494(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a9: v4a9 = AND v494(0xffffffffffffffffffffffffffffffffffffffff), v493
    0x4ab: JUMP v2fb(0x302)

    Begin block 0x302
    prev=[0x487], succ=[]
    =================================
    0x303: v303(0x40) = CONST 
    0x305: v305 = MLOAD v303(0x40)
    0x308: v308(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31d: v31d = AND v308(0xffffffffffffffffffffffffffffffffffffffff), v4a9
    0x31e: v31e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x333: v333 = AND v31e(0xffffffffffffffffffffffffffffffffffffffff), v31d
    0x335: MSTORE v305, v333
    0x336: v336(0x20) = CONST 
    0x338: v338 = ADD v336(0x20), v305
    0x33c: v33c(0x40) = CONST 
    0x33e: v33e = MLOAD v33c(0x40)
    0x341: v341 = SUB v338, v33e
    0x343: RETURN v33e, v341

}

function tokenReward()() public {
    Begin block 0x344
    prev=[], succ=[0x34b, 0x34f]
    =================================
    0x345: v345 = CALLVALUE 
    0x346: v346 = ISZERO v345
    0x347: v347(0x34f) = CONST 
    0x34a: JUMPI v347(0x34f), v346

    Begin block 0x34b
    prev=[0x344], succ=[]
    =================================
    0x34b: v34b(0x0) = CONST 
    0x34e: REVERT v34b(0x0), v34b(0x0)

    Begin block 0x34f
    prev=[0x344], succ=[0x4ac]
    =================================
    0x350: v350(0x357) = CONST 
    0x353: v353(0x4ac) = CONST 
    0x356: JUMP v353(0x4ac)

    Begin block 0x4ac
    prev=[0x34f], succ=[0x357]
    =================================
    0x4ad: v4ad(0x7) = CONST 
    0x4af: v4af(0x0) = CONST 
    0x4b2: v4b2 = SLOAD v4ad(0x7)
    0x4b4: v4b4(0x100) = CONST 
    0x4b7: v4b7(0x1) = EXP v4b4(0x100), v4af(0x0)
    0x4b9: v4b9 = DIV v4b2, v4b7(0x1)
    0x4ba: v4ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4cf: v4cf = AND v4ba(0xffffffffffffffffffffffffffffffffffffffff), v4b9
    0x4d1: JUMP v350(0x357)

    Begin block 0x357
    prev=[0x4ac], succ=[]
    =================================
    0x358: v358(0x40) = CONST 
    0x35a: v35a = MLOAD v358(0x40)
    0x35d: v35d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x372: v372 = AND v35d(0xffffffffffffffffffffffffffffffffffffffff), v4cf
    0x373: v373(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x388: v388 = AND v373(0xffffffffffffffffffffffffffffffffffffffff), v372
    0x38a: MSTORE v35a, v388
    0x38b: v38b(0x20) = CONST 
    0x38d: v38d = ADD v38b(0x20), v35a
    0x391: v391(0x40) = CONST 
    0x393: v393 = MLOAD v391(0x40)
    0x396: v396 = SUB v38d, v393
    0x398: RETURN v393, v396

}

function balanceOf(address)() public {
    Begin block 0x399
    prev=[], succ=[0x3a0, 0x3a4]
    =================================
    0x39a: v39a = CALLVALUE 
    0x39b: v39b = ISZERO v39a
    0x39c: v39c(0x3a4) = CONST 
    0x39f: JUMPI v39c(0x3a4), v39b

    Begin block 0x3a0
    prev=[0x399], succ=[]
    =================================
    0x3a0: v3a0(0x0) = CONST 
    0x3a3: REVERT v3a0(0x0), v3a0(0x0)

    Begin block 0x3a4
    prev=[0x399], succ=[0x4d2]
    =================================
    0x3a5: v3a5(0x3d0) = CONST 
    0x3a8: v3a8(0x4) = CONST 
    0x3ac: v3ac = CALLDATALOAD v3a8(0x4)
    0x3ad: v3ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c2: v3c2 = AND v3ad(0xffffffffffffffffffffffffffffffffffffffff), v3ac
    0x3c4: v3c4(0x20) = CONST 
    0x3c6: v3c6(0x24) = ADD v3c4(0x20), v3a8(0x4)
    0x3cc: v3cc(0x4d2) = CONST 
    0x3cf: JUMP v3cc(0x4d2)

    Begin block 0x4d2
    prev=[0x3a4], succ=[0x3d0]
    =================================
    0x4d3: v4d3(0x8) = CONST 
    0x4d5: v4d5(0x20) = CONST 
    0x4d7: MSTORE v4d5(0x20), v4d3(0x8)
    0x4d9: v4d9(0x0) = CONST 
    0x4db: MSTORE v4d9(0x0), v3c2
    0x4dc: v4dc(0x40) = CONST 
    0x4de: v4de(0x0) = CONST 
    0x4e0: v4e0 = SHA3 v4de(0x0), v4dc(0x40)
    0x4e1: v4e1(0x0) = CONST 
    0x4e7: v4e7 = SLOAD v4e0
    0x4e9: JUMP v3a5(0x3d0)

    Begin block 0x3d0
    prev=[0x4d2], succ=[]
    =================================
    0x3d1: v3d1(0x40) = CONST 
    0x3d3: v3d3 = MLOAD v3d1(0x40)
    0x3d7: MSTORE v3d3, v4e7
    0x3d8: v3d8(0x20) = CONST 
    0x3da: v3da = ADD v3d8(0x20), v3d3
    0x3de: v3de(0x40) = CONST 
    0x3e0: v3e0 = MLOAD v3de(0x40)
    0x3e3: v3e3 = SUB v3da, v3e0
    0x3e5: RETURN v3e0, v3e3

}

function amountRaised()() public {
    Begin block 0x3e6
    prev=[], succ=[0x3ed, 0x3f1]
    =================================
    0x3e7: v3e7 = CALLVALUE 
    0x3e8: v3e8 = ISZERO v3e7
    0x3e9: v3e9(0x3f1) = CONST 
    0x3ec: JUMPI v3e9(0x3f1), v3e8

    Begin block 0x3ed
    prev=[0x3e6], succ=[]
    =================================
    0x3ed: v3ed(0x0) = CONST 
    0x3f0: REVERT v3ed(0x0), v3ed(0x0)

    Begin block 0x3f1
    prev=[0x3e6], succ=[0x4ea]
    =================================
    0x3f2: v3f2(0x3f9) = CONST 
    0x3f5: v3f5(0x4ea) = CONST 
    0x3f8: JUMP v3f5(0x4ea)

    Begin block 0x4ea
    prev=[0x3f1], succ=[0x3f9]
    =================================
    0x4eb: v4eb(0x2) = CONST 
    0x4ed: v4ed = SLOAD v4eb(0x2)
    0x4ef: JUMP v3f2(0x3f9)

    Begin block 0x3f9
    prev=[0x4ea], succ=[]
    =================================
    0x3fa: v3fa(0x40) = CONST 
    0x3fc: v3fc = MLOAD v3fa(0x40)
    0x400: MSTORE v3fc, v4ed
    0x401: v401(0x20) = CONST 
    0x403: v403 = ADD v401(0x20), v3fc
    0x407: v407(0x40) = CONST 
    0x409: v409 = MLOAD v407(0x40)
    0x40c: v40c = SUB v403, v409
    0x40e: RETURN v409, v40c

}

function tokenBalance()() public {
    Begin block 0x40f
    prev=[], succ=[0x416, 0x41a]
    =================================
    0x410: v410 = CALLVALUE 
    0x411: v411 = ISZERO v410
    0x412: v412(0x41a) = CONST 
    0x415: JUMPI v412(0x41a), v411

    Begin block 0x416
    prev=[0x40f], succ=[]
    =================================
    0x416: v416(0x0) = CONST 
    0x419: REVERT v416(0x0), v416(0x0)

    Begin block 0x41a
    prev=[0x40f], succ=[0x4f0]
    =================================
    0x41b: v41b(0x422) = CONST 
    0x41e: v41e(0x4f0) = CONST 
    0x421: JUMP v41e(0x4f0)

    Begin block 0x4f0
    prev=[0x41a], succ=[0x422]
    =================================
    0x4f1: v4f1(0x1) = CONST 
    0x4f3: v4f3 = SLOAD v4f1(0x1)
    0x4f5: JUMP v41b(0x422)

    Begin block 0x422
    prev=[0x4f0], succ=[]
    =================================
    0x423: v423(0x40) = CONST 
    0x425: v425 = MLOAD v423(0x40)
    0x429: MSTORE v425, v4f3
    0x42a: v42a(0x20) = CONST 
    0x42c: v42c = ADD v42a(0x20), v425
    0x430: v430(0x40) = CONST 
    0x432: v432 = MLOAD v430(0x40)
    0x435: v435 = SUB v42c, v432
    0x437: RETURN v432, v435

}

function safeWithdrawal()() public {
    Begin block 0x438
    prev=[], succ=[0x43f, 0x443]
    =================================
    0x439: v439 = CALLVALUE 
    0x43a: v43a = ISZERO v439
    0x43b: v43b(0x443) = CONST 
    0x43e: JUMPI v43b(0x443), v43a

    Begin block 0x43f
    prev=[0x438], succ=[]
    =================================
    0x43f: v43f(0x0) = CONST 
    0x442: REVERT v43f(0x0), v43f(0x0)

    Begin block 0x443
    prev=[0x438], succ=[0x44b]
    =================================
    0x444: v444(0x44b) = CONST 
    0x447: v447(0x4f6) = CONST 
    0x44a: CALLPRIVATE v447(0x4f6), v444(0x44b)

    Begin block 0x44b
    prev=[0x443], succ=[]
    =================================
    0x44c: STOP 

}

function 0x44d(v44darg0, v44darg1, v44darg2) private {
    Begin block 0x44d
    prev=[], succ=[0x45a, 0x45b]
    =================================
    0x44e: v44e(0x0) = CONST 
    0x454: v454 = ISZERO v44darg0
    0x455: v455 = ISZERO v454
    0x456: v456(0x45b) = CONST 
    0x459: JUMPI v456(0x45b), v455

    Begin block 0x45a
    prev=[0x44d], succ=[]
    =================================
    0x45a: THROW 

    Begin block 0x45b
    prev=[0x44d], succ=[]
    =================================
    0x45c: v45c = DIV v44darg1, v44darg0
    0x467: RETURNPRIVATE v44darg2, v45c

}

function 0x4f6(v4f6arg0) private {
    Begin block 0x4f6
    prev=[], succ=[0x502, 0x5cc0]
    =================================
    0x4f7: v4f7(0x3) = CONST 
    0x4f9: v4f9 = SLOAD v4f7(0x3)
    0x4fa: v4fa = TIMESTAMP 
    0x4fb: v4fb = LT v4fa, v4f9
    0x4fc: v4fc = ISZERO v4fb
    0x4fd: v4fd = ISZERO v4fc
    0x4fe: v4fe(0x5cc0) = CONST 
    0x501: JUMPI v4fe(0x5cc0), v4fd

    Begin block 0x502
    prev=[0x4f6], succ=[0x55f, 0x5ce1]
    =================================
    0x502: v502(0x0) = CONST 
    0x506: v506 = SLOAD v502(0x0)
    0x508: v508(0x100) = CONST 
    0x50b: v50b(0x1) = EXP v508(0x100), v502(0x0)
    0x50d: v50d = DIV v506, v50b(0x1)
    0x50e: v50e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x523: v523 = AND v50e(0xffffffffffffffffffffffffffffffffffffffff), v50d
    0x524: v524(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x539: v539 = AND v524(0xffffffffffffffffffffffffffffffffffffffff), v523
    0x53a: v53a(0x8fc) = CONST 
    0x53d: v53d(0x2) = CONST 
    0x53f: v53f = SLOAD v53d(0x2)
    0x542: v542 = ISZERO v53f
    0x543: v543 = MUL v542, v53a(0x8fc)
    0x545: v545(0x40) = CONST 
    0x547: v547 = MLOAD v545(0x40)
    0x548: v548(0x0) = CONST 
    0x54a: v54a(0x40) = CONST 
    0x54c: v54c = MLOAD v54a(0x40)
    0x54f: v54f = SUB v547, v54c
    0x554: v554 = CALL v543, v539, v53f, v54c, v54f, v54c, v548(0x0)
    0x55a: v55a = ISZERO v554
    0x55b: v55b(0x5ce1) = CONST 
    0x55e: JUMPI v55b(0x5ce1), v55a

    Begin block 0x55f
    prev=[0x502], succ=[0x71a, 0x71e]
    =================================
    0x55f: v55f(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x580: v580(0x0) = CONST 
    0x584: v584 = SLOAD v580(0x0)
    0x586: v586(0x100) = CONST 
    0x589: v589(0x1) = EXP v586(0x100), v580(0x0)
    0x58b: v58b = DIV v584, v589(0x1)
    0x58c: v58c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a1: v5a1 = AND v58c(0xffffffffffffffffffffffffffffffffffffffff), v58b
    0x5a2: v5a2(0x2) = CONST 
    0x5a4: v5a4 = SLOAD v5a2(0x2)
    0x5a5: v5a5(0x0) = CONST 
    0x5a7: v5a7(0x40) = CONST 
    0x5a9: v5a9 = MLOAD v5a7(0x40)
    0x5ac: v5ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c1: v5c1 = AND v5ac(0xffffffffffffffffffffffffffffffffffffffff), v5a1
    0x5c2: v5c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d7: v5d7 = AND v5c2(0xffffffffffffffffffffffffffffffffffffffff), v5c1
    0x5d9: MSTORE v5a9, v5d7
    0x5da: v5da(0x20) = CONST 
    0x5dc: v5dc = ADD v5da(0x20), v5a9
    0x5df: MSTORE v5dc, v5a4
    0x5e0: v5e0(0x20) = CONST 
    0x5e2: v5e2 = ADD v5e0(0x20), v5dc
    0x5e4: v5e4(0x1) = ISZERO v5a5(0x0)
    0x5e5: v5e5(0x0) = ISZERO v5e4(0x1)
    0x5e6: v5e6(0x1) = ISZERO v5e5(0x0)
    0x5e7: v5e7(0x0) = ISZERO v5e6(0x1)
    0x5e9: MSTORE v5e2, v5e7(0x0)
    0x5ea: v5ea(0x20) = CONST 
    0x5ec: v5ec = ADD v5ea(0x20), v5e2
    0x5f2: v5f2(0x40) = CONST 
    0x5f4: v5f4 = MLOAD v5f2(0x40)
    0x5f7: v5f7 = SUB v5ec, v5f4
    0x5f9: LOG1 v5f4, v5f7, v55f(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x5fa: v5fa(0x7) = CONST 
    0x5fc: v5fc(0x0) = CONST 
    0x5ff: v5ff = SLOAD v5fa(0x7)
    0x601: v601(0x100) = CONST 
    0x604: v604(0x1) = EXP v601(0x100), v5fc(0x0)
    0x606: v606 = DIV v5ff, v604(0x1)
    0x607: v607(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61c: v61c = AND v607(0xffffffffffffffffffffffffffffffffffffffff), v606
    0x61d: v61d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x632: v632 = AND v61d(0xffffffffffffffffffffffffffffffffffffffff), v61c
    0x633: v633(0xa9059cbb) = CONST 
    0x638: v638(0x0) = CONST 
    0x63c: v63c = SLOAD v638(0x0)
    0x63e: v63e(0x100) = CONST 
    0x641: v641(0x1) = EXP v63e(0x100), v638(0x0)
    0x643: v643 = DIV v63c, v641(0x1)
    0x644: v644(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x659: v659 = AND v644(0xffffffffffffffffffffffffffffffffffffffff), v643
    0x65a: v65a(0x7) = CONST 
    0x65c: v65c(0x0) = CONST 
    0x65f: v65f = SLOAD v65a(0x7)
    0x661: v661(0x100) = CONST 
    0x664: v664(0x1) = EXP v661(0x100), v65c(0x0)
    0x666: v666 = DIV v65f, v664(0x1)
    0x667: v667(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x67c: v67c = AND v667(0xffffffffffffffffffffffffffffffffffffffff), v666
    0x67d: v67d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x692: v692 = AND v67d(0xffffffffffffffffffffffffffffffffffffffff), v67c
    0x693: v693(0x70a08231) = CONST 
    0x698: v698 = ADDRESS 
    0x699: v699(0x0) = CONST 
    0x69b: v69b(0x40) = CONST 
    0x69d: v69d = MLOAD v69b(0x40)
    0x69e: v69e(0x20) = CONST 
    0x6a0: v6a0 = ADD v69e(0x20), v69d
    0x6a1: MSTORE v6a0, v699(0x0)
    0x6a2: v6a2(0x40) = CONST 
    0x6a4: v6a4 = MLOAD v6a2(0x40)
    0x6a6: v6a6(0xffffffff) = CONST 
    0x6ab: v6ab(0x70a08231) = AND v6a6(0xffffffff), v693(0x70a08231)
    0x6ac: v6ac(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x6ca: v6ca(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v6ac(0x100000000000000000000000000000000000000000000000000000000), v6ab(0x70a08231)
    0x6cc: MSTORE v6a4, v6ca(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x6cd: v6cd(0x4) = CONST 
    0x6cf: v6cf = ADD v6cd(0x4), v6a4
    0x6d2: v6d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e7: v6e7 = AND v6d2(0xffffffffffffffffffffffffffffffffffffffff), v698
    0x6e8: v6e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6fd: v6fd = AND v6e8(0xffffffffffffffffffffffffffffffffffffffff), v6e7
    0x6ff: MSTORE v6cf, v6fd
    0x700: v700(0x20) = CONST 
    0x702: v702 = ADD v700(0x20), v6cf
    0x706: v706(0x20) = CONST 
    0x708: v708(0x40) = CONST 
    0x70a: v70a = MLOAD v708(0x40)
    0x70d: v70d = SUB v702, v70a
    0x70f: v70f(0x0) = CONST 
    0x713: v713 = EXTCODESIZE v692
    0x714: v714 = ISZERO v713
    0x715: v715 = ISZERO v714
    0x716: v716(0x71e) = CONST 
    0x719: JUMPI v716(0x71e), v715

    Begin block 0x71a
    prev=[0x55f], succ=[]
    =================================
    0x71a: v71a(0x0) = CONST 
    0x71d: REVERT v71a(0x0), v71a(0x0)

    Begin block 0x71e
    prev=[0x55f], succ=[0x72b, 0x72f]
    =================================
    0x71f: v71f(0x2c6) = CONST 
    0x722: v722 = GAS 
    0x723: v723 = SUB v722, v71f(0x2c6)
    0x724: v724 = CALL v723, v692, v70f(0x0), v70a, v70d, v70a, v706(0x20)
    0x725: v725 = ISZERO v724
    0x726: v726 = ISZERO v725
    0x727: v727(0x72f) = CONST 
    0x72a: JUMPI v727(0x72f), v726

    Begin block 0x72b
    prev=[0x71e], succ=[]
    =================================
    0x72b: v72b(0x0) = CONST 
    0x72e: REVERT v72b(0x0), v72b(0x0)

    Begin block 0x72f
    prev=[0x71e], succ=[0x7b9, 0x7bd]
    =================================
    0x733: v733(0x40) = CONST 
    0x735: v735 = MLOAD v733(0x40)
    0x737: v737 = MLOAD v735
    0x73a: v73a(0x40) = CONST 
    0x73c: v73c = MLOAD v73a(0x40)
    0x73e: v73e(0xffffffff) = CONST 
    0x743: v743 = AND v73e(0xffffffff), v633(0xa9059cbb)
    0x744: v744(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x762: v762 = MUL v744(0x100000000000000000000000000000000000000000000000000000000), v743
    0x764: MSTORE v73c, v762
    0x765: v765(0x4) = CONST 
    0x767: v767 = ADD v765(0x4), v73c
    0x76a: v76a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x77f: v77f = AND v76a(0xffffffffffffffffffffffffffffffffffffffff), v659
    0x780: v780(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x795: v795 = AND v780(0xffffffffffffffffffffffffffffffffffffffff), v77f
    0x797: MSTORE v767, v795
    0x798: v798(0x20) = CONST 
    0x79a: v79a = ADD v798(0x20), v767
    0x79d: MSTORE v79a, v737
    0x79e: v79e(0x20) = CONST 
    0x7a0: v7a0 = ADD v79e(0x20), v79a
    0x7a5: v7a5(0x0) = CONST 
    0x7a7: v7a7(0x40) = CONST 
    0x7a9: v7a9 = MLOAD v7a7(0x40)
    0x7ac: v7ac = SUB v7a0, v7a9
    0x7ae: v7ae(0x0) = CONST 
    0x7b2: v7b2 = EXTCODESIZE v632
    0x7b3: v7b3 = ISZERO v7b2
    0x7b4: v7b4 = ISZERO v7b3
    0x7b5: v7b5(0x7bd) = CONST 
    0x7b8: JUMPI v7b5(0x7bd), v7b4

    Begin block 0x7b9
    prev=[0x72f], succ=[]
    =================================
    0x7b9: v7b9(0x0) = CONST 
    0x7bc: REVERT v7b9(0x0), v7b9(0x0)

    Begin block 0x7bd
    prev=[0x72f], succ=[0x7ca, 0x7ce]
    =================================
    0x7be: v7be(0x2c6) = CONST 
    0x7c1: v7c1 = GAS 
    0x7c2: v7c2 = SUB v7c1, v7be(0x2c6)
    0x7c3: v7c3 = CALL v7c2, v632, v7ae(0x0), v7a9, v7ac, v7a9, v7a5(0x0)
    0x7c4: v7c4 = ISZERO v7c3
    0x7c5: v7c5 = ISZERO v7c4
    0x7c6: v7c6(0x7ce) = CONST 
    0x7c9: JUMPI v7c6(0x7ce), v7c5

    Begin block 0x7ca
    prev=[0x7bd], succ=[]
    =================================
    0x7ca: v7ca(0x0) = CONST 
    0x7cd: REVERT v7ca(0x0), v7ca(0x0)

    Begin block 0x7ce
    prev=[0x7bd], succ=[0x8398]
    =================================
    0x7d2: v7d2(0x0) = CONST 
    0x7d4: v7d4(0x1) = CONST 
    0x7d8: SSTORE v7d4(0x1), v7d2(0x0)
    0x2430: v2430(0x8398) = CONST 
    0x2450: JUMP v2430(0x8398)

    Begin block 0x8398
    prev=[0x7ce], succ=[0xaa2e]
    =================================
    0xa9ee: va9ee(0xaa2e) = CONST 
    0xaa0e: JUMP va9ee(0xaa2e)

    Begin block 0xaa2e
    prev=[0x8398], succ=[]
    =================================
    0xaa2f: RETURNPRIVATE v4f6arg0

    Begin block 0x5ce1
    prev=[0x502], succ=[0xaa4f]
    =================================
    0x8337: v8337(0xaa4f) = CONST 
    0x8357: JUMP v8337(0xaa4f)

    Begin block 0xaa4f
    prev=[0x5ce1], succ=[]
    =================================
    0xaa50: RETURNPRIVATE v4f6arg0

    Begin block 0x5cc0
    prev=[0x4f6], succ=[]
    =================================
    0x5cc1: RETURNPRIVATE v4f6arg0

}

function fallback()() public {
    Begin block 0x83
    prev=[], succ=[0x92, 0x2c2]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: v87(0x3) = CONST 
    0x89: v89 = SLOAD v87(0x3)
    0x8a: v8a = TIMESTAMP 
    0x8b: v8b = GT v8a, v89
    0x8c: v8c = ISZERO v8b
    0x8d: v8d = ISZERO v8c
    0x8e: v8e(0x2c2) = CONST 
    0x91: JUMPI v8e(0x2c2), v8d

    Begin block 0x92
    prev=[0x83], succ=[0x102, 0x11c]
    =================================
    0x92: v92 = CALLVALUE 
    0x96: v96(0x8) = CONST 
    0x98: v98(0x0) = CONST 
    0x9a: v9a = CALLER 
    0x9b: v9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0: vb0 = AND v9b(0xffffffffffffffffffffffffffffffffffffffff), v9a
    0xb1: vb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6: vc6 = AND vb1(0xffffffffffffffffffffffffffffffffffffffff), vb0
    0xc8: MSTORE v98(0x0), vc6
    0xc9: vc9(0x20) = CONST 
    0xcb: vcb(0x20) = ADD vc9(0x20), v98(0x0)
    0xce: MSTORE vcb(0x20), v96(0x8)
    0xcf: vcf(0x20) = CONST 
    0xd1: vd1(0x40) = ADD vcf(0x20), vcb(0x20)
    0xd2: vd2(0x0) = CONST 
    0xd4: vd4 = SHA3 vd2(0x0), vd1(0x40)
    0xd5: vd5(0x0) = CONST 
    0xd9: vd9 = SLOAD vd4
    0xda: vda = ADD vd9, v92
    0xe0: SSTORE vd4, vda
    0xe3: ve3(0x2) = CONST 
    0xe5: ve5(0x0) = CONST 
    0xe9: ve9 = SLOAD ve3(0x2)
    0xea: vea = ADD ve9, v92
    0xf0: SSTORE ve3(0x2), vea
    0xf2: vf2(0x93a80) = CONST 
    0xf6: vf6(0x6) = CONST 
    0xf8: vf8 = SLOAD vf6(0x6)
    0xf9: vf9 = ADD vf8, vf2(0x93a80)
    0xfa: vfa = TIMESTAMP 
    0xfb: vfb = GT vfa, vf9
    0xfc: vfc = ISZERO vfb
    0xfd: vfd = ISZERO vfc
    0xfe: vfe(0x11c) = CONST 
    0x101: JUMPI vfe(0x11c), vfd

    Begin block 0x102
    prev=[0x92], succ=[0x115]
    =================================
    0x102: v102(0x115) = CONST 
    0x105: v105(0x1bc16d674ec80000) = CONST 
    0x10e: v10e(0x4) = CONST 
    0x110: v110 = SLOAD v10e(0x4)
    0x111: v111(0x44d) = CONST 
    0x114: v114_0 = CALLPRIVATE v111(0x44d), v110, v105(0x1bc16d674ec80000), v102(0x115)

    Begin block 0x115
    prev=[0x102], succ=[0x133]
    =================================
    0x118: v118(0x133) = CONST 
    0x11b: JUMP v118(0x133)

    Begin block 0x133
    prev=[0x115, 0x130], succ=[0x143]
    =================================
    0x133_0x0: v133_0 = PHI v114_0, v12f_0
    0x134: v134(0x148) = CONST 
    0x137: v137(0x1) = CONST 
    0x139: v139 = SLOAD v137(0x1)
    0x13a: v13a(0x143) = CONST 
    0x13f: v13f(0x44d) = CONST 
    0x142: v142_0 = CALLPRIVATE v13f(0x44d), v133_0, v92, v13a(0x143)

    Begin block 0x143
    prev=[0x133], succ=[0x468]
    =================================
    0x144: v144(0x468) = CONST 
    0x147: JUMP v144(0x468)

    Begin block 0x468
    prev=[0x143], succ=[0x475, 0x476]
    =================================
    0x469: v469(0x0) = CONST 
    0x46d: v46d = GT v142_0, v139
    0x46e: v46e = ISZERO v46d
    0x46f: v46f = ISZERO v46e
    0x470: v470 = ISZERO v46f
    0x471: v471(0x476) = CONST 
    0x474: JUMPI v471(0x476), v470

    Begin block 0x475
    prev=[0x468], succ=[]
    =================================
    0x475: THROW 

    Begin block 0x476
    prev=[0x468], succ=[0x148]
    =================================
    0x479: v479 = SUB v139, v142_0
    0x480: JUMP v134(0x148)

    Begin block 0x148
    prev=[0x476], succ=[0x15a, 0x15e]
    =================================
    0x149: v149(0x1) = CONST 
    0x14d: SSTORE v149(0x1), v479
    0x14f: v14f(0x0) = CONST 
    0x151: v151(0x1) = CONST 
    0x153: v153 = SLOAD v151(0x1)
    0x154: v154 = LT v153, v14f(0x0)
    0x155: v155 = ISZERO v154
    0x156: v156(0x15e) = CONST 
    0x159: JUMPI v156(0x15e), v155

    Begin block 0x15a
    prev=[0x148], succ=[]
    =================================
    0x15a: v15a(0x0) = CONST 
    0x15d: REVERT v15a(0x0), v15a(0x0)

    Begin block 0x15e
    prev=[0x148], succ=[0x1b1]
    =================================
    0x15e_0x0: v15e_0 = PHI v114_0, v12f_0
    0x15f: v15f(0x7) = CONST 
    0x161: v161(0x0) = CONST 
    0x164: v164 = SLOAD v15f(0x7)
    0x166: v166(0x100) = CONST 
    0x169: v169(0x1) = EXP v166(0x100), v161(0x0)
    0x16b: v16b = DIV v164, v169(0x1)
    0x16c: v16c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x181: v181 = AND v16c(0xffffffffffffffffffffffffffffffffffffffff), v16b
    0x182: v182(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x197: v197 = AND v182(0xffffffffffffffffffffffffffffffffffffffff), v181
    0x198: v198(0xa9059cbb) = CONST 
    0x19d: v19d = CALLER 
    0x19e: v19e(0x1b1) = CONST 
    0x1a1: v1a1(0xde0b6b3a7640000) = CONST 
    0x1ab: v1ab = MUL v92, v1a1(0xde0b6b3a7640000)
    0x1ad: v1ad(0x44d) = CONST 
    0x1b0: v1b0_0 = CALLPRIVATE v1ad(0x44d), v15e_0, v1ab, v19e(0x1b1)

    Begin block 0x1b1
    prev=[0x15e], succ=[0x231, 0x235]
    =================================
    0x1b2: v1b2(0x40) = CONST 
    0x1b4: v1b4 = MLOAD v1b2(0x40)
    0x1b6: v1b6(0xffffffff) = CONST 
    0x1bb: v1bb = AND v1b6(0xffffffff), v198(0xa9059cbb)
    0x1bc: v1bc(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1da: v1da = MUL v1bc(0x100000000000000000000000000000000000000000000000000000000), v1bb
    0x1dc: MSTORE v1b4, v1da
    0x1dd: v1dd(0x4) = CONST 
    0x1df: v1df = ADD v1dd(0x4), v1b4
    0x1e2: v1e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f7: v1f7 = AND v1e2(0xffffffffffffffffffffffffffffffffffffffff), v19d
    0x1f8: v1f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20d: v20d = AND v1f8(0xffffffffffffffffffffffffffffffffffffffff), v1f7
    0x20f: MSTORE v1df, v20d
    0x210: v210(0x20) = CONST 
    0x212: v212 = ADD v210(0x20), v1df
    0x215: MSTORE v212, v1b0_0
    0x216: v216(0x20) = CONST 
    0x218: v218 = ADD v216(0x20), v212
    0x21d: v21d(0x0) = CONST 
    0x21f: v21f(0x40) = CONST 
    0x221: v221 = MLOAD v21f(0x40)
    0x224: v224 = SUB v218, v221
    0x226: v226(0x0) = CONST 
    0x22a: v22a = EXTCODESIZE v197
    0x22b: v22b = ISZERO v22a
    0x22c: v22c = ISZERO v22b
    0x22d: v22d(0x235) = CONST 
    0x230: JUMPI v22d(0x235), v22c

    Begin block 0x231
    prev=[0x1b1], succ=[]
    =================================
    0x231: v231(0x0) = CONST 
    0x234: REVERT v231(0x0), v231(0x0)

    Begin block 0x235
    prev=[0x1b1], succ=[0x242, 0x246]
    =================================
    0x236: v236(0x2c6) = CONST 
    0x239: v239 = GAS 
    0x23a: v23a = SUB v239, v236(0x2c6)
    0x23b: v23b = CALL v23a, v197, v226(0x0), v221, v224, v221, v21d(0x0)
    0x23c: v23c = ISZERO v23b
    0x23d: v23d = ISZERO v23c
    0x23e: v23e(0x246) = CONST 
    0x241: JUMPI v23e(0x246), v23d

    Begin block 0x242
    prev=[0x235], succ=[]
    =================================
    0x242: v242(0x0) = CONST 
    0x245: REVERT v242(0x0), v242(0x0)

    Begin block 0x246
    prev=[0x235], succ=[0x2c2]
    =================================
    0x24a: v24a(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x26b: v26b = CALLER 
    0x26d: v26d(0x1) = CONST 
    0x26f: v26f(0x40) = CONST 
    0x271: v271 = MLOAD v26f(0x40)
    0x274: v274(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x289: v289 = AND v274(0xffffffffffffffffffffffffffffffffffffffff), v26b
    0x28a: v28a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29f: v29f = AND v28a(0xffffffffffffffffffffffffffffffffffffffff), v289
    0x2a1: MSTORE v271, v29f
    0x2a2: v2a2(0x20) = CONST 
    0x2a4: v2a4 = ADD v2a2(0x20), v271
    0x2a7: MSTORE v2a4, v92
    0x2a8: v2a8(0x20) = CONST 
    0x2aa: v2aa = ADD v2a8(0x20), v2a4
    0x2ac: v2ac(0x0) = ISZERO v26d(0x1)
    0x2ad: v2ad(0x1) = ISZERO v2ac(0x0)
    0x2ae: v2ae(0x0) = ISZERO v2ad(0x1)
    0x2af: v2af(0x1) = ISZERO v2ae(0x0)
    0x2b1: MSTORE v2aa, v2af(0x1)
    0x2b2: v2b2(0x20) = CONST 
    0x2b4: v2b4 = ADD v2b2(0x20), v2aa
    0x2ba: v2ba(0x40) = CONST 
    0x2bc: v2bc = MLOAD v2ba(0x40)
    0x2bf: v2bf = SUB v2b4, v2bc
    0x2c1: LOG1 v2bc, v2bf, v24a(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x1a30: v1a30(0x2c2) = CONST 
    0x1a50: JUMP v1a30(0x2c2)

    Begin block 0x2c2
    prev=[0x83, 0x246], succ=[]
    =================================
    0x2c5: STOP 

    Begin block 0x11c
    prev=[0x92], succ=[0x130]
    =================================
    0x11d: v11d(0x130) = CONST 
    0x120: v120(0x29a2241af62c0000) = CONST 
    0x129: v129(0x4) = CONST 
    0x12b: v12b = SLOAD v129(0x4)
    0x12c: v12c(0x44d) = CONST 
    0x12f: v12f_0 = CALLPRIVATE v12c(0x44d), v12b, v120(0x29a2241af62c0000), v11d(0x130)

    Begin block 0x130
    prev=[0x11c], succ=[0x133]
    =================================
    0x1030: v1030(0x133) = CONST 
    0x1050: JUMP v1030(0x133)

}

