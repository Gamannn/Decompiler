// ---- Gigahorse recovered facts ----
// Contract: b05_contract_160
// Public functions (17):
//   FREE_SUPPLY()  [0x9858cf19]
//   INITIAL_SUPPLY()  [0x2ff2e9dc]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   fallback()  [0x00000000]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   safeWithdrawal()  [0xfd6b7ef8]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (6 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
// Access-guarded functions (4):
//   decreaseApproval(address,uint256) guarded by 0x2
//   fallback() guarded by 0x0
//   fallback() guarded by 0x4
//   transfer(address,uint256) guarded by 0x0
//   transferFrom(address,address,uint256) guarded by 0x2
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x29654]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1ec54: v1ec54(0x29654) = CONST 
    0x1ec74: JUMPI v1ec54(0x29654), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x2a054]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x1f654: v1f654(0x2a054) = CONST 
    0x1f674: JUMPI v1f654(0x2a054), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x2aa54]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x20054: v20054(0x2aa54) = CONST 
    0x20074: JUMPI v20054(0x2aa54), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x2b454]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x20a54: v20a54(0x2b454) = CONST 
    0x20a74: JUMPI v20a54(0x2b454), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2be54]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x21454: v21454(0x2be54) = CONST 
    0x21474: JUMPI v21454(0x2be54), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x2c854]
    =================================
    0x63: v63(0x2ff2e9dc) = CONST 
    0x68: v68 = EQ v63(0x2ff2e9dc), v35
    0x21e54: v21e54(0x2c854) = CONST 
    0x21e74: JUMPI v21e54(0x2c854), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x2d254]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x22854: v22854(0x2d254) = CONST 
    0x22874: JUMPI v22854(0x2d254), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x2dc54]
    =================================
    0x79: v79(0x42966c68) = CONST 
    0x7e: v7e = EQ v79(0x42966c68), v35
    0x23254: v23254(0x2dc54) = CONST 
    0x23274: JUMPI v23254(0x2dc54), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x2e654]
    =================================
    0x84: v84(0x66188463) = CONST 
    0x89: v89 = EQ v84(0x66188463), v35
    0x23c54: v23c54(0x2e654) = CONST 
    0x23c74: JUMPI v23c54(0x2e654), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x2f054]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x24654: v24654(0x2f054) = CONST 
    0x24674: JUMPI v24654(0x2f054), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2fa54]
    =================================
    0x9a: v9a(0x8da5cb5b) = CONST 
    0x9f: v9f = EQ v9a(0x8da5cb5b), v35
    0x25054: v25054(0x2fa54) = CONST 
    0x25074: JUMPI v25054(0x2fa54), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x30454]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x25a54: v25a54(0x30454) = CONST 
    0x25a74: JUMPI v25a54(0x30454), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x30e54]
    =================================
    0xb0: vb0(0x9858cf19) = CONST 
    0xb5: vb5 = EQ vb0(0x9858cf19), v35
    0x26454: v26454(0x30e54) = CONST 
    0x26474: JUMPI v26454(0x30e54), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x31854]
    =================================
    0xbb: vbb(0xa9059cbb) = CONST 
    0xc0: vc0 = EQ vbb(0xa9059cbb), v35
    0x26e54: v26e54(0x31854) = CONST 
    0x26e74: JUMPI v26e54(0x31854), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x32254]
    =================================
    0xc6: vc6(0xd73dd623) = CONST 
    0xcb: vcb = EQ vc6(0xd73dd623), v35
    0x27854: v27854(0x32254) = CONST 
    0x27874: JUMPI v27854(0x32254), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x32c54]
    =================================
    0xd1: vd1(0xdd62ed3e) = CONST 
    0xd6: vd6 = EQ vd1(0xdd62ed3e), v35
    0x28254: v28254(0x32c54) = CONST 
    0x28274: JUMPI v28254(0x32c54), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0x29654, 0x33654]
    =================================
    0xdc: vdc(0xfd6b7ef8) = CONST 
    0xe1: ve1 = EQ vdc(0xfd6b7ef8), v35
    0x28c54: v28c54(0x33654) = CONST 
    0x28c74: JUMPI v28c54(0x33654), ve1

    Begin block 0x29654
    prev=[0x0, 0xdb], succ=[]
    =================================
    0x29674: v29674(0xe6) = CONST 
    0x29694: CALLPRIVATE v29674(0xe6)

    Begin block 0x33654
    prev=[0xdb], succ=[]
    =================================
    0x33674: v33674(0x6ef) = CONST 
    0x33694: CALLPRIVATE v33674(0x6ef)

    Begin block 0x32c54
    prev=[0xd0], succ=[]
    =================================
    0x32c74: v32c74(0x678) = CONST 
    0x32c94: CALLPRIVATE v32c74(0x678)

    Begin block 0x32254
    prev=[0xc5], succ=[]
    =================================
    0x32274: v32274(0x613) = CONST 
    0x32294: CALLPRIVATE v32274(0x613)

    Begin block 0x31854
    prev=[0xba], succ=[]
    =================================
    0x31874: v31874(0x5ae) = CONST 
    0x31894: CALLPRIVATE v31874(0x5ae)

    Begin block 0x30e54
    prev=[0xaf], succ=[]
    =================================
    0x30e74: v30e74(0x583) = CONST 
    0x30e94: CALLPRIVATE v30e74(0x583)

    Begin block 0x30454
    prev=[0xa4], succ=[]
    =================================
    0x30474: v30474(0x4f3) = CONST 
    0x30494: CALLPRIVATE v30474(0x4f3)

    Begin block 0x2fa54
    prev=[0x99], succ=[]
    =================================
    0x2fa74: v2fa74(0x49c) = CONST 
    0x2fa94: CALLPRIVATE v2fa74(0x49c)

    Begin block 0x2f054
    prev=[0x8e], succ=[]
    =================================
    0x2f074: v2f074(0x445) = CONST 
    0x2f094: CALLPRIVATE v2f074(0x445)

    Begin block 0x2e654
    prev=[0x83], succ=[]
    =================================
    0x2e674: v2e674(0x3e0) = CONST 
    0x2e694: CALLPRIVATE v2e674(0x3e0)

    Begin block 0x2dc54
    prev=[0x78], succ=[]
    =================================
    0x2dc74: v2dc74(0x3b3) = CONST 
    0x2dc94: CALLPRIVATE v2dc74(0x3b3)

    Begin block 0x2d254
    prev=[0x6d], succ=[]
    =================================
    0x2d274: v2d274(0x382) = CONST 
    0x2d294: CALLPRIVATE v2d274(0x382)

    Begin block 0x2c854
    prev=[0x62], succ=[]
    =================================
    0x2c874: v2c874(0x357) = CONST 
    0x2c894: CALLPRIVATE v2c874(0x357)

    Begin block 0x2be54
    prev=[0x57], succ=[]
    =================================
    0x2be74: v2be74(0x2d2) = CONST 
    0x2be94: CALLPRIVATE v2be74(0x2d2)

    Begin block 0x2b454
    prev=[0x4c], succ=[]
    =================================
    0x2b474: v2b474(0x2a7) = CONST 
    0x2b494: CALLPRIVATE v2b474(0x2a7)

    Begin block 0x2aa54
    prev=[0x41], succ=[]
    =================================
    0x2aa74: v2aa74(0x242) = CONST 
    0x2aa94: CALLPRIVATE v2aa74(0x242)

    Begin block 0x2a054
    prev=[0xd], succ=[]
    =================================
    0x2a074: v2a074(0x1b2) = CONST 
    0x2a094: CALLPRIVATE v2a074(0x1b2)

}

function 0x1765(v1765arg0) private {
    Begin block 0x1765
    prev=[], succ=[0x17bd, 0x17c1]
    =================================
    0x1766: v1766(0x3) = CONST 
    0x1768: v1768(0x0) = CONST 
    0x176b: v176b = SLOAD v1766(0x3)
    0x176d: v176d(0x100) = CONST 
    0x1770: v1770(0x1) = EXP v176d(0x100), v1768(0x0)
    0x1772: v1772 = DIV v176b, v1770(0x1)
    0x1773: v1773(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1788: v1788 = AND v1773(0xffffffffffffffffffffffffffffffffffffffff), v1772
    0x1789: v1789(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x179e: v179e = AND v1789(0xffffffffffffffffffffffffffffffffffffffff), v1788
    0x179f: v179f = CALLER 
    0x17a0: v17a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17b5: v17b5 = AND v17a0(0xffffffffffffffffffffffffffffffffffffffff), v179f
    0x17b6: v17b6 = EQ v17b5, v179e
    0x17b7: v17b7 = ISZERO v17b6
    0x17b8: v17b8 = ISZERO v17b7
    0x17b9: v17b9(0x17c1) = CONST 
    0x17bc: JUMPI v17b9(0x17c1), v17b8

    Begin block 0x17bd
    prev=[0x1765], succ=[]
    =================================
    0x17bd: v17bd(0x0) = CONST 
    0x17c0: REVERT v17bd(0x0), v17bd(0x0)

    Begin block 0x17c1
    prev=[0x1765], succ=[0x1837, 0x1840]
    =================================
    0x17c2: v17c2(0x3) = CONST 
    0x17c4: v17c4(0x0) = CONST 
    0x17c7: v17c7 = SLOAD v17c2(0x3)
    0x17c9: v17c9(0x100) = CONST 
    0x17cc: v17cc(0x1) = EXP v17c9(0x100), v17c4(0x0)
    0x17ce: v17ce = DIV v17c7, v17cc(0x1)
    0x17cf: v17cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17e4: v17e4 = AND v17cf(0xffffffffffffffffffffffffffffffffffffffff), v17ce
    0x17e5: v17e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17fa: v17fa = AND v17e5(0xffffffffffffffffffffffffffffffffffffffff), v17e4
    0x17fb: v17fb(0x8fc) = CONST 
    0x17fe: v17fe = ADDRESS 
    0x17ff: v17ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1814: v1814 = AND v17ff(0xffffffffffffffffffffffffffffffffffffffff), v17fe
    0x1815: v1815 = BALANCE v1814
    0x1818: v1818 = ISZERO v1815
    0x1819: v1819 = MUL v1818, v17fb(0x8fc)
    0x181b: v181b(0x40) = CONST 
    0x181d: v181d = MLOAD v181b(0x40)
    0x181e: v181e(0x0) = CONST 
    0x1820: v1820(0x40) = CONST 
    0x1822: v1822 = MLOAD v1820(0x40)
    0x1825: v1825 = SUB v181d, v1822
    0x182a: v182a = CALL v1819, v17fa, v1815, v1822, v1825, v1822, v181e(0x0)
    0x1830: v1830 = ISZERO v182a
    0x1832: v1832 = ISZERO v1830
    0x1833: v1833(0x1840) = CONST 
    0x1836: JUMPI v1833(0x1840), v1832

    Begin block 0x1837
    prev=[0x17c1], succ=[]
    =================================
    0x1837: v1837 = RETURNDATASIZE 
    0x1838: v1838(0x0) = CONST 
    0x183b: RETURNDATACOPY v1838(0x0), v1838(0x0), v1837
    0x183c: v183c = RETURNDATASIZE 
    0x183d: v183d(0x0) = CONST 
    0x183f: REVERT v183d(0x0), v183c

    Begin block 0x1840
    prev=[0x17c1], succ=[]
    =================================
    0x1842: RETURNPRIVATE v1765arg0

}

function 0x1843(v1843arg0, v1843arg1, v1843arg2) private {
    Begin block 0x1843
    prev=[], succ=[0x1850, 0x1851]
    =================================
    0x1844: v1844(0x0) = CONST 
    0x1848: v1848 = GT v1843arg0, v1843arg1
    0x1849: v1849 = ISZERO v1848
    0x184a: v184a = ISZERO v1849
    0x184b: v184b = ISZERO v184a
    0x184c: v184c(0x1851) = CONST 
    0x184f: JUMPI v184c(0x1851), v184b

    Begin block 0x1850
    prev=[0x1843], succ=[]
    =================================
    0x1850: THROW 

    Begin block 0x1851
    prev=[0x1843], succ=[]
    =================================
    0x1854: v1854 = SUB v1843arg1, v1843arg0
    0x185b: RETURNPRIVATE v1843arg2, v1854

}

function 0x185c(v185carg0, v185carg1, v185carg2) private {
    Begin block 0x185c
    prev=[], succ=[0x186e, 0x186f]
    =================================
    0x185d: v185d(0x0) = CONST 
    0x1861: v1861 = ADD v185carg1, v185carg0
    0x1866: v1866 = LT v1861, v185carg1
    0x1867: v1867 = ISZERO v1866
    0x1868: v1868 = ISZERO v1867
    0x1869: v1869 = ISZERO v1868
    0x186a: v186a(0x186f) = CONST 
    0x186d: JUMPI v186a(0x186f), v1869

    Begin block 0x186e
    prev=[0x185c], succ=[]
    =================================
    0x186e: THROW 

    Begin block 0x186f
    prev=[0x185c], succ=[]
    =================================
    0x1877: RETURNPRIVATE v185carg2, v1861

}

function name()() public {
    Begin block 0x1b2
    prev=[], succ=[0x1ba, 0x1be]
    =================================
    0x1b3: v1b3 = CALLVALUE 
    0x1b5: v1b5 = ISZERO v1b3
    0x1b6: v1b6(0x1be) = CONST 
    0x1b9: JUMPI v1b6(0x1be), v1b5

    Begin block 0x1ba
    prev=[0x1b2], succ=[]
    =================================
    0x1ba: v1ba(0x0) = CONST 
    0x1bd: REVERT v1ba(0x0), v1ba(0x0)

    Begin block 0x1be
    prev=[0x1b2], succ=[0xa68]
    =================================
    0x1c0: v1c0(0x1c7) = CONST 
    0x1c3: v1c3(0xa68) = CONST 
    0x1c6: JUMP v1c3(0xa68)

    Begin block 0xa68
    prev=[0x1be], succ=[0x1c7]
    =================================
    0xa69: va69(0x40) = CONST 
    0xa6c: va6c = MLOAD va69(0x40)
    0xa6f: va6f = ADD va6c, va69(0x40)
    0xa70: va70(0x40) = CONST 
    0xa72: MSTORE va70(0x40), va6f
    0xa74: va74(0x17) = CONST 
    0xa77: MSTORE va6c, va74(0x17)
    0xa78: va78(0x20) = CONST 
    0xa7a: va7a = ADD va78(0x20), va6c
    0xa7b: va7b(0x4f6e65204d65747269632054686174204d617474657273000000000000000000) = CONST 
    0xa9d: MSTORE va7a, va7b(0x4f6e65204d65747269632054686174204d617474657273000000000000000000)
    0xaa0: JUMP v1c0(0x1c7)

    Begin block 0x1c7
    prev=[0xa68], succ=[0x1ec]
    =================================
    0x1c8: v1c8(0x40) = CONST 
    0x1ca: v1ca = MLOAD v1c8(0x40)
    0x1cd: v1cd(0x20) = CONST 
    0x1cf: v1cf = ADD v1cd(0x20), v1ca
    0x1d2: v1d2 = SUB v1cf, v1ca
    0x1d4: MSTORE v1ca, v1d2
    0x1d8: v1d8 = MLOAD va6c
    0x1da: MSTORE v1cf, v1d8
    0x1db: v1db(0x20) = CONST 
    0x1dd: v1dd = ADD v1db(0x20), v1cf
    0x1e1: v1e1 = MLOAD va6c
    0x1e3: v1e3(0x20) = CONST 
    0x1e5: v1e5 = ADD v1e3(0x20), va6c
    0x1ea: v1ea(0x0) = CONST 
    0x3ecc: v3ecc(0x1ec) = CONST 
    0x3eec: JUMP v3ecc(0x1ec)

    Begin block 0x1ec
    prev=[0x1c7, 0x1f5], succ=[0x1f5, 0x207]
    =================================
    0x1ec_0x0: v1ec_0 = PHI v1ea(0x0), v200
    0x1ef: v1ef = LT v1ec_0, v1e1
    0x1f0: v1f0 = ISZERO v1ef
    0x1f1: v1f1(0x207) = CONST 
    0x1f4: JUMPI v1f1(0x207), v1f0

    Begin block 0x1f5
    prev=[0x1ec], succ=[0x1ec]
    =================================
    0x1f5_0x0: v1f5_0 = PHI v1ea(0x0), v200
    0x1f7: v1f7 = ADD v1e5, v1f5_0
    0x1f8: v1f8 = MLOAD v1f7
    0x1fb: v1fb = ADD v1dd, v1f5_0
    0x1fc: MSTORE v1fb, v1f8
    0x1fd: v1fd(0x20) = CONST 
    0x200: v200 = ADD v1f5_0, v1fd(0x20)
    0x203: v203(0x1ec) = CONST 
    0x206: JUMP v203(0x1ec)

    Begin block 0x207
    prev=[0x1ec], succ=[0x21b, 0x234]
    =================================
    0x210: v210 = ADD v1e1, v1dd
    0x212: v212(0x1f) = CONST 
    0x214: v214 = AND v212(0x1f), v1e1
    0x216: v216 = ISZERO v214
    0x217: v217(0x234) = CONST 
    0x21a: JUMPI v217(0x234), v216

    Begin block 0x21b
    prev=[0x207], succ=[0x234]
    =================================
    0x21d: v21d = SUB v210, v214
    0x21f: v21f = MLOAD v21d
    0x220: v220(0x1) = CONST 
    0x223: v223(0x20) = CONST 
    0x225: v225 = SUB v223(0x20), v214
    0x226: v226(0x100) = CONST 
    0x229: v229 = EXP v226(0x100), v225
    0x22a: v22a = SUB v229, v220(0x1)
    0x22b: v22b = NOT v22a
    0x22c: v22c = AND v22b, v21f
    0x22e: MSTORE v21d, v22c
    0x22f: v22f(0x20) = CONST 
    0x231: v231 = ADD v22f(0x20), v21d
    0x48cc: v48cc(0x234) = CONST 
    0x48ec: JUMP v48cc(0x234)

    Begin block 0x234
    prev=[0x207, 0x21b], succ=[]
    =================================
    0x234_0x1: v234_1 = PHI v210, v231
    0x23a: v23a(0x40) = CONST 
    0x23c: v23c = MLOAD v23a(0x40)
    0x23f: v23f = SUB v234_1, v23c
    0x241: RETURN v23c, v23f

}

function approve(address,uint256)() public {
    Begin block 0x242
    prev=[], succ=[0x24a, 0x24e]
    =================================
    0x243: v243 = CALLVALUE 
    0x245: v245 = ISZERO v243
    0x246: v246(0x24e) = CONST 
    0x249: JUMPI v246(0x24e), v245

    Begin block 0x24a
    prev=[0x242], succ=[]
    =================================
    0x24a: v24a(0x0) = CONST 
    0x24d: REVERT v24a(0x0), v24a(0x0)

    Begin block 0x24e
    prev=[0x242], succ=[0xaa1]
    =================================
    0x250: v250(0x28d) = CONST 
    0x253: v253(0x4) = CONST 
    0x256: v256 = CALLDATASIZE 
    0x257: v257 = SUB v256, v253(0x4)
    0x259: v259 = ADD v253(0x4), v257
    0x25d: v25d = CALLDATALOAD v253(0x4)
    0x25e: v25e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x273: v273 = AND v25e(0xffffffffffffffffffffffffffffffffffffffff), v25d
    0x275: v275(0x20) = CONST 
    0x277: v277(0x24) = ADD v275(0x20), v253(0x4)
    0x27d: v27d = CALLDATALOAD v277(0x24)
    0x27f: v27f(0x20) = CONST 
    0x281: v281(0x44) = ADD v27f(0x20), v277(0x24)
    0x289: v289(0xaa1) = CONST 
    0x28c: JUMP v289(0xaa1)

    Begin block 0xaa1
    prev=[0x24e], succ=[0x28d]
    =================================
    0xaa2: vaa2(0x0) = CONST 
    0xaa5: vaa5(0x2) = CONST 
    0xaa7: vaa7(0x0) = CONST 
    0xaa9: vaa9 = CALLER 
    0xaaa: vaaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabf: vabf = AND vaaa(0xffffffffffffffffffffffffffffffffffffffff), vaa9
    0xac0: vac0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad5: vad5 = AND vac0(0xffffffffffffffffffffffffffffffffffffffff), vabf
    0xad7: MSTORE vaa7(0x0), vad5
    0xad8: vad8(0x20) = CONST 
    0xada: vada(0x20) = ADD vad8(0x20), vaa7(0x0)
    0xadd: MSTORE vada(0x20), vaa5(0x2)
    0xade: vade(0x20) = CONST 
    0xae0: vae0(0x40) = ADD vade(0x20), vada(0x20)
    0xae1: vae1(0x0) = CONST 
    0xae3: vae3 = SHA3 vae1(0x0), vae0(0x40)
    0xae4: vae4(0x0) = CONST 
    0xae7: vae7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafc: vafc = AND vae7(0xffffffffffffffffffffffffffffffffffffffff), v273
    0xafd: vafd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb12: vb12 = AND vafd(0xffffffffffffffffffffffffffffffffffffffff), vafc
    0xb14: MSTORE vae4(0x0), vb12
    0xb15: vb15(0x20) = CONST 
    0xb17: vb17(0x20) = ADD vb15(0x20), vae4(0x0)
    0xb1a: MSTORE vb17(0x20), vae3
    0xb1b: vb1b(0x20) = CONST 
    0xb1d: vb1d(0x40) = ADD vb1b(0x20), vb17(0x20)
    0xb1e: vb1e(0x0) = CONST 
    0xb20: vb20 = SHA3 vb1e(0x0), vb1d(0x40)
    0xb23: SSTORE vb20, v27d
    0xb26: vb26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3b: vb3b = AND vb26(0xffffffffffffffffffffffffffffffffffffffff), v273
    0xb3c: vb3c = CALLER 
    0xb3d: vb3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb52: vb52 = AND vb3d(0xffffffffffffffffffffffffffffffffffffffff), vb3c
    0xb53: vb53(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xb75: vb75(0x40) = CONST 
    0xb77: vb77 = MLOAD vb75(0x40)
    0xb7b: MSTORE vb77, v27d
    0xb7c: vb7c(0x20) = CONST 
    0xb7e: vb7e = ADD vb7c(0x20), vb77
    0xb82: vb82(0x40) = CONST 
    0xb84: vb84 = MLOAD vb82(0x40)
    0xb87: vb87 = SUB vb7e, vb84
    0xb89: LOG3 vb84, vb87, vb53(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vb52, vb3b
    0xb8a: vb8a(0x1) = CONST 
    0xb92: JUMP v250(0x28d)

    Begin block 0x28d
    prev=[0xaa1], succ=[]
    =================================
    0x28e: v28e(0x40) = CONST 
    0x290: v290 = MLOAD v28e(0x40)
    0x293: v293 = ISZERO vb8a(0x1)
    0x294: v294 = ISZERO v293
    0x295: v295 = ISZERO v294
    0x296: v296 = ISZERO v295
    0x298: MSTORE v290, v296
    0x299: v299(0x20) = CONST 
    0x29b: v29b = ADD v299(0x20), v290
    0x29f: v29f(0x40) = CONST 
    0x2a1: v2a1 = MLOAD v29f(0x40)
    0x2a4: v2a4 = SUB v29b, v2a1
    0x2a6: RETURN v2a1, v2a4

}

function totalSupply()() public {
    Begin block 0x2a7
    prev=[], succ=[0x2af, 0x2b3]
    =================================
    0x2a8: v2a8 = CALLVALUE 
    0x2aa: v2aa = ISZERO v2a8
    0x2ab: v2ab(0x2b3) = CONST 
    0x2ae: JUMPI v2ab(0x2b3), v2aa

    Begin block 0x2af
    prev=[0x2a7], succ=[]
    =================================
    0x2af: v2af(0x0) = CONST 
    0x2b2: REVERT v2af(0x0), v2af(0x0)

    Begin block 0x2b3
    prev=[0x2a7], succ=[0xb93]
    =================================
    0x2b5: v2b5(0x2bc) = CONST 
    0x2b8: v2b8(0xb93) = CONST 
    0x2bb: JUMP v2b8(0xb93)

    Begin block 0xb93
    prev=[0x2b3], succ=[0x2bc]
    =================================
    0xb94: vb94(0x0) = CONST 
    0xb96: vb96(0x1) = CONST 
    0xb98: vb98 = SLOAD vb96(0x1)
    0xb9c: JUMP v2b5(0x2bc)

    Begin block 0x2bc
    prev=[0xb93], succ=[]
    =================================
    0x2bd: v2bd(0x40) = CONST 
    0x2bf: v2bf = MLOAD v2bd(0x40)
    0x2c3: MSTORE v2bf, vb98
    0x2c4: v2c4(0x20) = CONST 
    0x2c6: v2c6 = ADD v2c4(0x20), v2bf
    0x2ca: v2ca(0x40) = CONST 
    0x2cc: v2cc = MLOAD v2ca(0x40)
    0x2cf: v2cf = SUB v2c6, v2cc
    0x2d1: RETURN v2cc, v2cf

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2d2
    prev=[], succ=[0x2da, 0x2de]
    =================================
    0x2d3: v2d3 = CALLVALUE 
    0x2d5: v2d5 = ISZERO v2d3
    0x2d6: v2d6(0x2de) = CONST 
    0x2d9: JUMPI v2d6(0x2de), v2d5

    Begin block 0x2da
    prev=[0x2d2], succ=[]
    =================================
    0x2da: v2da(0x0) = CONST 
    0x2dd: REVERT v2da(0x0), v2da(0x0)

    Begin block 0x2de
    prev=[0x2d2], succ=[0xb9d]
    =================================
    0x2e0: v2e0(0x33d) = CONST 
    0x2e3: v2e3(0x4) = CONST 
    0x2e6: v2e6 = CALLDATASIZE 
    0x2e7: v2e7 = SUB v2e6, v2e3(0x4)
    0x2e9: v2e9 = ADD v2e3(0x4), v2e7
    0x2ed: v2ed = CALLDATALOAD v2e3(0x4)
    0x2ee: v2ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x303: v303 = AND v2ee(0xffffffffffffffffffffffffffffffffffffffff), v2ed
    0x305: v305(0x20) = CONST 
    0x307: v307(0x24) = ADD v305(0x20), v2e3(0x4)
    0x30d: v30d = CALLDATALOAD v307(0x24)
    0x30e: v30e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x323: v323 = AND v30e(0xffffffffffffffffffffffffffffffffffffffff), v30d
    0x325: v325(0x20) = CONST 
    0x327: v327(0x44) = ADD v325(0x20), v307(0x24)
    0x32d: v32d = CALLDATALOAD v327(0x44)
    0x32f: v32f(0x20) = CONST 
    0x331: v331(0x64) = ADD v32f(0x20), v327(0x44)
    0x339: v339(0xb9d) = CONST 
    0x33c: JUMP v339(0xb9d)

    Begin block 0xb9d
    prev=[0x2de], succ=[0xbd6, 0xbda]
    =================================
    0xb9e: vb9e(0x0) = CONST 
    0xba1: vba1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb6: vbb6(0x0) = AND vba1(0xffffffffffffffffffffffffffffffffffffffff), vb9e(0x0)
    0xbb8: vbb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcd: vbcd = AND vbb8(0xffffffffffffffffffffffffffffffffffffffff), v323
    0xbce: vbce = EQ vbcd, vbb6(0x0)
    0xbcf: vbcf = ISZERO vbce
    0xbd0: vbd0 = ISZERO vbcf
    0xbd1: vbd1 = ISZERO vbd0
    0xbd2: vbd2(0xbda) = CONST 
    0xbd5: JUMPI vbd2(0xbda), vbd1

    Begin block 0xbd6
    prev=[0xb9d], succ=[]
    =================================
    0xbd6: vbd6(0x0) = CONST 
    0xbd9: REVERT vbd6(0x0), vbd6(0x0)

    Begin block 0xbda
    prev=[0xb9d], succ=[0xc23, 0xc27]
    =================================
    0xbdb: vbdb(0x0) = CONST 
    0xbdf: vbdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf4: vbf4 = AND vbdf(0xffffffffffffffffffffffffffffffffffffffff), v303
    0xbf5: vbf5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0a: vc0a = AND vbf5(0xffffffffffffffffffffffffffffffffffffffff), vbf4
    0xc0c: MSTORE vbdb(0x0), vc0a
    0xc0d: vc0d(0x20) = CONST 
    0xc0f: vc0f(0x20) = ADD vc0d(0x20), vbdb(0x0)
    0xc12: MSTORE vc0f(0x20), vbdb(0x0)
    0xc13: vc13(0x20) = CONST 
    0xc15: vc15(0x40) = ADD vc13(0x20), vc0f(0x20)
    0xc16: vc16(0x0) = CONST 
    0xc18: vc18 = SHA3 vc16(0x0), vc15(0x40)
    0xc19: vc19 = SLOAD vc18
    0xc1b: vc1b = GT v32d, vc19
    0xc1c: vc1c = ISZERO vc1b
    0xc1d: vc1d = ISZERO vc1c
    0xc1e: vc1e = ISZERO vc1d
    0xc1f: vc1f(0xc27) = CONST 
    0xc22: JUMPI vc1f(0xc27), vc1e

    Begin block 0xc23
    prev=[0xbda], succ=[]
    =================================
    0xc23: vc23(0x0) = CONST 
    0xc26: REVERT vc23(0x0), vc23(0x0)

    Begin block 0xc27
    prev=[0xbda], succ=[0xcae, 0xcb2]
    =================================
    0xc28: vc28(0x2) = CONST 
    0xc2a: vc2a(0x0) = CONST 
    0xc2d: vc2d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc42: vc42 = AND vc2d(0xffffffffffffffffffffffffffffffffffffffff), v303
    0xc43: vc43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc58: vc58 = AND vc43(0xffffffffffffffffffffffffffffffffffffffff), vc42
    0xc5a: MSTORE vc2a(0x0), vc58
    0xc5b: vc5b(0x20) = CONST 
    0xc5d: vc5d(0x20) = ADD vc5b(0x20), vc2a(0x0)
    0xc60: MSTORE vc5d(0x20), vc28(0x2)
    0xc61: vc61(0x20) = CONST 
    0xc63: vc63(0x40) = ADD vc61(0x20), vc5d(0x20)
    0xc64: vc64(0x0) = CONST 
    0xc66: vc66 = SHA3 vc64(0x0), vc63(0x40)
    0xc67: vc67(0x0) = CONST 
    0xc69: vc69 = CALLER 
    0xc6a: vc6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7f: vc7f = AND vc6a(0xffffffffffffffffffffffffffffffffffffffff), vc69
    0xc80: vc80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc95: vc95 = AND vc80(0xffffffffffffffffffffffffffffffffffffffff), vc7f
    0xc97: MSTORE vc67(0x0), vc95
    0xc98: vc98(0x20) = CONST 
    0xc9a: vc9a(0x20) = ADD vc98(0x20), vc67(0x0)
    0xc9d: MSTORE vc9a(0x20), vc66
    0xc9e: vc9e(0x20) = CONST 
    0xca0: vca0(0x40) = ADD vc9e(0x20), vc9a(0x20)
    0xca1: vca1(0x0) = CONST 
    0xca3: vca3 = SHA3 vca1(0x0), vca0(0x40)
    0xca4: vca4 = SLOAD vca3
    0xca6: vca6 = GT v32d, vca4
    0xca7: vca7 = ISZERO vca6
    0xca8: vca8 = ISZERO vca7
    0xca9: vca9 = ISZERO vca8
    0xcaa: vcaa(0xcb2) = CONST 
    0xcad: JUMPI vcaa(0xcb2), vca9

    Begin block 0xcae
    prev=[0xc27], succ=[]
    =================================
    0xcae: vcae(0x0) = CONST 
    0xcb1: REVERT vcae(0x0), vcae(0x0)

    Begin block 0xcb2
    prev=[0xc27], succ=[0xd03]
    =================================
    0xcb3: vcb3(0xd03) = CONST 
    0xcb7: vcb7(0x0) = CONST 
    0xcbb: vcbb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd0: vcd0 = AND vcbb(0xffffffffffffffffffffffffffffffffffffffff), v303
    0xcd1: vcd1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce6: vce6 = AND vcd1(0xffffffffffffffffffffffffffffffffffffffff), vcd0
    0xce8: MSTORE vcb7(0x0), vce6
    0xce9: vce9(0x20) = CONST 
    0xceb: vceb(0x20) = ADD vce9(0x20), vcb7(0x0)
    0xcee: MSTORE vceb(0x20), vcb7(0x0)
    0xcef: vcef(0x20) = CONST 
    0xcf1: vcf1(0x40) = ADD vcef(0x20), vceb(0x20)
    0xcf2: vcf2(0x0) = CONST 
    0xcf4: vcf4 = SHA3 vcf2(0x0), vcf1(0x40)
    0xcf5: vcf5 = SLOAD vcf4
    0xcf6: vcf6(0x1843) = CONST 
    0xcfc: vcfc(0xffffffff) = CONST 
    0xd01: vd01(0x1843) = AND vcfc(0xffffffff), vcf6(0x1843)
    0xd02: vd02_0 = CALLPRIVATE vd01(0x1843), v32d, vcf5, vcb3(0xd03)

    Begin block 0xd03
    prev=[0xcb2], succ=[0xd96]
    =================================
    0xd04: vd04(0x0) = CONST 
    0xd08: vd08(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd1d: vd1d = AND vd08(0xffffffffffffffffffffffffffffffffffffffff), v303
    0xd1e: vd1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd33: vd33 = AND vd1e(0xffffffffffffffffffffffffffffffffffffffff), vd1d
    0xd35: MSTORE vd04(0x0), vd33
    0xd36: vd36(0x20) = CONST 
    0xd38: vd38(0x20) = ADD vd36(0x20), vd04(0x0)
    0xd3b: MSTORE vd38(0x20), vd04(0x0)
    0xd3c: vd3c(0x20) = CONST 
    0xd3e: vd3e(0x40) = ADD vd3c(0x20), vd38(0x20)
    0xd3f: vd3f(0x0) = CONST 
    0xd41: vd41 = SHA3 vd3f(0x0), vd3e(0x40)
    0xd44: SSTORE vd41, vd02_0
    0xd46: vd46(0xd96) = CONST 
    0xd4a: vd4a(0x0) = CONST 
    0xd4e: vd4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd63: vd63 = AND vd4e(0xffffffffffffffffffffffffffffffffffffffff), v323
    0xd64: vd64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd79: vd79 = AND vd64(0xffffffffffffffffffffffffffffffffffffffff), vd63
    0xd7b: MSTORE vd4a(0x0), vd79
    0xd7c: vd7c(0x20) = CONST 
    0xd7e: vd7e(0x20) = ADD vd7c(0x20), vd4a(0x0)
    0xd81: MSTORE vd7e(0x20), vd4a(0x0)
    0xd82: vd82(0x20) = CONST 
    0xd84: vd84(0x40) = ADD vd82(0x20), vd7e(0x20)
    0xd85: vd85(0x0) = CONST 
    0xd87: vd87 = SHA3 vd85(0x0), vd84(0x40)
    0xd88: vd88 = SLOAD vd87
    0xd89: vd89(0x185c) = CONST 
    0xd8f: vd8f(0xffffffff) = CONST 
    0xd94: vd94(0x185c) = AND vd8f(0xffffffff), vd89(0x185c)
    0xd95: vd95_0 = CALLPRIVATE vd94(0x185c), v32d, vd88, vd46(0xd96)

    Begin block 0xd96
    prev=[0xd03], succ=[0xe67]
    =================================
    0xd97: vd97(0x0) = CONST 
    0xd9b: vd9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb0: vdb0 = AND vd9b(0xffffffffffffffffffffffffffffffffffffffff), v323
    0xdb1: vdb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc6: vdc6 = AND vdb1(0xffffffffffffffffffffffffffffffffffffffff), vdb0
    0xdc8: MSTORE vd97(0x0), vdc6
    0xdc9: vdc9(0x20) = CONST 
    0xdcb: vdcb(0x20) = ADD vdc9(0x20), vd97(0x0)
    0xdce: MSTORE vdcb(0x20), vd97(0x0)
    0xdcf: vdcf(0x20) = CONST 
    0xdd1: vdd1(0x40) = ADD vdcf(0x20), vdcb(0x20)
    0xdd2: vdd2(0x0) = CONST 
    0xdd4: vdd4 = SHA3 vdd2(0x0), vdd1(0x40)
    0xdd7: SSTORE vdd4, vd95_0
    0xdd9: vdd9(0xe67) = CONST 
    0xddd: vddd(0x2) = CONST 
    0xddf: vddf(0x0) = CONST 
    0xde2: vde2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf7: vdf7 = AND vde2(0xffffffffffffffffffffffffffffffffffffffff), v303
    0xdf8: vdf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0d: ve0d = AND vdf8(0xffffffffffffffffffffffffffffffffffffffff), vdf7
    0xe0f: MSTORE vddf(0x0), ve0d
    0xe10: ve10(0x20) = CONST 
    0xe12: ve12(0x20) = ADD ve10(0x20), vddf(0x0)
    0xe15: MSTORE ve12(0x20), vddd(0x2)
    0xe16: ve16(0x20) = CONST 
    0xe18: ve18(0x40) = ADD ve16(0x20), ve12(0x20)
    0xe19: ve19(0x0) = CONST 
    0xe1b: ve1b = SHA3 ve19(0x0), ve18(0x40)
    0xe1c: ve1c(0x0) = CONST 
    0xe1e: ve1e = CALLER 
    0xe1f: ve1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe34: ve34 = AND ve1f(0xffffffffffffffffffffffffffffffffffffffff), ve1e
    0xe35: ve35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4a: ve4a = AND ve35(0xffffffffffffffffffffffffffffffffffffffff), ve34
    0xe4c: MSTORE ve1c(0x0), ve4a
    0xe4d: ve4d(0x20) = CONST 
    0xe4f: ve4f(0x20) = ADD ve4d(0x20), ve1c(0x0)
    0xe52: MSTORE ve4f(0x20), ve1b
    0xe53: ve53(0x20) = CONST 
    0xe55: ve55(0x40) = ADD ve53(0x20), ve4f(0x20)
    0xe56: ve56(0x0) = CONST 
    0xe58: ve58 = SHA3 ve56(0x0), ve55(0x40)
    0xe59: ve59 = SLOAD ve58
    0xe5a: ve5a(0x1843) = CONST 
    0xe60: ve60(0xffffffff) = CONST 
    0xe65: ve65(0x1843) = AND ve60(0xffffffff), ve5a(0x1843)
    0xe66: ve66_0 = CALLPRIVATE ve65(0x1843), v32d, ve59, vdd9(0xe67)

    Begin block 0xe67
    prev=[0xd96], succ=[0x33d]
    =================================
    0xe68: ve68(0x2) = CONST 
    0xe6a: ve6a(0x0) = CONST 
    0xe6d: ve6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe82: ve82 = AND ve6d(0xffffffffffffffffffffffffffffffffffffffff), v303
    0xe83: ve83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe98: ve98 = AND ve83(0xffffffffffffffffffffffffffffffffffffffff), ve82
    0xe9a: MSTORE ve6a(0x0), ve98
    0xe9b: ve9b(0x20) = CONST 
    0xe9d: ve9d(0x20) = ADD ve9b(0x20), ve6a(0x0)
    0xea0: MSTORE ve9d(0x20), ve68(0x2)
    0xea1: vea1(0x20) = CONST 
    0xea3: vea3(0x40) = ADD vea1(0x20), ve9d(0x20)
    0xea4: vea4(0x0) = CONST 
    0xea6: vea6 = SHA3 vea4(0x0), vea3(0x40)
    0xea7: vea7(0x0) = CONST 
    0xea9: vea9 = CALLER 
    0xeaa: veaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xebf: vebf = AND veaa(0xffffffffffffffffffffffffffffffffffffffff), vea9
    0xec0: vec0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed5: ved5 = AND vec0(0xffffffffffffffffffffffffffffffffffffffff), vebf
    0xed7: MSTORE vea7(0x0), ved5
    0xed8: ved8(0x20) = CONST 
    0xeda: veda(0x20) = ADD ved8(0x20), vea7(0x0)
    0xedd: MSTORE veda(0x20), vea6
    0xede: vede(0x20) = CONST 
    0xee0: vee0(0x40) = ADD vede(0x20), veda(0x20)
    0xee1: vee1(0x0) = CONST 
    0xee3: vee3 = SHA3 vee1(0x0), vee0(0x40)
    0xee6: SSTORE vee3, ve66_0
    0xee9: vee9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefe: vefe = AND vee9(0xffffffffffffffffffffffffffffffffffffffff), v323
    0xf00: vf00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf15: vf15 = AND vf00(0xffffffffffffffffffffffffffffffffffffffff), v303
    0xf16: vf16(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xf38: vf38(0x40) = CONST 
    0xf3a: vf3a = MLOAD vf38(0x40)
    0xf3e: MSTORE vf3a, v32d
    0xf3f: vf3f(0x20) = CONST 
    0xf41: vf41 = ADD vf3f(0x20), vf3a
    0xf45: vf45(0x40) = CONST 
    0xf47: vf47 = MLOAD vf45(0x40)
    0xf4a: vf4a = SUB vf41, vf47
    0xf4c: LOG3 vf47, vf4a, vf16(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vf15, vefe
    0xf4d: vf4d(0x1) = CONST 
    0xf56: JUMP v2e0(0x33d)

    Begin block 0x33d
    prev=[0xe67], succ=[]
    =================================
    0x33e: v33e(0x40) = CONST 
    0x340: v340 = MLOAD v33e(0x40)
    0x343: v343 = ISZERO vf4d(0x1)
    0x344: v344 = ISZERO v343
    0x345: v345 = ISZERO v344
    0x346: v346 = ISZERO v345
    0x348: MSTORE v340, v346
    0x349: v349(0x20) = CONST 
    0x34b: v34b = ADD v349(0x20), v340
    0x34f: v34f(0x40) = CONST 
    0x351: v351 = MLOAD v34f(0x40)
    0x354: v354 = SUB v34b, v351
    0x356: RETURN v351, v354

}

function INITIAL_SUPPLY()() public {
    Begin block 0x357
    prev=[], succ=[0x35f, 0x363]
    =================================
    0x358: v358 = CALLVALUE 
    0x35a: v35a = ISZERO v358
    0x35b: v35b(0x363) = CONST 
    0x35e: JUMPI v35b(0x363), v35a

    Begin block 0x35f
    prev=[0x357], succ=[]
    =================================
    0x35f: v35f(0x0) = CONST 
    0x362: REVERT v35f(0x0), v35f(0x0)

    Begin block 0x363
    prev=[0x357], succ=[0xf57]
    =================================
    0x365: v365(0x36c) = CONST 
    0x368: v368(0xf57) = CONST 
    0x36b: JUMP v368(0xf57)

    Begin block 0xf57
    prev=[0x363], succ=[0x36c]
    =================================
    0xf58: vf58(0x12) = CONST 
    0xf5a: vf5a(0xff) = CONST 
    0xf5c: vf5c(0x12) = AND vf5a(0xff), vf58(0x12)
    0xf5d: vf5d(0xa) = CONST 
    0xf5f: vf5f(0xde0b6b3a7640000) = EXP vf5d(0xa), vf5c(0x12)
    0xf60: vf60(0x1dcd6500) = CONST 
    0xf65: vf65(0x19d971e4fe8401e74000000) = MUL vf60(0x1dcd6500), vf5f(0xde0b6b3a7640000)
    0xf67: JUMP v365(0x36c)

    Begin block 0x36c
    prev=[0xf57], succ=[]
    =================================
    0x36d: v36d(0x40) = CONST 
    0x36f: v36f = MLOAD v36d(0x40)
    0x373: MSTORE v36f, vf65(0x19d971e4fe8401e74000000)
    0x374: v374(0x20) = CONST 
    0x376: v376 = ADD v374(0x20), v36f
    0x37a: v37a(0x40) = CONST 
    0x37c: v37c = MLOAD v37a(0x40)
    0x37f: v37f = SUB v376, v37c
    0x381: RETURN v37c, v37f

}

function decimals()() public {
    Begin block 0x382
    prev=[], succ=[0x38a, 0x38e]
    =================================
    0x383: v383 = CALLVALUE 
    0x385: v385 = ISZERO v383
    0x386: v386(0x38e) = CONST 
    0x389: JUMPI v386(0x38e), v385

    Begin block 0x38a
    prev=[0x382], succ=[]
    =================================
    0x38a: v38a(0x0) = CONST 
    0x38d: REVERT v38a(0x0), v38a(0x0)

    Begin block 0x38e
    prev=[0x382], succ=[0xf68]
    =================================
    0x390: v390(0x397) = CONST 
    0x393: v393(0xf68) = CONST 
    0x396: JUMP v393(0xf68)

    Begin block 0xf68
    prev=[0x38e], succ=[0x397]
    =================================
    0xf69: vf69(0x12) = CONST 
    0xf6c: JUMP v390(0x397)

    Begin block 0x397
    prev=[0xf68], succ=[]
    =================================
    0x398: v398(0x40) = CONST 
    0x39a: v39a = MLOAD v398(0x40)
    0x39d: v39d(0xff) = CONST 
    0x39f: v39f = AND v39d(0xff), vf69(0x12)
    0x3a0: v3a0(0xff) = CONST 
    0x3a2: v3a2 = AND v3a0(0xff), v39f
    0x3a4: MSTORE v39a, v3a2
    0x3a5: v3a5(0x20) = CONST 
    0x3a7: v3a7 = ADD v3a5(0x20), v39a
    0x3ab: v3ab(0x40) = CONST 
    0x3ad: v3ad = MLOAD v3ab(0x40)
    0x3b0: v3b0 = SUB v3a7, v3ad
    0x3b2: RETURN v3ad, v3b0

}

function burn(uint256)() public {
    Begin block 0x3b3
    prev=[], succ=[0x3bb, 0x3bf]
    =================================
    0x3b4: v3b4 = CALLVALUE 
    0x3b6: v3b6 = ISZERO v3b4
    0x3b7: v3b7(0x3bf) = CONST 
    0x3ba: JUMPI v3b7(0x3bf), v3b6

    Begin block 0x3bb
    prev=[0x3b3], succ=[]
    =================================
    0x3bb: v3bb(0x0) = CONST 
    0x3be: REVERT v3bb(0x0), v3bb(0x0)

    Begin block 0x3bf
    prev=[0x3b3], succ=[0x3de]
    =================================
    0x3c1: v3c1(0x3de) = CONST 
    0x3c4: v3c4(0x4) = CONST 
    0x3c7: v3c7 = CALLDATASIZE 
    0x3c8: v3c8 = SUB v3c7, v3c4(0x4)
    0x3ca: v3ca = ADD v3c4(0x4), v3c8
    0x3ce: v3ce = CALLDATALOAD v3c4(0x4)
    0x3d0: v3d0(0x20) = CONST 
    0x3d2: v3d2(0x24) = ADD v3d0(0x20), v3c4(0x4)
    0x3da: v3da(0xf6d) = CONST 
    0x3dd: CALLPRIVATE v3da(0xf6d), v3ce, v3c1(0x3de)

    Begin block 0x3de
    prev=[0x3bf], succ=[]
    =================================
    0x3df: STOP 

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x3e0
    prev=[], succ=[0x3e8, 0x3ec]
    =================================
    0x3e1: v3e1 = CALLVALUE 
    0x3e3: v3e3 = ISZERO v3e1
    0x3e4: v3e4(0x3ec) = CONST 
    0x3e7: JUMPI v3e4(0x3ec), v3e3

    Begin block 0x3e8
    prev=[0x3e0], succ=[]
    =================================
    0x3e8: v3e8(0x0) = CONST 
    0x3eb: REVERT v3e8(0x0), v3e8(0x0)

    Begin block 0x3ec
    prev=[0x3e0], succ=[0xf7a]
    =================================
    0x3ee: v3ee(0x42b) = CONST 
    0x3f1: v3f1(0x4) = CONST 
    0x3f4: v3f4 = CALLDATASIZE 
    0x3f5: v3f5 = SUB v3f4, v3f1(0x4)
    0x3f7: v3f7 = ADD v3f1(0x4), v3f5
    0x3fb: v3fb = CALLDATALOAD v3f1(0x4)
    0x3fc: v3fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x411: v411 = AND v3fc(0xffffffffffffffffffffffffffffffffffffffff), v3fb
    0x413: v413(0x20) = CONST 
    0x415: v415(0x24) = ADD v413(0x20), v3f1(0x4)
    0x41b: v41b = CALLDATALOAD v415(0x24)
    0x41d: v41d(0x20) = CONST 
    0x41f: v41f(0x44) = ADD v41d(0x20), v415(0x24)
    0x427: v427(0xf7a) = CONST 
    0x42a: JUMP v427(0xf7a)

    Begin block 0xf7a
    prev=[0x3ec], succ=[0x1005, 0x108b]
    =================================
    0xf7b: vf7b(0x0) = CONST 
    0xf7e: vf7e(0x2) = CONST 
    0xf80: vf80(0x0) = CONST 
    0xf82: vf82 = CALLER 
    0xf83: vf83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf98: vf98 = AND vf83(0xffffffffffffffffffffffffffffffffffffffff), vf82
    0xf99: vf99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfae: vfae = AND vf99(0xffffffffffffffffffffffffffffffffffffffff), vf98
    0xfb0: MSTORE vf80(0x0), vfae
    0xfb1: vfb1(0x20) = CONST 
    0xfb3: vfb3(0x20) = ADD vfb1(0x20), vf80(0x0)
    0xfb6: MSTORE vfb3(0x20), vf7e(0x2)
    0xfb7: vfb7(0x20) = CONST 
    0xfb9: vfb9(0x40) = ADD vfb7(0x20), vfb3(0x20)
    0xfba: vfba(0x0) = CONST 
    0xfbc: vfbc = SHA3 vfba(0x0), vfb9(0x40)
    0xfbd: vfbd(0x0) = CONST 
    0xfc0: vfc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd5: vfd5 = AND vfc0(0xffffffffffffffffffffffffffffffffffffffff), v411
    0xfd6: vfd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfeb: vfeb = AND vfd6(0xffffffffffffffffffffffffffffffffffffffff), vfd5
    0xfed: MSTORE vfbd(0x0), vfeb
    0xfee: vfee(0x20) = CONST 
    0xff0: vff0(0x20) = ADD vfee(0x20), vfbd(0x0)
    0xff3: MSTORE vff0(0x20), vfbc
    0xff4: vff4(0x20) = CONST 
    0xff6: vff6(0x40) = ADD vff4(0x20), vff0(0x20)
    0xff7: vff7(0x0) = CONST 
    0xff9: vff9 = SHA3 vff7(0x0), vff6(0x40)
    0xffa: vffa = SLOAD vff9
    0xfff: vfff = GT v41b, vffa
    0x1000: v1000 = ISZERO vfff
    0x1001: v1001(0x108b) = CONST 
    0x1004: JUMPI v1001(0x108b), v1000

    Begin block 0x1005
    prev=[0xf7a], succ=[0x111f]
    =================================
    0x1005: v1005(0x0) = CONST 
    0x1007: v1007(0x2) = CONST 
    0x1009: v1009(0x0) = CONST 
    0x100b: v100b = CALLER 
    0x100c: v100c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1021: v1021 = AND v100c(0xffffffffffffffffffffffffffffffffffffffff), v100b
    0x1022: v1022(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1037: v1037 = AND v1022(0xffffffffffffffffffffffffffffffffffffffff), v1021
    0x1039: MSTORE v1009(0x0), v1037
    0x103a: v103a(0x20) = CONST 
    0x103c: v103c(0x20) = ADD v103a(0x20), v1009(0x0)
    0x103f: MSTORE v103c(0x20), v1007(0x2)
    0x1040: v1040(0x20) = CONST 
    0x1042: v1042(0x40) = ADD v1040(0x20), v103c(0x20)
    0x1043: v1043(0x0) = CONST 
    0x1045: v1045 = SHA3 v1043(0x0), v1042(0x40)
    0x1046: v1046(0x0) = CONST 
    0x1049: v1049(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x105e: v105e = AND v1049(0xffffffffffffffffffffffffffffffffffffffff), v411
    0x105f: v105f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1074: v1074 = AND v105f(0xffffffffffffffffffffffffffffffffffffffff), v105e
    0x1076: MSTORE v1046(0x0), v1074
    0x1077: v1077(0x20) = CONST 
    0x1079: v1079(0x20) = ADD v1077(0x20), v1046(0x0)
    0x107c: MSTORE v1079(0x20), v1045
    0x107d: v107d(0x20) = CONST 
    0x107f: v107f(0x40) = ADD v107d(0x20), v1079(0x20)
    0x1080: v1080(0x0) = CONST 
    0x1082: v1082 = SHA3 v1080(0x0), v107f(0x40)
    0x1085: SSTORE v1082, v1005(0x0)
    0x1087: v1087(0x111f) = CONST 
    0x108a: JUMP v1087(0x111f)

    Begin block 0x111f
    prev=[0x1005, 0x109e], succ=[0x42b]
    =================================
    0x1121: v1121(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1136: v1136 = AND v1121(0xffffffffffffffffffffffffffffffffffffffff), v411
    0x1137: v1137 = CALLER 
    0x1138: v1138(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114d: v114d = AND v1138(0xffffffffffffffffffffffffffffffffffffffff), v1137
    0x114e: v114e(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x116f: v116f(0x2) = CONST 
    0x1171: v1171(0x0) = CONST 
    0x1173: v1173 = CALLER 
    0x1174: v1174(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1189: v1189 = AND v1174(0xffffffffffffffffffffffffffffffffffffffff), v1173
    0x118a: v118a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x119f: v119f = AND v118a(0xffffffffffffffffffffffffffffffffffffffff), v1189
    0x11a1: MSTORE v1171(0x0), v119f
    0x11a2: v11a2(0x20) = CONST 
    0x11a4: v11a4(0x20) = ADD v11a2(0x20), v1171(0x0)
    0x11a7: MSTORE v11a4(0x20), v116f(0x2)
    0x11a8: v11a8(0x20) = CONST 
    0x11aa: v11aa(0x40) = ADD v11a8(0x20), v11a4(0x20)
    0x11ab: v11ab(0x0) = CONST 
    0x11ad: v11ad = SHA3 v11ab(0x0), v11aa(0x40)
    0x11ae: v11ae(0x0) = CONST 
    0x11b1: v11b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c6: v11c6 = AND v11b1(0xffffffffffffffffffffffffffffffffffffffff), v411
    0x11c7: v11c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11dc: v11dc = AND v11c7(0xffffffffffffffffffffffffffffffffffffffff), v11c6
    0x11de: MSTORE v11ae(0x0), v11dc
    0x11df: v11df(0x20) = CONST 
    0x11e1: v11e1(0x20) = ADD v11df(0x20), v11ae(0x0)
    0x11e4: MSTORE v11e1(0x20), v11ad
    0x11e5: v11e5(0x20) = CONST 
    0x11e7: v11e7(0x40) = ADD v11e5(0x20), v11e1(0x20)
    0x11e8: v11e8(0x0) = CONST 
    0x11ea: v11ea = SHA3 v11e8(0x0), v11e7(0x40)
    0x11eb: v11eb = SLOAD v11ea
    0x11ec: v11ec(0x40) = CONST 
    0x11ee: v11ee = MLOAD v11ec(0x40)
    0x11f2: MSTORE v11ee, v11eb
    0x11f3: v11f3(0x20) = CONST 
    0x11f5: v11f5 = ADD v11f3(0x20), v11ee
    0x11f9: v11f9(0x40) = CONST 
    0x11fb: v11fb = MLOAD v11f9(0x40)
    0x11fe: v11fe = SUB v11f5, v11fb
    0x1200: LOG3 v11fb, v11fe, v114e(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v114d, v1136
    0x1201: v1201(0x1) = CONST 
    0x120a: JUMP v3ee(0x42b)

    Begin block 0x42b
    prev=[0x111f], succ=[]
    =================================
    0x42c: v42c(0x40) = CONST 
    0x42e: v42e = MLOAD v42c(0x40)
    0x431: v431 = ISZERO v1201(0x1)
    0x432: v432 = ISZERO v431
    0x433: v433 = ISZERO v432
    0x434: v434 = ISZERO v433
    0x436: MSTORE v42e, v434
    0x437: v437(0x20) = CONST 
    0x439: v439 = ADD v437(0x20), v42e
    0x43d: v43d(0x40) = CONST 
    0x43f: v43f = MLOAD v43d(0x40)
    0x442: v442 = SUB v439, v43f
    0x444: RETURN v43f, v442

    Begin block 0x108b
    prev=[0xf7a], succ=[0x109e]
    =================================
    0x108c: v108c(0x109e) = CONST 
    0x1091: v1091(0x1843) = CONST 
    0x1097: v1097(0xffffffff) = CONST 
    0x109c: v109c(0x1843) = AND v1097(0xffffffff), v1091(0x1843)
    0x109d: v109d_0 = CALLPRIVATE v109c(0x1843), v41b, vffa, v108c(0x109e)

    Begin block 0x109e
    prev=[0x108b], succ=[0x111f]
    =================================
    0x109f: v109f(0x2) = CONST 
    0x10a1: v10a1(0x0) = CONST 
    0x10a3: v10a3 = CALLER 
    0x10a4: v10a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b9: v10b9 = AND v10a4(0xffffffffffffffffffffffffffffffffffffffff), v10a3
    0x10ba: v10ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10cf: v10cf = AND v10ba(0xffffffffffffffffffffffffffffffffffffffff), v10b9
    0x10d1: MSTORE v10a1(0x0), v10cf
    0x10d2: v10d2(0x20) = CONST 
    0x10d4: v10d4(0x20) = ADD v10d2(0x20), v10a1(0x0)
    0x10d7: MSTORE v10d4(0x20), v109f(0x2)
    0x10d8: v10d8(0x20) = CONST 
    0x10da: v10da(0x40) = ADD v10d8(0x20), v10d4(0x20)
    0x10db: v10db(0x0) = CONST 
    0x10dd: v10dd = SHA3 v10db(0x0), v10da(0x40)
    0x10de: v10de(0x0) = CONST 
    0x10e1: v10e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f6: v10f6 = AND v10e1(0xffffffffffffffffffffffffffffffffffffffff), v411
    0x10f7: v10f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x110c: v110c = AND v10f7(0xffffffffffffffffffffffffffffffffffffffff), v10f6
    0x110e: MSTORE v10de(0x0), v110c
    0x110f: v110f(0x20) = CONST 
    0x1111: v1111(0x20) = ADD v110f(0x20), v10de(0x0)
    0x1114: MSTORE v1111(0x20), v10dd
    0x1115: v1115(0x20) = CONST 
    0x1117: v1117(0x40) = ADD v1115(0x20), v1111(0x20)
    0x1118: v1118(0x0) = CONST 
    0x111a: v111a = SHA3 v1118(0x0), v1117(0x40)
    0x111d: SSTORE v111a, v109d_0
    0x7acc: v7acc(0x111f) = CONST 
    0x7aec: JUMP v7acc(0x111f)

}

function balanceOf(address)() public {
    Begin block 0x445
    prev=[], succ=[0x44d, 0x451]
    =================================
    0x446: v446 = CALLVALUE 
    0x448: v448 = ISZERO v446
    0x449: v449(0x451) = CONST 
    0x44c: JUMPI v449(0x451), v448

    Begin block 0x44d
    prev=[0x445], succ=[]
    =================================
    0x44d: v44d(0x0) = CONST 
    0x450: REVERT v44d(0x0), v44d(0x0)

    Begin block 0x451
    prev=[0x445], succ=[0x120b]
    =================================
    0x453: v453(0x486) = CONST 
    0x456: v456(0x4) = CONST 
    0x459: v459 = CALLDATASIZE 
    0x45a: v45a = SUB v459, v456(0x4)
    0x45c: v45c = ADD v456(0x4), v45a
    0x460: v460 = CALLDATALOAD v456(0x4)
    0x461: v461(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x476: v476 = AND v461(0xffffffffffffffffffffffffffffffffffffffff), v460
    0x478: v478(0x20) = CONST 
    0x47a: v47a(0x24) = ADD v478(0x20), v456(0x4)
    0x482: v482(0x120b) = CONST 
    0x485: JUMP v482(0x120b)

    Begin block 0x120b
    prev=[0x451], succ=[0x486]
    =================================
    0x120c: v120c(0x0) = CONST 
    0x120f: v120f(0x0) = CONST 
    0x1212: v1212(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1227: v1227 = AND v1212(0xffffffffffffffffffffffffffffffffffffffff), v476
    0x1228: v1228(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123d: v123d = AND v1228(0xffffffffffffffffffffffffffffffffffffffff), v1227
    0x123f: MSTORE v120f(0x0), v123d
    0x1240: v1240(0x20) = CONST 
    0x1242: v1242(0x20) = ADD v1240(0x20), v120f(0x0)
    0x1245: MSTORE v1242(0x20), v120c(0x0)
    0x1246: v1246(0x20) = CONST 
    0x1248: v1248(0x40) = ADD v1246(0x20), v1242(0x20)
    0x1249: v1249(0x0) = CONST 
    0x124b: v124b = SHA3 v1249(0x0), v1248(0x40)
    0x124c: v124c = SLOAD v124b
    0x1252: JUMP v453(0x486)

    Begin block 0x486
    prev=[0x120b], succ=[]
    =================================
    0x487: v487(0x40) = CONST 
    0x489: v489 = MLOAD v487(0x40)
    0x48d: MSTORE v489, v124c
    0x48e: v48e(0x20) = CONST 
    0x490: v490 = ADD v48e(0x20), v489
    0x494: v494(0x40) = CONST 
    0x496: v496 = MLOAD v494(0x40)
    0x499: v499 = SUB v490, v496
    0x49b: RETURN v496, v499

}

function owner()() public {
    Begin block 0x49c
    prev=[], succ=[0x4a4, 0x4a8]
    =================================
    0x49d: v49d = CALLVALUE 
    0x49f: v49f = ISZERO v49d
    0x4a0: v4a0(0x4a8) = CONST 
    0x4a3: JUMPI v4a0(0x4a8), v49f

    Begin block 0x4a4
    prev=[0x49c], succ=[]
    =================================
    0x4a4: v4a4(0x0) = CONST 
    0x4a7: REVERT v4a4(0x0), v4a4(0x0)

    Begin block 0x4a8
    prev=[0x49c], succ=[0x1253]
    =================================
    0x4aa: v4aa(0x4b1) = CONST 
    0x4ad: v4ad(0x1253) = CONST 
    0x4b0: JUMP v4ad(0x1253)

    Begin block 0x1253
    prev=[0x4a8], succ=[0x4b1]
    =================================
    0x1254: v1254(0x3) = CONST 
    0x1256: v1256(0x0) = CONST 
    0x1259: v1259 = SLOAD v1254(0x3)
    0x125b: v125b(0x100) = CONST 
    0x125e: v125e(0x1) = EXP v125b(0x100), v1256(0x0)
    0x1260: v1260 = DIV v1259, v125e(0x1)
    0x1261: v1261(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1276: v1276 = AND v1261(0xffffffffffffffffffffffffffffffffffffffff), v1260
    0x1278: JUMP v4aa(0x4b1)

    Begin block 0x4b1
    prev=[0x1253], succ=[]
    =================================
    0x4b2: v4b2(0x40) = CONST 
    0x4b4: v4b4 = MLOAD v4b2(0x40)
    0x4b7: v4b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4cc: v4cc = AND v4b7(0xffffffffffffffffffffffffffffffffffffffff), v1276
    0x4cd: v4cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e2: v4e2 = AND v4cd(0xffffffffffffffffffffffffffffffffffffffff), v4cc
    0x4e4: MSTORE v4b4, v4e2
    0x4e5: v4e5(0x20) = CONST 
    0x4e7: v4e7 = ADD v4e5(0x20), v4b4
    0x4eb: v4eb(0x40) = CONST 
    0x4ed: v4ed = MLOAD v4eb(0x40)
    0x4f0: v4f0 = SUB v4e7, v4ed
    0x4f2: RETURN v4ed, v4f0

}

function symbol()() public {
    Begin block 0x4f3
    prev=[], succ=[0x4fb, 0x4ff]
    =================================
    0x4f4: v4f4 = CALLVALUE 
    0x4f6: v4f6 = ISZERO v4f4
    0x4f7: v4f7(0x4ff) = CONST 
    0x4fa: JUMPI v4f7(0x4ff), v4f6

    Begin block 0x4fb
    prev=[0x4f3], succ=[]
    =================================
    0x4fb: v4fb(0x0) = CONST 
    0x4fe: REVERT v4fb(0x0), v4fb(0x0)

    Begin block 0x4ff
    prev=[0x4f3], succ=[0x1279]
    =================================
    0x501: v501(0x508) = CONST 
    0x504: v504(0x1279) = CONST 
    0x507: JUMP v504(0x1279)

    Begin block 0x1279
    prev=[0x4ff], succ=[0x508]
    =================================
    0x127a: v127a(0x40) = CONST 
    0x127d: v127d = MLOAD v127a(0x40)
    0x1280: v1280 = ADD v127d, v127a(0x40)
    0x1281: v1281(0x40) = CONST 
    0x1283: MSTORE v1281(0x40), v1280
    0x1285: v1285(0x4) = CONST 
    0x1288: MSTORE v127d, v1285(0x4)
    0x1289: v1289(0x20) = CONST 
    0x128b: v128b = ADD v1289(0x20), v127d
    0x128c: v128c(0x4f4d544d00000000000000000000000000000000000000000000000000000000) = CONST 
    0x12ae: MSTORE v128b, v128c(0x4f4d544d00000000000000000000000000000000000000000000000000000000)
    0x12b1: JUMP v501(0x508)

    Begin block 0x508
    prev=[0x1279], succ=[0x52d]
    =================================
    0x509: v509(0x40) = CONST 
    0x50b: v50b = MLOAD v509(0x40)
    0x50e: v50e(0x20) = CONST 
    0x510: v510 = ADD v50e(0x20), v50b
    0x513: v513 = SUB v510, v50b
    0x515: MSTORE v50b, v513
    0x519: v519 = MLOAD v127d
    0x51b: MSTORE v510, v519
    0x51c: v51c(0x20) = CONST 
    0x51e: v51e = ADD v51c(0x20), v510
    0x522: v522 = MLOAD v127d
    0x524: v524(0x20) = CONST 
    0x526: v526 = ADD v524(0x20), v127d
    0x52b: v52b(0x0) = CONST 
    0x52cc: v52cc(0x52d) = CONST 
    0x52ec: JUMP v52cc(0x52d)

    Begin block 0x52d
    prev=[0x508, 0x536], succ=[0x536, 0x548]
    =================================
    0x52d_0x0: v52d_0 = PHI v52b(0x0), v541
    0x530: v530 = LT v52d_0, v522
    0x531: v531 = ISZERO v530
    0x532: v532(0x548) = CONST 
    0x535: JUMPI v532(0x548), v531

    Begin block 0x536
    prev=[0x52d], succ=[0x52d]
    =================================
    0x536_0x0: v536_0 = PHI v52b(0x0), v541
    0x538: v538 = ADD v526, v536_0
    0x539: v539 = MLOAD v538
    0x53c: v53c = ADD v51e, v536_0
    0x53d: MSTORE v53c, v539
    0x53e: v53e(0x20) = CONST 
    0x541: v541 = ADD v536_0, v53e(0x20)
    0x544: v544(0x52d) = CONST 
    0x547: JUMP v544(0x52d)

    Begin block 0x548
    prev=[0x52d], succ=[0x55c, 0x575]
    =================================
    0x551: v551 = ADD v522, v51e
    0x553: v553(0x1f) = CONST 
    0x555: v555 = AND v553(0x1f), v522
    0x557: v557 = ISZERO v555
    0x558: v558(0x575) = CONST 
    0x55b: JUMPI v558(0x575), v557

    Begin block 0x55c
    prev=[0x548], succ=[0x575]
    =================================
    0x55e: v55e = SUB v551, v555
    0x560: v560 = MLOAD v55e
    0x561: v561(0x1) = CONST 
    0x564: v564(0x20) = CONST 
    0x566: v566 = SUB v564(0x20), v555
    0x567: v567(0x100) = CONST 
    0x56a: v56a = EXP v567(0x100), v566
    0x56b: v56b = SUB v56a, v561(0x1)
    0x56c: v56c = NOT v56b
    0x56d: v56d = AND v56c, v560
    0x56f: MSTORE v55e, v56d
    0x570: v570(0x20) = CONST 
    0x572: v572 = ADD v570(0x20), v55e
    0x5ccc: v5ccc(0x575) = CONST 
    0x5cec: JUMP v5ccc(0x575)

    Begin block 0x575
    prev=[0x548, 0x55c], succ=[]
    =================================
    0x575_0x1: v575_1 = PHI v551, v572
    0x57b: v57b(0x40) = CONST 
    0x57d: v57d = MLOAD v57b(0x40)
    0x580: v580 = SUB v575_1, v57d
    0x582: RETURN v57d, v580

}

function FREE_SUPPLY()() public {
    Begin block 0x583
    prev=[], succ=[0x58b, 0x58f]
    =================================
    0x584: v584 = CALLVALUE 
    0x586: v586 = ISZERO v584
    0x587: v587(0x58f) = CONST 
    0x58a: JUMPI v587(0x58f), v586

    Begin block 0x58b
    prev=[0x583], succ=[]
    =================================
    0x58b: v58b(0x0) = CONST 
    0x58e: REVERT v58b(0x0), v58b(0x0)

    Begin block 0x58f
    prev=[0x583], succ=[0x12b2]
    =================================
    0x591: v591(0x598) = CONST 
    0x594: v594(0x12b2) = CONST 
    0x597: JUMP v594(0x12b2)

    Begin block 0x12b2
    prev=[0x58f], succ=[0x598]
    =================================
    0x12b3: v12b3(0x12) = CONST 
    0x12b5: v12b5(0xff) = CONST 
    0x12b7: v12b7(0x12) = AND v12b5(0xff), v12b3(0x12)
    0x12b8: v12b8(0xa) = CONST 
    0x12ba: v12ba(0xde0b6b3a7640000) = EXP v12b8(0xa), v12b7(0x12)
    0x12bb: v12bb(0x14dc9380) = CONST 
    0x12c0: v12c0(0x121836204bc2ce21e000000) = MUL v12bb(0x14dc9380), v12ba(0xde0b6b3a7640000)
    0x12c2: JUMP v591(0x598)

    Begin block 0x598
    prev=[0x12b2], succ=[]
    =================================
    0x599: v599(0x40) = CONST 
    0x59b: v59b = MLOAD v599(0x40)
    0x59f: MSTORE v59b, v12c0(0x121836204bc2ce21e000000)
    0x5a0: v5a0(0x20) = CONST 
    0x5a2: v5a2 = ADD v5a0(0x20), v59b
    0x5a6: v5a6(0x40) = CONST 
    0x5a8: v5a8 = MLOAD v5a6(0x40)
    0x5ab: v5ab = SUB v5a2, v5a8
    0x5ad: RETURN v5a8, v5ab

}

function transfer(address,uint256)() public {
    Begin block 0x5ae
    prev=[], succ=[0x5b6, 0x5ba]
    =================================
    0x5af: v5af = CALLVALUE 
    0x5b1: v5b1 = ISZERO v5af
    0x5b2: v5b2(0x5ba) = CONST 
    0x5b5: JUMPI v5b2(0x5ba), v5b1

    Begin block 0x5b6
    prev=[0x5ae], succ=[]
    =================================
    0x5b6: v5b6(0x0) = CONST 
    0x5b9: REVERT v5b6(0x0), v5b6(0x0)

    Begin block 0x5ba
    prev=[0x5ae], succ=[0x12c3]
    =================================
    0x5bc: v5bc(0x5f9) = CONST 
    0x5bf: v5bf(0x4) = CONST 
    0x5c2: v5c2 = CALLDATASIZE 
    0x5c3: v5c3 = SUB v5c2, v5bf(0x4)
    0x5c5: v5c5 = ADD v5bf(0x4), v5c3
    0x5c9: v5c9 = CALLDATALOAD v5bf(0x4)
    0x5ca: v5ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5df: v5df = AND v5ca(0xffffffffffffffffffffffffffffffffffffffff), v5c9
    0x5e1: v5e1(0x20) = CONST 
    0x5e3: v5e3(0x24) = ADD v5e1(0x20), v5bf(0x4)
    0x5e9: v5e9 = CALLDATALOAD v5e3(0x24)
    0x5eb: v5eb(0x20) = CONST 
    0x5ed: v5ed(0x44) = ADD v5eb(0x20), v5e3(0x24)
    0x5f5: v5f5(0x12c3) = CONST 
    0x5f8: JUMP v5f5(0x12c3)

    Begin block 0x12c3
    prev=[0x5ba], succ=[0x12fc, 0x1300]
    =================================
    0x12c4: v12c4(0x0) = CONST 
    0x12c7: v12c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12dc: v12dc(0x0) = AND v12c7(0xffffffffffffffffffffffffffffffffffffffff), v12c4(0x0)
    0x12de: v12de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f3: v12f3 = AND v12de(0xffffffffffffffffffffffffffffffffffffffff), v5df
    0x12f4: v12f4 = EQ v12f3, v12dc(0x0)
    0x12f5: v12f5 = ISZERO v12f4
    0x12f6: v12f6 = ISZERO v12f5
    0x12f7: v12f7 = ISZERO v12f6
    0x12f8: v12f8(0x1300) = CONST 
    0x12fb: JUMPI v12f8(0x1300), v12f7

    Begin block 0x12fc
    prev=[0x12c3], succ=[]
    =================================
    0x12fc: v12fc(0x0) = CONST 
    0x12ff: REVERT v12fc(0x0), v12fc(0x0)

    Begin block 0x1300
    prev=[0x12c3], succ=[0x1349, 0x134d]
    =================================
    0x1301: v1301(0x0) = CONST 
    0x1304: v1304 = CALLER 
    0x1305: v1305(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131a: v131a = AND v1305(0xffffffffffffffffffffffffffffffffffffffff), v1304
    0x131b: v131b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1330: v1330 = AND v131b(0xffffffffffffffffffffffffffffffffffffffff), v131a
    0x1332: MSTORE v1301(0x0), v1330
    0x1333: v1333(0x20) = CONST 
    0x1335: v1335(0x20) = ADD v1333(0x20), v1301(0x0)
    0x1338: MSTORE v1335(0x20), v1301(0x0)
    0x1339: v1339(0x20) = CONST 
    0x133b: v133b(0x40) = ADD v1339(0x20), v1335(0x20)
    0x133c: v133c(0x0) = CONST 
    0x133e: v133e = SHA3 v133c(0x0), v133b(0x40)
    0x133f: v133f = SLOAD v133e
    0x1341: v1341 = GT v5e9, v133f
    0x1342: v1342 = ISZERO v1341
    0x1343: v1343 = ISZERO v1342
    0x1344: v1344 = ISZERO v1343
    0x1345: v1345(0x134d) = CONST 
    0x1348: JUMPI v1345(0x134d), v1344

    Begin block 0x1349
    prev=[0x1300], succ=[]
    =================================
    0x1349: v1349(0x0) = CONST 
    0x134c: REVERT v1349(0x0), v1349(0x0)

    Begin block 0x134d
    prev=[0x1300], succ=[0x139e]
    =================================
    0x134e: v134e(0x139e) = CONST 
    0x1352: v1352(0x0) = CONST 
    0x1355: v1355 = CALLER 
    0x1356: v1356(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x136b: v136b = AND v1356(0xffffffffffffffffffffffffffffffffffffffff), v1355
    0x136c: v136c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1381: v1381 = AND v136c(0xffffffffffffffffffffffffffffffffffffffff), v136b
    0x1383: MSTORE v1352(0x0), v1381
    0x1384: v1384(0x20) = CONST 
    0x1386: v1386(0x20) = ADD v1384(0x20), v1352(0x0)
    0x1389: MSTORE v1386(0x20), v1352(0x0)
    0x138a: v138a(0x20) = CONST 
    0x138c: v138c(0x40) = ADD v138a(0x20), v1386(0x20)
    0x138d: v138d(0x0) = CONST 
    0x138f: v138f = SHA3 v138d(0x0), v138c(0x40)
    0x1390: v1390 = SLOAD v138f
    0x1391: v1391(0x1843) = CONST 
    0x1397: v1397(0xffffffff) = CONST 
    0x139c: v139c(0x1843) = AND v1397(0xffffffff), v1391(0x1843)
    0x139d: v139d_0 = CALLPRIVATE v139c(0x1843), v5e9, v1390, v134e(0x139e)

    Begin block 0x139e
    prev=[0x134d], succ=[0x1431]
    =================================
    0x139f: v139f(0x0) = CONST 
    0x13a2: v13a2 = CALLER 
    0x13a3: v13a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b8: v13b8 = AND v13a3(0xffffffffffffffffffffffffffffffffffffffff), v13a2
    0x13b9: v13b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ce: v13ce = AND v13b9(0xffffffffffffffffffffffffffffffffffffffff), v13b8
    0x13d0: MSTORE v139f(0x0), v13ce
    0x13d1: v13d1(0x20) = CONST 
    0x13d3: v13d3(0x20) = ADD v13d1(0x20), v139f(0x0)
    0x13d6: MSTORE v13d3(0x20), v139f(0x0)
    0x13d7: v13d7(0x20) = CONST 
    0x13d9: v13d9(0x40) = ADD v13d7(0x20), v13d3(0x20)
    0x13da: v13da(0x0) = CONST 
    0x13dc: v13dc = SHA3 v13da(0x0), v13d9(0x40)
    0x13df: SSTORE v13dc, v139d_0
    0x13e1: v13e1(0x1431) = CONST 
    0x13e5: v13e5(0x0) = CONST 
    0x13e9: v13e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13fe: v13fe = AND v13e9(0xffffffffffffffffffffffffffffffffffffffff), v5df
    0x13ff: v13ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1414: v1414 = AND v13ff(0xffffffffffffffffffffffffffffffffffffffff), v13fe
    0x1416: MSTORE v13e5(0x0), v1414
    0x1417: v1417(0x20) = CONST 
    0x1419: v1419(0x20) = ADD v1417(0x20), v13e5(0x0)
    0x141c: MSTORE v1419(0x20), v13e5(0x0)
    0x141d: v141d(0x20) = CONST 
    0x141f: v141f(0x40) = ADD v141d(0x20), v1419(0x20)
    0x1420: v1420(0x0) = CONST 
    0x1422: v1422 = SHA3 v1420(0x0), v141f(0x40)
    0x1423: v1423 = SLOAD v1422
    0x1424: v1424(0x185c) = CONST 
    0x142a: v142a(0xffffffff) = CONST 
    0x142f: v142f(0x185c) = AND v142a(0xffffffff), v1424(0x185c)
    0x1430: v1430_0 = CALLPRIVATE v142f(0x185c), v5e9, v1423, v13e1(0x1431)

    Begin block 0x1431
    prev=[0x139e], succ=[0x5f9]
    =================================
    0x1432: v1432(0x0) = CONST 
    0x1436: v1436(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x144b: v144b = AND v1436(0xffffffffffffffffffffffffffffffffffffffff), v5df
    0x144c: v144c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1461: v1461 = AND v144c(0xffffffffffffffffffffffffffffffffffffffff), v144b
    0x1463: MSTORE v1432(0x0), v1461
    0x1464: v1464(0x20) = CONST 
    0x1466: v1466(0x20) = ADD v1464(0x20), v1432(0x0)
    0x1469: MSTORE v1466(0x20), v1432(0x0)
    0x146a: v146a(0x20) = CONST 
    0x146c: v146c(0x40) = ADD v146a(0x20), v1466(0x20)
    0x146d: v146d(0x0) = CONST 
    0x146f: v146f = SHA3 v146d(0x0), v146c(0x40)
    0x1472: SSTORE v146f, v1430_0
    0x1475: v1475(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x148a: v148a = AND v1475(0xffffffffffffffffffffffffffffffffffffffff), v5df
    0x148b: v148b = CALLER 
    0x148c: v148c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14a1: v14a1 = AND v148c(0xffffffffffffffffffffffffffffffffffffffff), v148b
    0x14a2: v14a2(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x14c4: v14c4(0x40) = CONST 
    0x14c6: v14c6 = MLOAD v14c4(0x40)
    0x14ca: MSTORE v14c6, v5e9
    0x14cb: v14cb(0x20) = CONST 
    0x14cd: v14cd = ADD v14cb(0x20), v14c6
    0x14d1: v14d1(0x40) = CONST 
    0x14d3: v14d3 = MLOAD v14d1(0x40)
    0x14d6: v14d6 = SUB v14cd, v14d3
    0x14d8: LOG3 v14d3, v14d6, v14a2(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v14a1, v148a
    0x14d9: v14d9(0x1) = CONST 
    0x14e1: JUMP v5bc(0x5f9)

    Begin block 0x5f9
    prev=[0x1431], succ=[]
    =================================
    0x5fa: v5fa(0x40) = CONST 
    0x5fc: v5fc = MLOAD v5fa(0x40)
    0x5ff: v5ff = ISZERO v14d9(0x1)
    0x600: v600 = ISZERO v5ff
    0x601: v601 = ISZERO v600
    0x602: v602 = ISZERO v601
    0x604: MSTORE v5fc, v602
    0x605: v605(0x20) = CONST 
    0x607: v607 = ADD v605(0x20), v5fc
    0x60b: v60b(0x40) = CONST 
    0x60d: v60d = MLOAD v60b(0x40)
    0x610: v610 = SUB v607, v60d
    0x612: RETURN v60d, v610

}

function increaseApproval(address,uint256)() public {
    Begin block 0x613
    prev=[], succ=[0x61b, 0x61f]
    =================================
    0x614: v614 = CALLVALUE 
    0x616: v616 = ISZERO v614
    0x617: v617(0x61f) = CONST 
    0x61a: JUMPI v617(0x61f), v616

    Begin block 0x61b
    prev=[0x613], succ=[]
    =================================
    0x61b: v61b(0x0) = CONST 
    0x61e: REVERT v61b(0x0), v61b(0x0)

    Begin block 0x61f
    prev=[0x613], succ=[0x14e2]
    =================================
    0x621: v621(0x65e) = CONST 
    0x624: v624(0x4) = CONST 
    0x627: v627 = CALLDATASIZE 
    0x628: v628 = SUB v627, v624(0x4)
    0x62a: v62a = ADD v624(0x4), v628
    0x62e: v62e = CALLDATALOAD v624(0x4)
    0x62f: v62f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x644: v644 = AND v62f(0xffffffffffffffffffffffffffffffffffffffff), v62e
    0x646: v646(0x20) = CONST 
    0x648: v648(0x24) = ADD v646(0x20), v624(0x4)
    0x64e: v64e = CALLDATALOAD v648(0x24)
    0x650: v650(0x20) = CONST 
    0x652: v652(0x44) = ADD v650(0x20), v648(0x24)
    0x65a: v65a(0x14e2) = CONST 
    0x65d: JUMP v65a(0x14e2)

    Begin block 0x14e2
    prev=[0x61f], succ=[0x1573]
    =================================
    0x14e3: v14e3(0x0) = CONST 
    0x14e5: v14e5(0x1573) = CONST 
    0x14e9: v14e9(0x2) = CONST 
    0x14eb: v14eb(0x0) = CONST 
    0x14ed: v14ed = CALLER 
    0x14ee: v14ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1503: v1503 = AND v14ee(0xffffffffffffffffffffffffffffffffffffffff), v14ed
    0x1504: v1504(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1519: v1519 = AND v1504(0xffffffffffffffffffffffffffffffffffffffff), v1503
    0x151b: MSTORE v14eb(0x0), v1519
    0x151c: v151c(0x20) = CONST 
    0x151e: v151e(0x20) = ADD v151c(0x20), v14eb(0x0)
    0x1521: MSTORE v151e(0x20), v14e9(0x2)
    0x1522: v1522(0x20) = CONST 
    0x1524: v1524(0x40) = ADD v1522(0x20), v151e(0x20)
    0x1525: v1525(0x0) = CONST 
    0x1527: v1527 = SHA3 v1525(0x0), v1524(0x40)
    0x1528: v1528(0x0) = CONST 
    0x152b: v152b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1540: v1540 = AND v152b(0xffffffffffffffffffffffffffffffffffffffff), v644
    0x1541: v1541(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1556: v1556 = AND v1541(0xffffffffffffffffffffffffffffffffffffffff), v1540
    0x1558: MSTORE v1528(0x0), v1556
    0x1559: v1559(0x20) = CONST 
    0x155b: v155b(0x20) = ADD v1559(0x20), v1528(0x0)
    0x155e: MSTORE v155b(0x20), v1527
    0x155f: v155f(0x20) = CONST 
    0x1561: v1561(0x40) = ADD v155f(0x20), v155b(0x20)
    0x1562: v1562(0x0) = CONST 
    0x1564: v1564 = SHA3 v1562(0x0), v1561(0x40)
    0x1565: v1565 = SLOAD v1564
    0x1566: v1566(0x185c) = CONST 
    0x156c: v156c(0xffffffff) = CONST 
    0x1571: v1571(0x185c) = AND v156c(0xffffffff), v1566(0x185c)
    0x1572: v1572_0 = CALLPRIVATE v1571(0x185c), v64e, v1565, v14e5(0x1573)

    Begin block 0x1573
    prev=[0x14e2], succ=[0x65e]
    =================================
    0x1574: v1574(0x2) = CONST 
    0x1576: v1576(0x0) = CONST 
    0x1578: v1578 = CALLER 
    0x1579: v1579(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x158e: v158e = AND v1579(0xffffffffffffffffffffffffffffffffffffffff), v1578
    0x158f: v158f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a4: v15a4 = AND v158f(0xffffffffffffffffffffffffffffffffffffffff), v158e
    0x15a6: MSTORE v1576(0x0), v15a4
    0x15a7: v15a7(0x20) = CONST 
    0x15a9: v15a9(0x20) = ADD v15a7(0x20), v1576(0x0)
    0x15ac: MSTORE v15a9(0x20), v1574(0x2)
    0x15ad: v15ad(0x20) = CONST 
    0x15af: v15af(0x40) = ADD v15ad(0x20), v15a9(0x20)
    0x15b0: v15b0(0x0) = CONST 
    0x15b2: v15b2 = SHA3 v15b0(0x0), v15af(0x40)
    0x15b3: v15b3(0x0) = CONST 
    0x15b6: v15b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15cb: v15cb = AND v15b6(0xffffffffffffffffffffffffffffffffffffffff), v644
    0x15cc: v15cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15e1: v15e1 = AND v15cc(0xffffffffffffffffffffffffffffffffffffffff), v15cb
    0x15e3: MSTORE v15b3(0x0), v15e1
    0x15e4: v15e4(0x20) = CONST 
    0x15e6: v15e6(0x20) = ADD v15e4(0x20), v15b3(0x0)
    0x15e9: MSTORE v15e6(0x20), v15b2
    0x15ea: v15ea(0x20) = CONST 
    0x15ec: v15ec(0x40) = ADD v15ea(0x20), v15e6(0x20)
    0x15ed: v15ed(0x0) = CONST 
    0x15ef: v15ef = SHA3 v15ed(0x0), v15ec(0x40)
    0x15f2: SSTORE v15ef, v1572_0
    0x15f5: v15f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x160a: v160a = AND v15f5(0xffffffffffffffffffffffffffffffffffffffff), v644
    0x160b: v160b = CALLER 
    0x160c: v160c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1621: v1621 = AND v160c(0xffffffffffffffffffffffffffffffffffffffff), v160b
    0x1622: v1622(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1643: v1643(0x2) = CONST 
    0x1645: v1645(0x0) = CONST 
    0x1647: v1647 = CALLER 
    0x1648: v1648(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x165d: v165d = AND v1648(0xffffffffffffffffffffffffffffffffffffffff), v1647
    0x165e: v165e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1673: v1673 = AND v165e(0xffffffffffffffffffffffffffffffffffffffff), v165d
    0x1675: MSTORE v1645(0x0), v1673
    0x1676: v1676(0x20) = CONST 
    0x1678: v1678(0x20) = ADD v1676(0x20), v1645(0x0)
    0x167b: MSTORE v1678(0x20), v1643(0x2)
    0x167c: v167c(0x20) = CONST 
    0x167e: v167e(0x40) = ADD v167c(0x20), v1678(0x20)
    0x167f: v167f(0x0) = CONST 
    0x1681: v1681 = SHA3 v167f(0x0), v167e(0x40)
    0x1682: v1682(0x0) = CONST 
    0x1685: v1685(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x169a: v169a = AND v1685(0xffffffffffffffffffffffffffffffffffffffff), v644
    0x169b: v169b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16b0: v16b0 = AND v169b(0xffffffffffffffffffffffffffffffffffffffff), v169a
    0x16b2: MSTORE v1682(0x0), v16b0
    0x16b3: v16b3(0x20) = CONST 
    0x16b5: v16b5(0x20) = ADD v16b3(0x20), v1682(0x0)
    0x16b8: MSTORE v16b5(0x20), v1681
    0x16b9: v16b9(0x20) = CONST 
    0x16bb: v16bb(0x40) = ADD v16b9(0x20), v16b5(0x20)
    0x16bc: v16bc(0x0) = CONST 
    0x16be: v16be = SHA3 v16bc(0x0), v16bb(0x40)
    0x16bf: v16bf = SLOAD v16be
    0x16c0: v16c0(0x40) = CONST 
    0x16c2: v16c2 = MLOAD v16c0(0x40)
    0x16c6: MSTORE v16c2, v16bf
    0x16c7: v16c7(0x20) = CONST 
    0x16c9: v16c9 = ADD v16c7(0x20), v16c2
    0x16cd: v16cd(0x40) = CONST 
    0x16cf: v16cf = MLOAD v16cd(0x40)
    0x16d2: v16d2 = SUB v16c9, v16cf
    0x16d4: LOG3 v16cf, v16d2, v1622(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1621, v160a
    0x16d5: v16d5(0x1) = CONST 
    0x16dd: JUMP v621(0x65e)

    Begin block 0x65e
    prev=[0x1573], succ=[]
    =================================
    0x65f: v65f(0x40) = CONST 
    0x661: v661 = MLOAD v65f(0x40)
    0x664: v664 = ISZERO v16d5(0x1)
    0x665: v665 = ISZERO v664
    0x666: v666 = ISZERO v665
    0x667: v667 = ISZERO v666
    0x669: MSTORE v661, v667
    0x66a: v66a(0x20) = CONST 
    0x66c: v66c = ADD v66a(0x20), v661
    0x670: v670(0x40) = CONST 
    0x672: v672 = MLOAD v670(0x40)
    0x675: v675 = SUB v66c, v672
    0x677: RETURN v672, v675

}

function allowance(address,address)() public {
    Begin block 0x678
    prev=[], succ=[0x680, 0x684]
    =================================
    0x679: v679 = CALLVALUE 
    0x67b: v67b = ISZERO v679
    0x67c: v67c(0x684) = CONST 
    0x67f: JUMPI v67c(0x684), v67b

    Begin block 0x680
    prev=[0x678], succ=[]
    =================================
    0x680: v680(0x0) = CONST 
    0x683: REVERT v680(0x0), v680(0x0)

    Begin block 0x684
    prev=[0x678], succ=[0x16de]
    =================================
    0x686: v686(0x6d9) = CONST 
    0x689: v689(0x4) = CONST 
    0x68c: v68c = CALLDATASIZE 
    0x68d: v68d = SUB v68c, v689(0x4)
    0x68f: v68f = ADD v689(0x4), v68d
    0x693: v693 = CALLDATALOAD v689(0x4)
    0x694: v694(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6a9: v6a9 = AND v694(0xffffffffffffffffffffffffffffffffffffffff), v693
    0x6ab: v6ab(0x20) = CONST 
    0x6ad: v6ad(0x24) = ADD v6ab(0x20), v689(0x4)
    0x6b3: v6b3 = CALLDATALOAD v6ad(0x24)
    0x6b4: v6b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c9: v6c9 = AND v6b4(0xffffffffffffffffffffffffffffffffffffffff), v6b3
    0x6cb: v6cb(0x20) = CONST 
    0x6cd: v6cd(0x44) = ADD v6cb(0x20), v6ad(0x24)
    0x6d5: v6d5(0x16de) = CONST 
    0x6d8: JUMP v6d5(0x16de)

    Begin block 0x16de
    prev=[0x684], succ=[0x6d9]
    =================================
    0x16df: v16df(0x0) = CONST 
    0x16e1: v16e1(0x2) = CONST 
    0x16e3: v16e3(0x0) = CONST 
    0x16e6: v16e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16fb: v16fb = AND v16e6(0xffffffffffffffffffffffffffffffffffffffff), v6a9
    0x16fc: v16fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1711: v1711 = AND v16fc(0xffffffffffffffffffffffffffffffffffffffff), v16fb
    0x1713: MSTORE v16e3(0x0), v1711
    0x1714: v1714(0x20) = CONST 
    0x1716: v1716(0x20) = ADD v1714(0x20), v16e3(0x0)
    0x1719: MSTORE v1716(0x20), v16e1(0x2)
    0x171a: v171a(0x20) = CONST 
    0x171c: v171c(0x40) = ADD v171a(0x20), v1716(0x20)
    0x171d: v171d(0x0) = CONST 
    0x171f: v171f = SHA3 v171d(0x0), v171c(0x40)
    0x1720: v1720(0x0) = CONST 
    0x1723: v1723(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1738: v1738 = AND v1723(0xffffffffffffffffffffffffffffffffffffffff), v6c9
    0x1739: v1739(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x174e: v174e = AND v1739(0xffffffffffffffffffffffffffffffffffffffff), v1738
    0x1750: MSTORE v1720(0x0), v174e
    0x1751: v1751(0x20) = CONST 
    0x1753: v1753(0x20) = ADD v1751(0x20), v1720(0x0)
    0x1756: MSTORE v1753(0x20), v171f
    0x1757: v1757(0x20) = CONST 
    0x1759: v1759(0x40) = ADD v1757(0x20), v1753(0x20)
    0x175a: v175a(0x0) = CONST 
    0x175c: v175c = SHA3 v175a(0x0), v1759(0x40)
    0x175d: v175d = SLOAD v175c
    0x1764: JUMP v686(0x6d9)

    Begin block 0x6d9
    prev=[0x16de], succ=[]
    =================================
    0x6da: v6da(0x40) = CONST 
    0x6dc: v6dc = MLOAD v6da(0x40)
    0x6e0: MSTORE v6dc, v175d
    0x6e1: v6e1(0x20) = CONST 
    0x6e3: v6e3 = ADD v6e1(0x20), v6dc
    0x6e7: v6e7(0x40) = CONST 
    0x6e9: v6e9 = MLOAD v6e7(0x40)
    0x6ec: v6ec = SUB v6e3, v6e9
    0x6ee: RETURN v6e9, v6ec

}

function safeWithdrawal()() public {
    Begin block 0x6ef
    prev=[], succ=[0x6f7, 0x6fb]
    =================================
    0x6f0: v6f0 = CALLVALUE 
    0x6f2: v6f2 = ISZERO v6f0
    0x6f3: v6f3(0x6fb) = CONST 
    0x6f6: JUMPI v6f3(0x6fb), v6f2

    Begin block 0x6f7
    prev=[0x6ef], succ=[]
    =================================
    0x6f7: v6f7(0x0) = CONST 
    0x6fa: REVERT v6f7(0x0), v6f7(0x0)

    Begin block 0x6fb
    prev=[0x6ef], succ=[0x704]
    =================================
    0x6fd: v6fd(0x704) = CONST 
    0x700: v700(0x1765) = CONST 
    0x703: CALLPRIVATE v700(0x1765), v6fd(0x704)

    Begin block 0x704
    prev=[0x6fb], succ=[]
    =================================
    0x705: STOP 

}

function 0x96f(v96farg0) private {
    Begin block 0x96f
    prev=[], succ=[0x980, 0x9c3]
    =================================
    0x970: v970(0x278d00) = CONST 
    0x974: v974(0x5) = CONST 
    0x976: v976 = SLOAD v974(0x5)
    0x977: v977 = TIMESTAMP 
    0x978: v978 = SUB v977, v976
    0x979: v979 = GT v978, v970(0x278d00)
    0x97b: v97b = ISZERO v979
    0x97c: v97c(0x9c3) = CONST 
    0x97f: JUMPI v97c(0x9c3), v97b

    Begin block 0x980
    prev=[0x96f], succ=[0x9c3]
    =================================
    0x981: v981(0x0) = CONST 
    0x984: v984(0x0) = CONST 
    0x986: v986 = ADDRESS 
    0x987: v987(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x99c: v99c = AND v987(0xffffffffffffffffffffffffffffffffffffffff), v986
    0x99d: v99d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b2: v9b2 = AND v99d(0xffffffffffffffffffffffffffffffffffffffff), v99c
    0x9b4: MSTORE v984(0x0), v9b2
    0x9b5: v9b5(0x20) = CONST 
    0x9b7: v9b7(0x20) = ADD v9b5(0x20), v984(0x0)
    0x9ba: MSTORE v9b7(0x20), v981(0x0)
    0x9bb: v9bb(0x20) = CONST 
    0x9bd: v9bd(0x40) = ADD v9bb(0x20), v9b7(0x20)
    0x9be: v9be(0x0) = CONST 
    0x9c0: v9c0 = SHA3 v9be(0x0), v9bd(0x40)
    0x9c1: v9c1 = SLOAD v9c0
    0x9c2: v9c2 = GT v9c1, v981(0x0)
    0x66cc: v66cc(0x9c3) = CONST 
    0x66ec: JUMP v66cc(0x9c3)

    Begin block 0x9c3
    prev=[0x96f, 0x980], succ=[0x9c9, 0xf5f8]
    =================================
    0x9c3_0x0: v9c3_0 = PHI v979, v9c2
    0x9c4: v9c4 = ISZERO v9c3_0
    0x9c5: v9c5(0xf5f8) = CONST 
    0x9c8: JUMPI v9c5(0xf5f8), v9c4

    Begin block 0x9c9
    prev=[0x9c3], succ=[0xa1b]
    =================================
    0x9c9: v9c9(0xa1b) = CONST 
    0x9cc: v9cc(0x0) = CONST 
    0x9cf: v9cf = ADDRESS 
    0x9d0: v9d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e5: v9e5 = AND v9d0(0xffffffffffffffffffffffffffffffffffffffff), v9cf
    0x9e6: v9e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fb: v9fb = AND v9e6(0xffffffffffffffffffffffffffffffffffffffff), v9e5
    0x9fd: MSTORE v9cc(0x0), v9fb
    0x9fe: v9fe(0x20) = CONST 
    0xa00: va00(0x20) = ADD v9fe(0x20), v9cc(0x0)
    0xa03: MSTORE va00(0x20), v9cc(0x0)
    0xa04: va04(0x20) = CONST 
    0xa06: va06(0x40) = ADD va04(0x20), va00(0x20)
    0xa07: va07(0x0) = CONST 
    0xa09: va09 = SHA3 va07(0x0), va06(0x40)
    0xa0a: va0a = SLOAD va09
    0xa0b: va0b(0x1) = CONST 
    0xa0d: va0d = SLOAD va0b(0x1)
    0xa0e: va0e(0x1843) = CONST 
    0xa14: va14(0xffffffff) = CONST 
    0xa19: va19(0x1843) = AND va14(0xffffffff), va0e(0x1843)
    0xa1a: va1a_0 = CALLPRIVATE va19(0x1843), va0a, va0d, v9c9(0xa1b)

    Begin block 0xa1b
    prev=[0x9c9], succ=[0xf619]
    =================================
    0xa1c: va1c(0x1) = CONST 
    0xa20: SSTORE va1c(0x1), va1a_0
    0xa22: va22(0x0) = CONST 
    0xa25: va25(0x0) = CONST 
    0xa27: va27 = ADDRESS 
    0xa28: va28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3d: va3d = AND va28(0xffffffffffffffffffffffffffffffffffffffff), va27
    0xa3e: va3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa53: va53 = AND va3e(0xffffffffffffffffffffffffffffffffffffffff), va3d
    0xa55: MSTORE va25(0x0), va53
    0xa56: va56(0x20) = CONST 
    0xa58: va58(0x20) = ADD va56(0x20), va25(0x0)
    0xa5b: MSTORE va58(0x20), va22(0x0)
    0xa5c: va5c(0x20) = CONST 
    0xa5e: va5e(0x40) = ADD va5c(0x20), va58(0x20)
    0xa5f: va5f(0x0) = CONST 
    0xa61: va61 = SHA3 va5f(0x0), va5e(0x40)
    0xa64: SSTORE va61, va22(0x0)
    0x70cc: v70cc(0xf619) = CONST 
    0x70ec: JUMP v70cc(0xf619)

    Begin block 0xf619
    prev=[0xa1b], succ=[]
    =================================
    0xf61a: RETURNPRIVATE v96farg0

    Begin block 0xf5f8
    prev=[0x9c3], succ=[]
    =================================
    0xf5f9: RETURNPRIVATE v96farg0

}

function fallback()() public {
    Begin block 0xe6
    prev=[], succ=[0x13a, 0x1a8]
    =================================
    0xe7: ve7(0x4) = CONST 
    0xe9: ve9(0x0) = CONST 
    0xeb: veb = CALLER 
    0xec: vec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x101: v101 = AND vec(0xffffffffffffffffffffffffffffffffffffffff), veb
    0x102: v102(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117: v117 = AND v102(0xffffffffffffffffffffffffffffffffffffffff), v101
    0x119: MSTORE ve9(0x0), v117
    0x11a: v11a(0x20) = CONST 
    0x11c: v11c(0x20) = ADD v11a(0x20), ve9(0x0)
    0x11f: MSTORE v11c(0x20), ve7(0x4)
    0x120: v120(0x20) = CONST 
    0x122: v122(0x40) = ADD v120(0x20), v11c(0x20)
    0x123: v123(0x0) = CONST 
    0x125: v125 = SHA3 v123(0x0), v122(0x40)
    0x126: v126(0x0) = CONST 
    0x129: v129 = SLOAD v125
    0x12b: v12b(0x100) = CONST 
    0x12e: v12e(0x1) = EXP v12b(0x100), v126(0x0)
    0x130: v130 = DIV v129, v12e(0x1)
    0x131: v131(0xff) = CONST 
    0x133: v133 = AND v131(0xff), v130
    0x134: v134 = ISZERO v133
    0x135: v135 = ISZERO v134
    0x136: v136(0x1a8) = CONST 
    0x139: JUMPI v136(0x1a8), v135

    Begin block 0x13a
    prev=[0xe6], succ=[0x706]
    =================================
    0x13a: v13a(0x1) = CONST 
    0x13c: v13c(0x4) = CONST 
    0x13e: v13e(0x0) = CONST 
    0x140: v140 = CALLER 
    0x141: v141(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x156: v156 = AND v141(0xffffffffffffffffffffffffffffffffffffffff), v140
    0x157: v157(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16c: v16c = AND v157(0xffffffffffffffffffffffffffffffffffffffff), v156
    0x16e: MSTORE v13e(0x0), v16c
    0x16f: v16f(0x20) = CONST 
    0x171: v171(0x20) = ADD v16f(0x20), v13e(0x0)
    0x174: MSTORE v171(0x20), v13c(0x4)
    0x175: v175(0x20) = CONST 
    0x177: v177(0x40) = ADD v175(0x20), v171(0x20)
    0x178: v178(0x0) = CONST 
    0x17a: v17a = SHA3 v178(0x0), v177(0x40)
    0x17b: v17b(0x0) = CONST 
    0x17d: v17d(0x100) = CONST 
    0x180: v180(0x1) = EXP v17d(0x100), v17b(0x0)
    0x182: v182 = SLOAD v17a
    0x184: v184(0xff) = CONST 
    0x186: v186(0xff) = MUL v184(0xff), v180(0x1)
    0x187: v187(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v186(0xff)
    0x188: v188 = AND v187(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v182
    0x18b: v18b(0x0) = ISZERO v13a(0x1)
    0x18c: v18c(0x1) = ISZERO v18b(0x0)
    0x18d: v18d(0x1) = MUL v18c(0x1), v180(0x1)
    0x18e: v18e = OR v18d(0x1), v188
    0x190: SSTORE v17a, v18e
    0x192: v192(0x1a7) = CONST 
    0x195: v195 = ADDRESS 
    0x196: v196 = CALLER 
    0x197: v197(0x12) = CONST 
    0x199: v199(0xff) = CONST 
    0x19b: v19b(0x12) = AND v199(0xff), v197(0x12)
    0x19c: v19c(0xa) = CONST 
    0x19e: v19e(0xde0b6b3a7640000) = EXP v19c(0xa), v19b(0x12)
    0x19f: v19f(0xdac) = CONST 
    0x1a2: v1a2(0xbdbc41e0348b300000) = MUL v19f(0xdac), v19e(0xde0b6b3a7640000)
    0x1a3: v1a3(0x706) = CONST 
    0x1a6: JUMP v1a3(0x706)

    Begin block 0x706
    prev=[0x13a], succ=[0x74f, 0x753]
    =================================
    0x708: v708(0x0) = CONST 
    0x70c: v70c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x721: v721 = AND v70c(0xffffffffffffffffffffffffffffffffffffffff), v195
    0x722: v722(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x737: v737 = AND v722(0xffffffffffffffffffffffffffffffffffffffff), v721
    0x739: MSTORE v708(0x0), v737
    0x73a: v73a(0x20) = CONST 
    0x73c: v73c(0x20) = ADD v73a(0x20), v708(0x0)
    0x73f: MSTORE v73c(0x20), v708(0x0)
    0x740: v740(0x20) = CONST 
    0x742: v742(0x40) = ADD v740(0x20), v73c(0x20)
    0x743: v743(0x0) = CONST 
    0x745: v745 = SHA3 v743(0x0), v742(0x40)
    0x746: v746 = SLOAD v745
    0x747: v747 = LT v746, v1a2(0xbdbc41e0348b300000)
    0x748: v748 = ISZERO v747
    0x749: v749 = ISZERO v748
    0x74a: v74a = ISZERO v749
    0x74b: v74b(0x753) = CONST 
    0x74e: JUMPI v74b(0x753), v74a

    Begin block 0x74f
    prev=[0x706], succ=[]
    =================================
    0x74f: v74f(0x0) = CONST 
    0x752: REVERT v74f(0x0), v74f(0x0)

    Begin block 0x753
    prev=[0x706], succ=[0x7db, 0x7df]
    =================================
    0x754: v754(0x0) = CONST 
    0x758: v758(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76d: v76d = AND v758(0xffffffffffffffffffffffffffffffffffffffff), v196
    0x76e: v76e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x783: v783 = AND v76e(0xffffffffffffffffffffffffffffffffffffffff), v76d
    0x785: MSTORE v754(0x0), v783
    0x786: v786(0x20) = CONST 
    0x788: v788(0x20) = ADD v786(0x20), v754(0x0)
    0x78b: MSTORE v788(0x20), v754(0x0)
    0x78c: v78c(0x20) = CONST 
    0x78e: v78e(0x40) = ADD v78c(0x20), v788(0x20)
    0x78f: v78f(0x0) = CONST 
    0x791: v791 = SHA3 v78f(0x0), v78e(0x40)
    0x792: v792 = SLOAD v791
    0x794: v794(0x0) = CONST 
    0x798: v798(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ad: v7ad = AND v798(0xffffffffffffffffffffffffffffffffffffffff), v196
    0x7ae: v7ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c3: v7c3 = AND v7ae(0xffffffffffffffffffffffffffffffffffffffff), v7ad
    0x7c5: MSTORE v794(0x0), v7c3
    0x7c6: v7c6(0x20) = CONST 
    0x7c8: v7c8(0x20) = ADD v7c6(0x20), v794(0x0)
    0x7cb: MSTORE v7c8(0x20), v794(0x0)
    0x7cc: v7cc(0x20) = CONST 
    0x7ce: v7ce(0x40) = ADD v7cc(0x20), v7c8(0x20)
    0x7cf: v7cf(0x0) = CONST 
    0x7d1: v7d1 = SHA3 v7cf(0x0), v7ce(0x40)
    0x7d2: v7d2 = SLOAD v7d1
    0x7d3: v7d3 = ADD v7d2, v1a2(0xbdbc41e0348b300000)
    0x7d4: v7d4 = GT v7d3, v792
    0x7d5: v7d5 = ISZERO v7d4
    0x7d6: v7d6 = ISZERO v7d5
    0x7d7: v7d7(0x7df) = CONST 
    0x7da: JUMPI v7d7(0x7df), v7d6

    Begin block 0x7db
    prev=[0x753], succ=[]
    =================================
    0x7db: v7db(0x0) = CONST 
    0x7de: REVERT v7db(0x0), v7db(0x0)

    Begin block 0x7df
    prev=[0x753], succ=[0x830]
    =================================
    0x7e0: v7e0(0x830) = CONST 
    0x7e4: v7e4(0x0) = CONST 
    0x7e8: v7e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fd: v7fd = AND v7e8(0xffffffffffffffffffffffffffffffffffffffff), v195
    0x7fe: v7fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x813: v813 = AND v7fe(0xffffffffffffffffffffffffffffffffffffffff), v7fd
    0x815: MSTORE v7e4(0x0), v813
    0x816: v816(0x20) = CONST 
    0x818: v818(0x20) = ADD v816(0x20), v7e4(0x0)
    0x81b: MSTORE v818(0x20), v7e4(0x0)
    0x81c: v81c(0x20) = CONST 
    0x81e: v81e(0x40) = ADD v81c(0x20), v818(0x20)
    0x81f: v81f(0x0) = CONST 
    0x821: v821 = SHA3 v81f(0x0), v81e(0x40)
    0x822: v822 = SLOAD v821
    0x823: v823(0x1843) = CONST 
    0x829: v829(0xffffffff) = CONST 
    0x82e: v82e(0x1843) = AND v829(0xffffffff), v823(0x1843)
    0x82f: v82f_0 = CALLPRIVATE v82e(0x1843), v1a2(0xbdbc41e0348b300000), v822, v7e0(0x830)

    Begin block 0x830
    prev=[0x7df], succ=[0x8c3]
    =================================
    0x831: v831(0x0) = CONST 
    0x835: v835(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84a: v84a = AND v835(0xffffffffffffffffffffffffffffffffffffffff), v195
    0x84b: v84b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x860: v860 = AND v84b(0xffffffffffffffffffffffffffffffffffffffff), v84a
    0x862: MSTORE v831(0x0), v860
    0x863: v863(0x20) = CONST 
    0x865: v865(0x20) = ADD v863(0x20), v831(0x0)
    0x868: MSTORE v865(0x20), v831(0x0)
    0x869: v869(0x20) = CONST 
    0x86b: v86b(0x40) = ADD v869(0x20), v865(0x20)
    0x86c: v86c(0x0) = CONST 
    0x86e: v86e = SHA3 v86c(0x0), v86b(0x40)
    0x871: SSTORE v86e, v82f_0
    0x873: v873(0x8c3) = CONST 
    0x877: v877(0x0) = CONST 
    0x87b: v87b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x890: v890 = AND v87b(0xffffffffffffffffffffffffffffffffffffffff), v196
    0x891: v891(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a6: v8a6 = AND v891(0xffffffffffffffffffffffffffffffffffffffff), v890
    0x8a8: MSTORE v877(0x0), v8a6
    0x8a9: v8a9(0x20) = CONST 
    0x8ab: v8ab(0x20) = ADD v8a9(0x20), v877(0x0)
    0x8ae: MSTORE v8ab(0x20), v877(0x0)
    0x8af: v8af(0x20) = CONST 
    0x8b1: v8b1(0x40) = ADD v8af(0x20), v8ab(0x20)
    0x8b2: v8b2(0x0) = CONST 
    0x8b4: v8b4 = SHA3 v8b2(0x0), v8b1(0x40)
    0x8b5: v8b5 = SLOAD v8b4
    0x8b6: v8b6(0x185c) = CONST 
    0x8bc: v8bc(0xffffffff) = CONST 
    0x8c1: v8c1(0x185c) = AND v8bc(0xffffffff), v8b6(0x185c)
    0x8c2: v8c2_0 = CALLPRIVATE v8c1(0x185c), v1a2(0xbdbc41e0348b300000), v8b5, v873(0x8c3)

    Begin block 0x8c3
    prev=[0x830], succ=[0x1a7]
    =================================
    0x8c4: v8c4(0x0) = CONST 
    0x8c8: v8c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8dd: v8dd = AND v8c8(0xffffffffffffffffffffffffffffffffffffffff), v196
    0x8de: v8de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f3: v8f3 = AND v8de(0xffffffffffffffffffffffffffffffffffffffff), v8dd
    0x8f5: MSTORE v8c4(0x0), v8f3
    0x8f6: v8f6(0x20) = CONST 
    0x8f8: v8f8(0x20) = ADD v8f6(0x20), v8c4(0x0)
    0x8fb: MSTORE v8f8(0x20), v8c4(0x0)
    0x8fc: v8fc(0x20) = CONST 
    0x8fe: v8fe(0x40) = ADD v8fc(0x20), v8f8(0x20)
    0x8ff: v8ff(0x0) = CONST 
    0x901: v901 = SHA3 v8ff(0x0), v8fe(0x40)
    0x904: SSTORE v901, v8c2_0
    0x907: v907(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91c: v91c = AND v907(0xffffffffffffffffffffffffffffffffffffffff), v196
    0x91e: v91e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x933: v933 = AND v91e(0xffffffffffffffffffffffffffffffffffffffff), v195
    0x934: v934(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x956: v956(0x40) = CONST 
    0x958: v958 = MLOAD v956(0x40)
    0x95c: MSTORE v958, v1a2(0xbdbc41e0348b300000)
    0x95d: v95d(0x20) = CONST 
    0x95f: v95f = ADD v95d(0x20), v958
    0x963: v963(0x40) = CONST 
    0x965: v965 = MLOAD v963(0x40)
    0x968: v968 = SUB v95f, v965
    0x96a: LOG3 v965, v968, v934(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v933, v91c
    0x96e: JUMP v192(0x1a7)

    Begin block 0x1a7
    prev=[0x8c3], succ=[0x1a8]
    =================================
    0x34cc: v34cc(0x1a8) = CONST 
    0x34ec: JUMP v34cc(0x1a8)

    Begin block 0x1a8
    prev=[0xe6, 0x1a7], succ=[0x1b0]
    =================================
    0x1a9: v1a9(0x1b0) = CONST 
    0x1ac: v1ac(0x96f) = CONST 
    0x1af: CALLPRIVATE v1ac(0x96f), v1a9(0x1b0)

    Begin block 0x1b0
    prev=[0x1a8], succ=[]
    =================================
    0x1b1: STOP 

}

function 0xf6d(vf6darg0, vf6darg1) private {
    Begin block 0xf6d
    prev=[], succ=[0x1878]
    =================================
    0xf6e: vf6e(0xf77) = CONST 
    0xf71: vf71 = CALLER 
    0xf73: vf73(0x1878) = CONST 
    0xf76: JUMP vf73(0x1878)

    Begin block 0x1878
    prev=[0xf6d], succ=[0x18c1, 0x18c5]
    =================================
    0x1879: v1879(0x0) = CONST 
    0x187d: v187d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1892: v1892 = AND v187d(0xffffffffffffffffffffffffffffffffffffffff), vf71
    0x1893: v1893(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a8: v18a8 = AND v1893(0xffffffffffffffffffffffffffffffffffffffff), v1892
    0x18aa: MSTORE v1879(0x0), v18a8
    0x18ab: v18ab(0x20) = CONST 
    0x18ad: v18ad(0x20) = ADD v18ab(0x20), v1879(0x0)
    0x18b0: MSTORE v18ad(0x20), v1879(0x0)
    0x18b1: v18b1(0x20) = CONST 
    0x18b3: v18b3(0x40) = ADD v18b1(0x20), v18ad(0x20)
    0x18b4: v18b4(0x0) = CONST 
    0x18b6: v18b6 = SHA3 v18b4(0x0), v18b3(0x40)
    0x18b7: v18b7 = SLOAD v18b6
    0x18b9: v18b9 = GT vf6darg0, v18b7
    0x18ba: v18ba = ISZERO v18b9
    0x18bb: v18bb = ISZERO v18ba
    0x18bc: v18bc = ISZERO v18bb
    0x18bd: v18bd(0x18c5) = CONST 
    0x18c0: JUMPI v18bd(0x18c5), v18bc

    Begin block 0x18c1
    prev=[0x1878], succ=[]
    =================================
    0x18c1: v18c1(0x0) = CONST 
    0x18c4: REVERT v18c1(0x0), v18c1(0x0)

    Begin block 0x18c5
    prev=[0x1878], succ=[0x1916]
    =================================
    0x18c6: v18c6(0x1916) = CONST 
    0x18ca: v18ca(0x0) = CONST 
    0x18ce: v18ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18e3: v18e3 = AND v18ce(0xffffffffffffffffffffffffffffffffffffffff), vf71
    0x18e4: v18e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f9: v18f9 = AND v18e4(0xffffffffffffffffffffffffffffffffffffffff), v18e3
    0x18fb: MSTORE v18ca(0x0), v18f9
    0x18fc: v18fc(0x20) = CONST 
    0x18fe: v18fe(0x20) = ADD v18fc(0x20), v18ca(0x0)
    0x1901: MSTORE v18fe(0x20), v18ca(0x0)
    0x1902: v1902(0x20) = CONST 
    0x1904: v1904(0x40) = ADD v1902(0x20), v18fe(0x20)
    0x1905: v1905(0x0) = CONST 
    0x1907: v1907 = SHA3 v1905(0x0), v1904(0x40)
    0x1908: v1908 = SLOAD v1907
    0x1909: v1909(0x1843) = CONST 
    0x190f: v190f(0xffffffff) = CONST 
    0x1914: v1914(0x1843) = AND v190f(0xffffffff), v1909(0x1843)
    0x1915: v1915_0 = CALLPRIVATE v1914(0x1843), vf6darg0, v1908, v18c6(0x1916)

    Begin block 0x1916
    prev=[0x18c5], succ=[0x196d]
    =================================
    0x1917: v1917(0x0) = CONST 
    0x191b: v191b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1930: v1930 = AND v191b(0xffffffffffffffffffffffffffffffffffffffff), vf71
    0x1931: v1931(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1946: v1946 = AND v1931(0xffffffffffffffffffffffffffffffffffffffff), v1930
    0x1948: MSTORE v1917(0x0), v1946
    0x1949: v1949(0x20) = CONST 
    0x194b: v194b(0x20) = ADD v1949(0x20), v1917(0x0)
    0x194e: MSTORE v194b(0x20), v1917(0x0)
    0x194f: v194f(0x20) = CONST 
    0x1951: v1951(0x40) = ADD v194f(0x20), v194b(0x20)
    0x1952: v1952(0x0) = CONST 
    0x1954: v1954 = SHA3 v1952(0x0), v1951(0x40)
    0x1957: SSTORE v1954, v1915_0
    0x1959: v1959(0x196d) = CONST 
    0x195d: v195d(0x1) = CONST 
    0x195f: v195f = SLOAD v195d(0x1)
    0x1960: v1960(0x1843) = CONST 
    0x1966: v1966(0xffffffff) = CONST 
    0x196b: v196b(0x1843) = AND v1966(0xffffffff), v1960(0x1843)
    0x196c: v196c_0 = CALLPRIVATE v196b(0x1843), vf6darg0, v195f, v1959(0x196d)

    Begin block 0x196d
    prev=[0x1916], succ=[0xf77]
    =================================
    0x196e: v196e(0x1) = CONST 
    0x1972: SSTORE v196e(0x1), v196c_0
    0x1975: v1975(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x198a: v198a = AND v1975(0xffffffffffffffffffffffffffffffffffffffff), vf71
    0x198b: v198b(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x19ad: v19ad(0x40) = CONST 
    0x19af: v19af = MLOAD v19ad(0x40)
    0x19b3: MSTORE v19af, vf6darg0
    0x19b4: v19b4(0x20) = CONST 
    0x19b6: v19b6 = ADD v19b4(0x20), v19af
    0x19ba: v19ba(0x40) = CONST 
    0x19bc: v19bc = MLOAD v19ba(0x40)
    0x19bf: v19bf = SUB v19b6, v19bc
    0x19c1: LOG2 v19bc, v19bf, v198b(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v198a
    0x19c2: v19c2(0x0) = CONST 
    0x19c4: v19c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d9: v19d9(0x0) = AND v19c4(0xffffffffffffffffffffffffffffffffffffffff), v19c2(0x0)
    0x19db: v19db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19f0: v19f0 = AND v19db(0xffffffffffffffffffffffffffffffffffffffff), vf71
    0x19f1: v19f1(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1a13: v1a13(0x40) = CONST 
    0x1a15: v1a15 = MLOAD v1a13(0x40)
    0x1a19: MSTORE v1a15, vf6darg0
    0x1a1a: v1a1a(0x20) = CONST 
    0x1a1c: v1a1c = ADD v1a1a(0x20), v1a15
    0x1a20: v1a20(0x40) = CONST 
    0x1a22: v1a22 = MLOAD v1a20(0x40)
    0x1a25: v1a25 = SUB v1a1c, v1a22
    0x1a27: LOG3 v1a22, v1a25, v19f1(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v19f0, v19d9(0x0)
    0x1a2a: JUMP vf6e(0xf77)

    Begin block 0xf77
    prev=[0x196d], succ=[]
    =================================
    0xf79: RETURNPRIVATE vf6darg1

}

