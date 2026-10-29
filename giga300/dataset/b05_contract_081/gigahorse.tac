// ---- Gigahorse recovered facts ----
// Contract: b05_contract_081
// Public functions (26):
//   account_address()  [0x661be157]
//   admin_address()  [0xf2e62772]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   buyTokens(address)  [0xec8ac4d8]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   direct_drop_address()  [0xd373f4ee]
//   direct_drop_range()  [0xec78aa0f]
//   direct_drop_range_end()  [0x32d76483]
//   direct_drop_range_start()  [0x44272b2f]
//   direct_drop_rate()  [0x324f8ac9]
//   direct_drop_switch()  [0x3381601e]
//   direct_drop_withdraw_address()  [0x9451cb2]
//   fallback()  [0x00000000]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   name()  [0x6fdde03]
//   setAdmin(address)  [0x704b6c02]
//   setDirectDrop(bool)  [0x41ec2ec6]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withDraw()  [0xfdb1c10]
// Storage (15 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x9, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x9_0_0]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-19, width 20 bytes (address-sized)   [stor0xb_0_19]
//   slot 0xc, bytes 0-19, width 20 bytes (address-sized)   [stor0xc_0_19]
//   slot 0xc, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0xc_20_20]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
// Access-guarded functions (5):
//   decreaseApproval(address,uint256) guarded by 0x8
//   setAdmin(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setDirectDrop(bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x2
//   transferFrom(address,address,uint256) guarded by 0x8
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3ee70]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2ea70: v2ea70(0x3ee70) = CONST 
    0x2ea90: JUMPI v2ea70(0x3ee70), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x3f870]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x2f470: v2f470(0x3f870) = CONST 
    0x2f490: JUMPI v2f470(0x3f870), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x40270]
    =================================
    0x42: v42(0x9451cb2) = CONST 
    0x47: v47 = EQ v42(0x9451cb2), v35
    0x2fe70: v2fe70(0x40270) = CONST 
    0x2fe90: JUMPI v2fe70(0x40270), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x40c70]
    =================================
    0x4d: v4d(0x95ea7b3) = CONST 
    0x52: v52 = EQ v4d(0x95ea7b3), v35
    0x30870: v30870(0x40c70) = CONST 
    0x30890: JUMPI v30870(0x40c70), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x41670]
    =================================
    0x58: v58(0xfdb1c10) = CONST 
    0x5d: v5d = EQ v58(0xfdb1c10), v35
    0x31270: v31270(0x41670) = CONST 
    0x31290: JUMPI v31270(0x41670), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x42070]
    =================================
    0x63: v63(0x18160ddd) = CONST 
    0x68: v68 = EQ v63(0x18160ddd), v35
    0x31c70: v31c70(0x42070) = CONST 
    0x31c90: JUMPI v31c70(0x42070), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x42a70]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0x32670: v32670(0x42a70) = CONST 
    0x32690: JUMPI v32670(0x42a70), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x43470]
    =================================
    0x79: v79(0x313ce567) = CONST 
    0x7e: v7e = EQ v79(0x313ce567), v35
    0x33070: v33070(0x43470) = CONST 
    0x33090: JUMPI v33070(0x43470), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x43e70]
    =================================
    0x84: v84(0x324f8ac9) = CONST 
    0x89: v89 = EQ v84(0x324f8ac9), v35
    0x33a70: v33a70(0x43e70) = CONST 
    0x33a90: JUMPI v33a70(0x43e70), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x44870]
    =================================
    0x8f: v8f(0x32d76483) = CONST 
    0x94: v94 = EQ v8f(0x32d76483), v35
    0x34470: v34470(0x44870) = CONST 
    0x34490: JUMPI v34470(0x44870), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x45270]
    =================================
    0x9a: v9a(0x3381601e) = CONST 
    0x9f: v9f = EQ v9a(0x3381601e), v35
    0x34e70: v34e70(0x45270) = CONST 
    0x34e90: JUMPI v34e70(0x45270), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x45c70]
    =================================
    0xa5: va5(0x41ec2ec6) = CONST 
    0xaa: vaa = EQ va5(0x41ec2ec6), v35
    0x35870: v35870(0x45c70) = CONST 
    0x35890: JUMPI v35870(0x45c70), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x46670]
    =================================
    0xb0: vb0(0x42966c68) = CONST 
    0xb5: vb5 = EQ vb0(0x42966c68), v35
    0x36270: v36270(0x46670) = CONST 
    0x36290: JUMPI v36270(0x46670), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x47070]
    =================================
    0xbb: vbb(0x44272b2f) = CONST 
    0xc0: vc0 = EQ vbb(0x44272b2f), v35
    0x36c70: v36c70(0x47070) = CONST 
    0x36c90: JUMPI v36c70(0x47070), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x47a70]
    =================================
    0xc6: vc6(0x66188463) = CONST 
    0xcb: vcb = EQ vc6(0x66188463), v35
    0x37670: v37670(0x47a70) = CONST 
    0x37690: JUMPI v37670(0x47a70), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x48470]
    =================================
    0xd1: vd1(0x661be157) = CONST 
    0xd6: vd6 = EQ vd1(0x661be157), v35
    0x38070: v38070(0x48470) = CONST 
    0x38090: JUMPI v38070(0x48470), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x48e70]
    =================================
    0xdc: vdc(0x704b6c02) = CONST 
    0xe1: ve1 = EQ vdc(0x704b6c02), v35
    0x38a70: v38a70(0x48e70) = CONST 
    0x38a90: JUMPI v38a70(0x48e70), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x49870]
    =================================
    0xe7: ve7(0x70a08231) = CONST 
    0xec: vec = EQ ve7(0x70a08231), v35
    0x39470: v39470(0x49870) = CONST 
    0x39490: JUMPI v39470(0x49870), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x4a270]
    =================================
    0xf2: vf2(0x95d89b41) = CONST 
    0xf7: vf7 = EQ vf2(0x95d89b41), v35
    0x39e70: v39e70(0x4a270) = CONST 
    0x39e90: JUMPI v39e70(0x4a270), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x4ac70]
    =================================
    0xfd: vfd(0xa9059cbb) = CONST 
    0x102: v102 = EQ vfd(0xa9059cbb), v35
    0x3a870: v3a870(0x4ac70) = CONST 
    0x3a890: JUMPI v3a870(0x4ac70), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x4b670]
    =================================
    0x108: v108(0xd373f4ee) = CONST 
    0x10d: v10d = EQ v108(0xd373f4ee), v35
    0x3b270: v3b270(0x4b670) = CONST 
    0x3b290: JUMPI v3b270(0x4b670), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x4c070]
    =================================
    0x113: v113(0xd73dd623) = CONST 
    0x118: v118 = EQ v113(0xd73dd623), v35
    0x3bc70: v3bc70(0x4c070) = CONST 
    0x3bc90: JUMPI v3bc70(0x4c070), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x4ca70]
    =================================
    0x11e: v11e(0xdd62ed3e) = CONST 
    0x123: v123 = EQ v11e(0xdd62ed3e), v35
    0x3c670: v3c670(0x4ca70) = CONST 
    0x3c690: JUMPI v3c670(0x4ca70), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x4d470]
    =================================
    0x129: v129(0xec78aa0f) = CONST 
    0x12e: v12e = EQ v129(0xec78aa0f), v35
    0x3d070: v3d070(0x4d470) = CONST 
    0x3d090: JUMPI v3d070(0x4d470), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x4de70]
    =================================
    0x134: v134(0xec8ac4d8) = CONST 
    0x139: v139 = EQ v134(0xec8ac4d8), v35
    0x3da70: v3da70(0x4de70) = CONST 
    0x3da90: JUMPI v3da70(0x4de70), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x3ee70, 0x4e870]
    =================================
    0x13f: v13f(0xf2e62772) = CONST 
    0x144: v144 = EQ v13f(0xf2e62772), v35
    0x3e470: v3e470(0x4e870) = CONST 
    0x3e490: JUMPI v3e470(0x4e870), v144

    Begin block 0x3ee70
    prev=[0x0, 0x13e], succ=[]
    =================================
    0x3ee90: v3ee90(0x149) = CONST 
    0x3eeb0: CALLPRIVATE v3ee90(0x149)

    Begin block 0x4e870
    prev=[0x13e], succ=[]
    =================================
    0x4e890: v4e890(0x8d0) = CONST 
    0x4e8b0: CALLPRIVATE v4e890(0x8d0)

    Begin block 0x4de70
    prev=[0x133], succ=[]
    =================================
    0x4de90: v4de90(0x882) = CONST 
    0x4deb0: CALLPRIVATE v4de90(0x882)

    Begin block 0x4d470
    prev=[0x128], succ=[]
    =================================
    0x4d490: v4d490(0x853) = CONST 
    0x4d4b0: CALLPRIVATE v4d490(0x853)

    Begin block 0x4ca70
    prev=[0x11d], succ=[]
    =================================
    0x4ca90: v4ca90(0x7dc) = CONST 
    0x4cab0: CALLPRIVATE v4ca90(0x7dc)

    Begin block 0x4c070
    prev=[0x112], succ=[]
    =================================
    0x4c090: v4c090(0x777) = CONST 
    0x4c0b0: CALLPRIVATE v4c090(0x777)

    Begin block 0x4b670
    prev=[0x107], succ=[]
    =================================
    0x4b690: v4b690(0x720) = CONST 
    0x4b6b0: CALLPRIVATE v4b690(0x720)

    Begin block 0x4ac70
    prev=[0xfc], succ=[]
    =================================
    0x4ac90: v4ac90(0x6bb) = CONST 
    0x4acb0: CALLPRIVATE v4ac90(0x6bb)

    Begin block 0x4a270
    prev=[0xf1], succ=[]
    =================================
    0x4a290: v4a290(0x62b) = CONST 
    0x4a2b0: CALLPRIVATE v4a290(0x62b)

    Begin block 0x49870
    prev=[0xe6], succ=[]
    =================================
    0x49890: v49890(0x5d4) = CONST 
    0x498b0: CALLPRIVATE v49890(0x5d4)

    Begin block 0x48e70
    prev=[0xdb], succ=[]
    =================================
    0x48e90: v48e90(0x579) = CONST 
    0x48eb0: CALLPRIVATE v48e90(0x579)

    Begin block 0x48470
    prev=[0xd0], succ=[]
    =================================
    0x48490: v48490(0x522) = CONST 
    0x484b0: CALLPRIVATE v48490(0x522)

    Begin block 0x47a70
    prev=[0xc5], succ=[]
    =================================
    0x47a90: v47a90(0x4bd) = CONST 
    0x47ab0: CALLPRIVATE v47a90(0x4bd)

    Begin block 0x47070
    prev=[0xba], succ=[]
    =================================
    0x47090: v47090(0x492) = CONST 
    0x470b0: CALLPRIVATE v47090(0x492)

    Begin block 0x46670
    prev=[0xaf], succ=[]
    =================================
    0x46690: v46690(0x465) = CONST 
    0x466b0: CALLPRIVATE v46690(0x465)

    Begin block 0x45c70
    prev=[0xa4], succ=[]
    =================================
    0x45c90: v45c90(0x41e) = CONST 
    0x45cb0: CALLPRIVATE v45c90(0x41e)

    Begin block 0x45270
    prev=[0x99], succ=[]
    =================================
    0x45290: v45290(0x3ef) = CONST 
    0x452b0: CALLPRIVATE v45290(0x3ef)

    Begin block 0x44870
    prev=[0x8e], succ=[]
    =================================
    0x44890: v44890(0x3c4) = CONST 
    0x448b0: CALLPRIVATE v44890(0x3c4)

    Begin block 0x43e70
    prev=[0x83], succ=[]
    =================================
    0x43e90: v43e90(0x399) = CONST 
    0x43eb0: CALLPRIVATE v43e90(0x399)

    Begin block 0x43470
    prev=[0x78], succ=[]
    =================================
    0x43490: v43490(0x368) = CONST 
    0x434b0: CALLPRIVATE v43490(0x368)

    Begin block 0x42a70
    prev=[0x6d], succ=[]
    =================================
    0x42a90: v42a90(0x2e3) = CONST 
    0x42ab0: CALLPRIVATE v42a90(0x2e3)

    Begin block 0x42070
    prev=[0x62], succ=[]
    =================================
    0x42090: v42090(0x2b8) = CONST 
    0x420b0: CALLPRIVATE v42090(0x2b8)

    Begin block 0x41670
    prev=[0x57], succ=[]
    =================================
    0x41690: v41690(0x2a1) = CONST 
    0x416b0: CALLPRIVATE v41690(0x2a1)

    Begin block 0x40c70
    prev=[0x4c], succ=[]
    =================================
    0x40c90: v40c90(0x23c) = CONST 
    0x40cb0: CALLPRIVATE v40c90(0x23c)

    Begin block 0x40270
    prev=[0x41], succ=[]
    =================================
    0x40290: v40290(0x1e5) = CONST 
    0x402b0: CALLPRIVATE v40290(0x1e5)

    Begin block 0x3f870
    prev=[0xd], succ=[]
    =================================
    0x3f890: v3f890(0x155) = CONST 
    0x3f8b0: CALLPRIVATE v3f890(0x155)

}

function fallback()() public {
    Begin block 0x149
    prev=[], succ=[0x152]
    =================================
    0x14a: v14a(0x152) = CONST 
    0x14d: v14d = CALLER 
    0x14e: v14e(0x927) = CONST 
    0x151: v151_0 = CALLPRIVATE v14e(0x927), v14d, v14a(0x152)

    Begin block 0x152
    prev=[0x149], succ=[]
    =================================
    0x154: STOP 

}

function 0x1517(v1517arg0, v1517arg1) private {
    Begin block 0x1517
    prev=[], succ=[0x1f0e]
    =================================
    0x1518: v1518(0x1521) = CONST 
    0x151b: v151b = CALLER 
    0x151d: v151d(0x1f0e) = CONST 
    0x1520: JUMP v151d(0x1f0e)

    Begin block 0x1f0e
    prev=[0x1517], succ=[0x1f58, 0x1f5c]
    =================================
    0x1f0f: v1f0f(0x2) = CONST 
    0x1f11: v1f11(0x0) = CONST 
    0x1f14: v1f14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f29: v1f29 = AND v1f14(0xffffffffffffffffffffffffffffffffffffffff), v151b
    0x1f2a: v1f2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f3f: v1f3f = AND v1f2a(0xffffffffffffffffffffffffffffffffffffffff), v1f29
    0x1f41: MSTORE v1f11(0x0), v1f3f
    0x1f42: v1f42(0x20) = CONST 
    0x1f44: v1f44(0x20) = ADD v1f42(0x20), v1f11(0x0)
    0x1f47: MSTORE v1f44(0x20), v1f0f(0x2)
    0x1f48: v1f48(0x20) = CONST 
    0x1f4a: v1f4a(0x40) = ADD v1f48(0x20), v1f44(0x20)
    0x1f4b: v1f4b(0x0) = CONST 
    0x1f4d: v1f4d = SHA3 v1f4b(0x0), v1f4a(0x40)
    0x1f4e: v1f4e = SLOAD v1f4d
    0x1f50: v1f50 = GT v1517arg0, v1f4e
    0x1f51: v1f51 = ISZERO v1f50
    0x1f52: v1f52 = ISZERO v1f51
    0x1f53: v1f53 = ISZERO v1f52
    0x1f54: v1f54(0x1f5c) = CONST 
    0x1f57: JUMPI v1f54(0x1f5c), v1f53

    Begin block 0x1f58
    prev=[0x1f0e], succ=[]
    =================================
    0x1f58: v1f58(0x0) = CONST 
    0x1f5b: REVERT v1f58(0x0), v1f58(0x0)

    Begin block 0x1f5c
    prev=[0x1f0e], succ=[0x1fa5]
    =================================
    0x1f5d: v1f5d(0x1fa5) = CONST 
    0x1f60: v1f60(0x2) = CONST 
    0x1f62: v1f62(0x0) = CONST 
    0x1f65: v1f65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f7a: v1f7a = AND v1f65(0xffffffffffffffffffffffffffffffffffffffff), v151b
    0x1f7b: v1f7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f90: v1f90 = AND v1f7b(0xffffffffffffffffffffffffffffffffffffffff), v1f7a
    0x1f92: MSTORE v1f62(0x0), v1f90
    0x1f93: v1f93(0x20) = CONST 
    0x1f95: v1f95(0x20) = ADD v1f93(0x20), v1f62(0x0)
    0x1f98: MSTORE v1f95(0x20), v1f60(0x2)
    0x1f99: v1f99(0x20) = CONST 
    0x1f9b: v1f9b(0x40) = ADD v1f99(0x20), v1f95(0x20)
    0x1f9c: v1f9c(0x0) = CONST 
    0x1f9e: v1f9e = SHA3 v1f9c(0x0), v1f9b(0x40)
    0x1f9f: v1f9f = SLOAD v1f9e
    0x1fa1: v1fa1(0x1ef5) = CONST 
    0x1fa4: v1fa4_0 = CALLPRIVATE v1fa1(0x1ef5), v1517arg0, v1f9f, v1f5d(0x1fa5)

    Begin block 0x1fa5
    prev=[0x1f5c], succ=[0x1ff4]
    =================================
    0x1fa6: v1fa6(0x2) = CONST 
    0x1fa8: v1fa8(0x0) = CONST 
    0x1fab: v1fab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fc0: v1fc0 = AND v1fab(0xffffffffffffffffffffffffffffffffffffffff), v151b
    0x1fc1: v1fc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fd6: v1fd6 = AND v1fc1(0xffffffffffffffffffffffffffffffffffffffff), v1fc0
    0x1fd8: MSTORE v1fa8(0x0), v1fd6
    0x1fd9: v1fd9(0x20) = CONST 
    0x1fdb: v1fdb(0x20) = ADD v1fd9(0x20), v1fa8(0x0)
    0x1fde: MSTORE v1fdb(0x20), v1fa6(0x2)
    0x1fdf: v1fdf(0x20) = CONST 
    0x1fe1: v1fe1(0x40) = ADD v1fdf(0x20), v1fdb(0x20)
    0x1fe2: v1fe2(0x0) = CONST 
    0x1fe4: v1fe4 = SHA3 v1fe2(0x0), v1fe1(0x40)
    0x1fe7: SSTORE v1fe4, v1fa4_0
    0x1fe9: v1fe9(0x1ff4) = CONST 
    0x1fec: v1fec(0x7) = CONST 
    0x1fee: v1fee = SLOAD v1fec(0x7)
    0x1ff0: v1ff0(0x1ef5) = CONST 
    0x1ff3: v1ff3_0 = CALLPRIVATE v1ff0(0x1ef5), v1517arg0, v1fee, v1fe9(0x1ff4)

    Begin block 0x1ff4
    prev=[0x1fa5], succ=[0x1521]
    =================================
    0x1ff5: v1ff5(0x7) = CONST 
    0x1ff9: SSTORE v1ff5(0x7), v1ff3_0
    0x1ffc: v1ffc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2011: v2011 = AND v1ffc(0xffffffffffffffffffffffffffffffffffffffff), v151b
    0x2012: v2012(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x2034: v2034(0x40) = CONST 
    0x2036: v2036 = MLOAD v2034(0x40)
    0x203a: MSTORE v2036, v1517arg0
    0x203b: v203b(0x20) = CONST 
    0x203d: v203d = ADD v203b(0x20), v2036
    0x2041: v2041(0x40) = CONST 
    0x2043: v2043 = MLOAD v2041(0x40)
    0x2046: v2046 = SUB v203d, v2043
    0x2048: LOG2 v2043, v2046, v2012(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v2011
    0x2049: v2049(0x0) = CONST 
    0x204b: v204b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2060: v2060(0x0) = AND v204b(0xffffffffffffffffffffffffffffffffffffffff), v2049(0x0)
    0x2062: v2062(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2077: v2077 = AND v2062(0xffffffffffffffffffffffffffffffffffffffff), v151b
    0x2078: v2078(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x209a: v209a(0x40) = CONST 
    0x209c: v209c = MLOAD v209a(0x40)
    0x20a0: MSTORE v209c, v1517arg0
    0x20a1: v20a1(0x20) = CONST 
    0x20a3: v20a3 = ADD v20a1(0x20), v209c
    0x20a7: v20a7(0x40) = CONST 
    0x20a9: v20a9 = MLOAD v20a7(0x40)
    0x20ac: v20ac = SUB v20a3, v20a9
    0x20ae: LOG3 v20a9, v20ac, v2078(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v2077, v2060(0x0)
    0x20b1: JUMP v1518(0x1521)

    Begin block 0x1521
    prev=[0x1ff4], succ=[]
    =================================
    0x1523: RETURNPRIVATE v1517arg1

}

function name()() public {
    Begin block 0x155
    prev=[], succ=[0x15d, 0x161]
    =================================
    0x156: v156 = CALLVALUE 
    0x158: v158 = ISZERO v156
    0x159: v159(0x161) = CONST 
    0x15c: JUMPI v159(0x161), v158

    Begin block 0x15d
    prev=[0x155], succ=[]
    =================================
    0x15d: v15d(0x0) = CONST 
    0x160: REVERT v15d(0x0), v15d(0x0)

    Begin block 0x161
    prev=[0x155], succ=[0x16a]
    =================================
    0x163: v163(0x16a) = CONST 
    0x166: v166(0xdaa) = CONST 
    0x169: v169_0, v169_1 = CALLPRIVATE v166(0xdaa), v163(0x16a)

    Begin block 0x16a
    prev=[0x161], succ=[0x18f]
    =================================
    0x16b: v16b(0x40) = CONST 
    0x16d: v16d = MLOAD v16b(0x40)
    0x170: v170(0x20) = CONST 
    0x172: v172 = ADD v170(0x20), v16d
    0x175: v175 = SUB v172, v16d
    0x177: MSTORE v16d, v175
    0x17b: v17b = MLOAD v169_0
    0x17d: MSTORE v172, v17b
    0x17e: v17e(0x20) = CONST 
    0x180: v180 = ADD v17e(0x20), v172
    0x184: v184 = MLOAD v169_0
    0x186: v186(0x20) = CONST 
    0x188: v188 = ADD v186(0x20), v169_0
    0x18d: v18d(0x0) = CONST 
    0x41da: v41da(0x18f) = CONST 
    0x41fa: JUMP v41da(0x18f)

    Begin block 0x18f
    prev=[0x16a, 0x198], succ=[0x198, 0x1aa]
    =================================
    0x18f_0x0: v18f_0 = PHI v18d(0x0), v1a3
    0x192: v192 = LT v18f_0, v184
    0x193: v193 = ISZERO v192
    0x194: v194(0x1aa) = CONST 
    0x197: JUMPI v194(0x1aa), v193

    Begin block 0x198
    prev=[0x18f], succ=[0x18f]
    =================================
    0x198_0x0: v198_0 = PHI v18d(0x0), v1a3
    0x19a: v19a = ADD v188, v198_0
    0x19b: v19b = MLOAD v19a
    0x19e: v19e = ADD v180, v198_0
    0x19f: MSTORE v19e, v19b
    0x1a0: v1a0(0x20) = CONST 
    0x1a3: v1a3 = ADD v198_0, v1a0(0x20)
    0x1a6: v1a6(0x18f) = CONST 
    0x1a9: JUMP v1a6(0x18f)

    Begin block 0x1aa
    prev=[0x18f], succ=[0x1be, 0x1d7]
    =================================
    0x1b3: v1b3 = ADD v184, v180
    0x1b5: v1b5(0x1f) = CONST 
    0x1b7: v1b7 = AND v1b5(0x1f), v184
    0x1b9: v1b9 = ISZERO v1b7
    0x1ba: v1ba(0x1d7) = CONST 
    0x1bd: JUMPI v1ba(0x1d7), v1b9

    Begin block 0x1be
    prev=[0x1aa], succ=[0x1d7]
    =================================
    0x1c0: v1c0 = SUB v1b3, v1b7
    0x1c2: v1c2 = MLOAD v1c0
    0x1c3: v1c3(0x1) = CONST 
    0x1c6: v1c6(0x20) = CONST 
    0x1c8: v1c8 = SUB v1c6(0x20), v1b7
    0x1c9: v1c9(0x100) = CONST 
    0x1cc: v1cc = EXP v1c9(0x100), v1c8
    0x1cd: v1cd = SUB v1cc, v1c3(0x1)
    0x1ce: v1ce = NOT v1cd
    0x1cf: v1cf = AND v1ce, v1c2
    0x1d1: MSTORE v1c0, v1cf
    0x1d2: v1d2(0x20) = CONST 
    0x1d4: v1d4 = ADD v1d2(0x20), v1c0
    0x4bda: v4bda(0x1d7) = CONST 
    0x4bfa: JUMP v4bda(0x1d7)

    Begin block 0x1d7
    prev=[0x1aa, 0x1be], succ=[]
    =================================
    0x1d7_0x1: v1d7_1 = PHI v1b3, v1d4
    0x1dd: v1dd(0x40) = CONST 
    0x1df: v1df = MLOAD v1dd(0x40)
    0x1e2: v1e2 = SUB v1d7_1, v1df
    0x1e4: RETURN v1df, v1e2

}

function 0x1903(v1903arg0) private {
    Begin block 0x1903
    prev=[], succ=[0x1953, 0x17462]
    =================================
    0x1904: v1904(0x4) = CONST 
    0x1907: v1907 = SLOAD v1904(0x4)
    0x1908: v1908(0x1) = CONST 
    0x190b: v190b(0x1) = CONST 
    0x190d: v190d = AND v190b(0x1), v1907
    0x190e: v190e = ISZERO v190d
    0x190f: v190f(0x100) = CONST 
    0x1912: v1912 = MUL v190f(0x100), v190e
    0x1913: v1913 = SUB v1912, v1908(0x1)
    0x1914: v1914 = AND v1913, v1907
    0x1915: v1915(0x2) = CONST 
    0x1918: v1918 = DIV v1914, v1915(0x2)
    0x191a: v191a(0x1f) = CONST 
    0x191c: v191c = ADD v191a(0x1f), v1918
    0x191d: v191d(0x20) = CONST 
    0x1921: v1921 = DIV v191c, v191d(0x20)
    0x1922: v1922 = MUL v1921, v191d(0x20)
    0x1923: v1923(0x20) = CONST 
    0x1925: v1925 = ADD v1923(0x20), v1922
    0x1926: v1926(0x40) = CONST 
    0x1928: v1928 = MLOAD v1926(0x40)
    0x192b: v192b = ADD v1928, v1925
    0x192c: v192c(0x40) = CONST 
    0x192e: MSTORE v192c(0x40), v192b
    0x1935: MSTORE v1928, v1918
    0x1936: v1936(0x20) = CONST 
    0x1938: v1938 = ADD v1936(0x20), v1928
    0x193b: v193b = SLOAD v1904(0x4)
    0x193c: v193c(0x1) = CONST 
    0x193f: v193f(0x1) = CONST 
    0x1941: v1941 = AND v193f(0x1), v193b
    0x1942: v1942 = ISZERO v1941
    0x1943: v1943(0x100) = CONST 
    0x1946: v1946 = MUL v1943(0x100), v1942
    0x1947: v1947 = SUB v1946, v193c(0x1)
    0x1948: v1948 = AND v1947, v193b
    0x1949: v1949(0x2) = CONST 
    0x194c: v194c = DIV v1948, v1949(0x2)
    0x194e: v194e = ISZERO v194c
    0x194f: v194f(0x17462) = CONST 
    0x1952: JUMPI v194f(0x17462), v194e

    Begin block 0x1953
    prev=[0x1903], succ=[0x195b, 0x196e]
    =================================
    0x1954: v1954(0x1f) = CONST 
    0x1956: v1956 = LT v1954(0x1f), v194c
    0x1957: v1957(0x196e) = CONST 
    0x195a: JUMPI v1957(0x196e), v1956

    Begin block 0x195b
    prev=[0x1953], succ=[0x17489]
    =================================
    0x195b: v195b(0x100) = CONST 
    0x1960: v1960 = SLOAD v1904(0x4)
    0x1961: v1961 = DIV v1960, v195b(0x100)
    0x1962: v1962 = MUL v1961, v195b(0x100)
    0x1964: MSTORE v1938, v1962
    0x1966: v1966(0x20) = CONST 
    0x1968: v1968 = ADD v1966(0x20), v1938
    0x196a: v196a(0x17489) = CONST 
    0x196d: JUMP v196a(0x17489)

    Begin block 0x17489
    prev=[0x195b], succ=[]
    =================================
    0x17490: RETURNPRIVATE v1903arg0, v1928, v1903arg0

    Begin block 0x196e
    prev=[0x1953], succ=[0x197c]
    =================================
    0x1970: v1970 = ADD v1938, v194c
    0x1973: v1973(0x0) = CONST 
    0x1975: MSTORE v1973(0x0), v1904(0x4)
    0x1976: v1976(0x20) = CONST 
    0x1978: v1978(0x0) = CONST 
    0x197a: v197a = SHA3 v1978(0x0), v1976(0x20)
    0xa5da: va5da(0x197c) = CONST 
    0xa5fa: JUMP va5da(0x197c)

    Begin block 0x197c
    prev=[0x196e, 0x197c], succ=[0x197c, 0x1990]
    =================================
    0x197c_0x0: v197c_0 = PHI v1938, v1988
    0x197c_0x1: v197c_1 = PHI v197a, v1984
    0x197e: v197e = SLOAD v197c_1
    0x1980: MSTORE v197c_0, v197e
    0x1982: v1982(0x1) = CONST 
    0x1984: v1984 = ADD v1982(0x1), v197c_1
    0x1986: v1986(0x20) = CONST 
    0x1988: v1988 = ADD v1986(0x20), v197c_0
    0x198b: v198b = GT v1970, v1988
    0x198c: v198c(0x197c) = CONST 
    0x198f: JUMPI v198c(0x197c), v198b

    Begin block 0x1990
    prev=[0x197c], succ=[0x174d5]
    =================================
    0x1992: v1992 = SUB v1988, v1970
    0x1993: v1993(0x1f) = CONST 
    0x1995: v1995 = AND v1993(0x1f), v1992
    0x1997: v1997 = ADD v1970, v1995
    0xafda: vafda(0x174d5) = CONST 
    0xaffa: JUMP vafda(0x174d5)

    Begin block 0x174d5
    prev=[0x1990], succ=[]
    =================================
    0x174dc: RETURNPRIVATE v1903arg0, v1928, v1903arg0

    Begin block 0x17462
    prev=[0x1903], succ=[]
    =================================
    0x17469: RETURNPRIVATE v1903arg0, v1928, v1903arg0

}

function direct_drop_withdraw_address()() public {
    Begin block 0x1e5
    prev=[], succ=[0x1ed, 0x1f1]
    =================================
    0x1e6: v1e6 = CALLVALUE 
    0x1e8: v1e8 = ISZERO v1e6
    0x1e9: v1e9(0x1f1) = CONST 
    0x1ec: JUMPI v1e9(0x1f1), v1e8

    Begin block 0x1ed
    prev=[0x1e5], succ=[]
    =================================
    0x1ed: v1ed(0x0) = CONST 
    0x1f0: REVERT v1ed(0x0), v1ed(0x0)

    Begin block 0x1f1
    prev=[0x1e5], succ=[0xe48]
    =================================
    0x1f3: v1f3(0x1fa) = CONST 
    0x1f6: v1f6(0xe48) = CONST 
    0x1f9: JUMP v1f6(0xe48)

    Begin block 0xe48
    prev=[0x1f1], succ=[0x1fa]
    =================================
    0xe49: ve49(0xc) = CONST 
    0xe4b: ve4b(0x0) = CONST 
    0xe4e: ve4e = SLOAD ve49(0xc)
    0xe50: ve50(0x100) = CONST 
    0xe53: ve53(0x1) = EXP ve50(0x100), ve4b(0x0)
    0xe55: ve55 = DIV ve4e, ve53(0x1)
    0xe56: ve56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe6b: ve6b = AND ve56(0xffffffffffffffffffffffffffffffffffffffff), ve55
    0xe6d: JUMP v1f3(0x1fa)

    Begin block 0x1fa
    prev=[0xe48], succ=[]
    =================================
    0x1fb: v1fb(0x40) = CONST 
    0x1fd: v1fd = MLOAD v1fb(0x40)
    0x200: v200(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x215: v215 = AND v200(0xffffffffffffffffffffffffffffffffffffffff), ve6b
    0x216: v216(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22b: v22b = AND v216(0xffffffffffffffffffffffffffffffffffffffff), v215
    0x22d: MSTORE v1fd, v22b
    0x22e: v22e(0x20) = CONST 
    0x230: v230 = ADD v22e(0x20), v1fd
    0x234: v234(0x40) = CONST 
    0x236: v236 = MLOAD v234(0x40)
    0x239: v239 = SUB v230, v236
    0x23b: RETURN v236, v239

}

function 0x1e8b(v1e8barg0, v1e8barg1, v1e8barg2) private {
    Begin block 0x1e8b
    prev=[], succ=[0x1e96, 0x1e9e]
    =================================
    0x1e8c: v1e8c(0x0) = CONST 
    0x1e90: v1e90 = EQ v1e8barg1, v1e8c(0x0)
    0x1e91: v1e91 = ISZERO v1e90
    0x1e92: v1e92(0x1e9e) = CONST 
    0x1e95: JUMPI v1e92(0x1e9e), v1e91

    Begin block 0x1e96
    prev=[0x1e8b], succ=[0x174b0]
    =================================
    0x1e96: v1e96(0x0) = CONST 
    0x1e9a: v1e9a(0x174b0) = CONST 
    0x1e9d: JUMP v1e9a(0x174b0)

    Begin block 0x174b0
    prev=[0x1e96], succ=[]
    =================================
    0x174b5: RETURNPRIVATE v1e8barg2, v1e96(0x0)

    Begin block 0x1e9e
    prev=[0x1e8b], succ=[0x1eae, 0x1eaf]
    =================================
    0x1ea1: v1ea1 = MUL v1e8barg1, v1e8barg0
    0x1ea8: v1ea8 = ISZERO v1e8barg1
    0x1ea9: v1ea9 = ISZERO v1ea8
    0x1eaa: v1eaa(0x1eaf) = CONST 
    0x1ead: JUMPI v1eaa(0x1eaf), v1ea9

    Begin block 0x1eae
    prev=[0x1e9e], succ=[]
    =================================
    0x1eae: THROW 

    Begin block 0x1eaf
    prev=[0x1e9e], succ=[0x1eb8, 0x1eb9]
    =================================
    0x1eb0: v1eb0 = DIV v1ea1, v1e8barg1
    0x1eb1: v1eb1 = EQ v1eb0, v1e8barg0
    0x1eb2: v1eb2 = ISZERO v1eb1
    0x1eb3: v1eb3 = ISZERO v1eb2
    0x1eb4: v1eb4(0x1eb9) = CONST 
    0x1eb7: JUMPI v1eb4(0x1eb9), v1eb3

    Begin block 0x1eb8
    prev=[0x1eaf], succ=[]
    =================================
    0x1eb8: THROW 

    Begin block 0x1eb9
    prev=[0x1eaf], succ=[0x17523]
    =================================
    0xb9da: vb9da(0x17523) = CONST 
    0xb9fa: JUMP vb9da(0x17523)

    Begin block 0x17523
    prev=[0x1eb9], succ=[]
    =================================
    0x17528: RETURNPRIVATE v1e8barg2, v1ea1

}

function 0x1ed9(v1ed9arg0, v1ed9arg1, v1ed9arg2) private {
    Begin block 0x1ed9
    prev=[], succ=[0x1eeb, 0x1eec]
    =================================
    0x1eda: v1eda(0x0) = CONST 
    0x1ede: v1ede = ADD v1ed9arg1, v1ed9arg0
    0x1ee3: v1ee3 = LT v1ede, v1ed9arg1
    0x1ee4: v1ee4 = ISZERO v1ee3
    0x1ee5: v1ee5 = ISZERO v1ee4
    0x1ee6: v1ee6 = ISZERO v1ee5
    0x1ee7: v1ee7(0x1eec) = CONST 
    0x1eea: JUMPI v1ee7(0x1eec), v1ee6

    Begin block 0x1eeb
    prev=[0x1ed9], succ=[]
    =================================
    0x1eeb: THROW 

    Begin block 0x1eec
    prev=[0x1ed9], succ=[]
    =================================
    0x1ef4: RETURNPRIVATE v1ed9arg2, v1ede

}

function 0x1ef5(v1ef5arg0, v1ef5arg1, v1ef5arg2) private {
    Begin block 0x1ef5
    prev=[], succ=[0x1f02, 0x1f03]
    =================================
    0x1ef6: v1ef6(0x0) = CONST 
    0x1efa: v1efa = GT v1ef5arg0, v1ef5arg1
    0x1efb: v1efb = ISZERO v1efa
    0x1efc: v1efc = ISZERO v1efb
    0x1efd: v1efd = ISZERO v1efc
    0x1efe: v1efe(0x1f03) = CONST 
    0x1f01: JUMPI v1efe(0x1f03), v1efd

    Begin block 0x1f02
    prev=[0x1ef5], succ=[]
    =================================
    0x1f02: THROW 

    Begin block 0x1f03
    prev=[0x1ef5], succ=[]
    =================================
    0x1f06: v1f06 = SUB v1ef5arg1, v1ef5arg0
    0x1f0d: RETURNPRIVATE v1ef5arg2, v1f06

}

function approve(address,uint256)() public {
    Begin block 0x23c
    prev=[], succ=[0x244, 0x248]
    =================================
    0x23d: v23d = CALLVALUE 
    0x23f: v23f = ISZERO v23d
    0x240: v240(0x248) = CONST 
    0x243: JUMPI v240(0x248), v23f

    Begin block 0x244
    prev=[0x23c], succ=[]
    =================================
    0x244: v244(0x0) = CONST 
    0x247: REVERT v244(0x0), v244(0x0)

    Begin block 0x248
    prev=[0x23c], succ=[0xe6e]
    =================================
    0x24a: v24a(0x287) = CONST 
    0x24d: v24d(0x4) = CONST 
    0x250: v250 = CALLDATASIZE 
    0x251: v251 = SUB v250, v24d(0x4)
    0x253: v253 = ADD v24d(0x4), v251
    0x257: v257 = CALLDATALOAD v24d(0x4)
    0x258: v258(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26d: v26d = AND v258(0xffffffffffffffffffffffffffffffffffffffff), v257
    0x26f: v26f(0x20) = CONST 
    0x271: v271(0x24) = ADD v26f(0x20), v24d(0x4)
    0x277: v277 = CALLDATALOAD v271(0x24)
    0x279: v279(0x20) = CONST 
    0x27b: v27b(0x44) = ADD v279(0x20), v271(0x24)
    0x283: v283(0xe6e) = CONST 
    0x286: JUMP v283(0xe6e)

    Begin block 0xe6e
    prev=[0x248], succ=[0x287]
    =================================
    0xe6f: ve6f(0x0) = CONST 
    0xe72: ve72(0x8) = CONST 
    0xe74: ve74(0x0) = CONST 
    0xe76: ve76 = CALLER 
    0xe77: ve77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe8c: ve8c = AND ve77(0xffffffffffffffffffffffffffffffffffffffff), ve76
    0xe8d: ve8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea2: vea2 = AND ve8d(0xffffffffffffffffffffffffffffffffffffffff), ve8c
    0xea4: MSTORE ve74(0x0), vea2
    0xea5: vea5(0x20) = CONST 
    0xea7: vea7(0x20) = ADD vea5(0x20), ve74(0x0)
    0xeaa: MSTORE vea7(0x20), ve72(0x8)
    0xeab: veab(0x20) = CONST 
    0xead: vead(0x40) = ADD veab(0x20), vea7(0x20)
    0xeae: veae(0x0) = CONST 
    0xeb0: veb0 = SHA3 veae(0x0), vead(0x40)
    0xeb1: veb1(0x0) = CONST 
    0xeb4: veb4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec9: vec9 = AND veb4(0xffffffffffffffffffffffffffffffffffffffff), v26d
    0xeca: veca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xedf: vedf = AND veca(0xffffffffffffffffffffffffffffffffffffffff), vec9
    0xee1: MSTORE veb1(0x0), vedf
    0xee2: vee2(0x20) = CONST 
    0xee4: vee4(0x20) = ADD vee2(0x20), veb1(0x0)
    0xee7: MSTORE vee4(0x20), veb0
    0xee8: vee8(0x20) = CONST 
    0xeea: veea(0x40) = ADD vee8(0x20), vee4(0x20)
    0xeeb: veeb(0x0) = CONST 
    0xeed: veed = SHA3 veeb(0x0), veea(0x40)
    0xef0: SSTORE veed, v277
    0xef3: vef3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf08: vf08 = AND vef3(0xffffffffffffffffffffffffffffffffffffffff), v26d
    0xf09: vf09 = CALLER 
    0xf0a: vf0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1f: vf1f = AND vf0a(0xffffffffffffffffffffffffffffffffffffffff), vf09
    0xf20: vf20(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xf42: vf42(0x40) = CONST 
    0xf44: vf44 = MLOAD vf42(0x40)
    0xf48: MSTORE vf44, v277
    0xf49: vf49(0x20) = CONST 
    0xf4b: vf4b = ADD vf49(0x20), vf44
    0xf4f: vf4f(0x40) = CONST 
    0xf51: vf51 = MLOAD vf4f(0x40)
    0xf54: vf54 = SUB vf4b, vf51
    0xf56: LOG3 vf51, vf54, vf20(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vf1f, vf08
    0xf57: vf57(0x1) = CONST 
    0xf5f: JUMP v24a(0x287)

    Begin block 0x287
    prev=[0xe6e], succ=[]
    =================================
    0x288: v288(0x40) = CONST 
    0x28a: v28a = MLOAD v288(0x40)
    0x28d: v28d = ISZERO vf57(0x1)
    0x28e: v28e = ISZERO v28d
    0x28f: v28f = ISZERO v28e
    0x290: v290 = ISZERO v28f
    0x292: MSTORE v28a, v290
    0x293: v293(0x20) = CONST 
    0x295: v295 = ADD v293(0x20), v28a
    0x299: v299(0x40) = CONST 
    0x29b: v29b = MLOAD v299(0x40)
    0x29e: v29e = SUB v295, v29b
    0x2a0: RETURN v29b, v29e

}

function withDraw()() public {
    Begin block 0x2a1
    prev=[], succ=[0x2a9, 0x2ad]
    =================================
    0x2a2: v2a2 = CALLVALUE 
    0x2a4: v2a4 = ISZERO v2a2
    0x2a5: v2a5(0x2ad) = CONST 
    0x2a8: JUMPI v2a5(0x2ad), v2a4

    Begin block 0x2a9
    prev=[0x2a1], succ=[]
    =================================
    0x2a9: v2a9(0x0) = CONST 
    0x2ac: REVERT v2a9(0x0), v2a9(0x0)

    Begin block 0x2ad
    prev=[0x2a1], succ=[0x2b6]
    =================================
    0x2af: v2af(0x2b6) = CONST 
    0x2b2: v2b2(0xf60) = CONST 
    0x2b5: CALLPRIVATE v2b2(0xf60), v2af(0x2b6)

    Begin block 0x2b6
    prev=[0x2ad], succ=[]
    =================================
    0x2b7: STOP 

}

function totalSupply()() public {
    Begin block 0x2b8
    prev=[], succ=[0x2c0, 0x2c4]
    =================================
    0x2b9: v2b9 = CALLVALUE 
    0x2bb: v2bb = ISZERO v2b9
    0x2bc: v2bc(0x2c4) = CONST 
    0x2bf: JUMPI v2bc(0x2c4), v2bb

    Begin block 0x2c0
    prev=[0x2b8], succ=[]
    =================================
    0x2c0: v2c0(0x0) = CONST 
    0x2c3: REVERT v2c0(0x0), v2c0(0x0)

    Begin block 0x2c4
    prev=[0x2b8], succ=[0x10bb]
    =================================
    0x2c6: v2c6(0x2cd) = CONST 
    0x2c9: v2c9(0x10bb) = CONST 
    0x2cc: JUMP v2c9(0x10bb)

    Begin block 0x10bb
    prev=[0x2c4], succ=[0x2cd]
    =================================
    0x10bc: v10bc(0x7) = CONST 
    0x10be: v10be = SLOAD v10bc(0x7)
    0x10c0: JUMP v2c6(0x2cd)

    Begin block 0x2cd
    prev=[0x10bb], succ=[]
    =================================
    0x2ce: v2ce(0x40) = CONST 
    0x2d0: v2d0 = MLOAD v2ce(0x40)
    0x2d4: MSTORE v2d0, v10be
    0x2d5: v2d5(0x20) = CONST 
    0x2d7: v2d7 = ADD v2d5(0x20), v2d0
    0x2db: v2db(0x40) = CONST 
    0x2dd: v2dd = MLOAD v2db(0x40)
    0x2e0: v2e0 = SUB v2d7, v2dd
    0x2e2: RETURN v2dd, v2e0

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2e3
    prev=[], succ=[0x2eb, 0x2ef]
    =================================
    0x2e4: v2e4 = CALLVALUE 
    0x2e6: v2e6 = ISZERO v2e4
    0x2e7: v2e7(0x2ef) = CONST 
    0x2ea: JUMPI v2e7(0x2ef), v2e6

    Begin block 0x2eb
    prev=[0x2e3], succ=[]
    =================================
    0x2eb: v2eb(0x0) = CONST 
    0x2ee: REVERT v2eb(0x0), v2eb(0x0)

    Begin block 0x2ef
    prev=[0x2e3], succ=[0x10c1]
    =================================
    0x2f1: v2f1(0x34e) = CONST 
    0x2f4: v2f4(0x4) = CONST 
    0x2f7: v2f7 = CALLDATASIZE 
    0x2f8: v2f8 = SUB v2f7, v2f4(0x4)
    0x2fa: v2fa = ADD v2f4(0x4), v2f8
    0x2fe: v2fe = CALLDATALOAD v2f4(0x4)
    0x2ff: v2ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x314: v314 = AND v2ff(0xffffffffffffffffffffffffffffffffffffffff), v2fe
    0x316: v316(0x20) = CONST 
    0x318: v318(0x24) = ADD v316(0x20), v2f4(0x4)
    0x31e: v31e = CALLDATALOAD v318(0x24)
    0x31f: v31f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x334: v334 = AND v31f(0xffffffffffffffffffffffffffffffffffffffff), v31e
    0x336: v336(0x20) = CONST 
    0x338: v338(0x44) = ADD v336(0x20), v318(0x24)
    0x33e: v33e = CALLDATALOAD v338(0x44)
    0x340: v340(0x20) = CONST 
    0x342: v342(0x64) = ADD v340(0x20), v338(0x44)
    0x34a: v34a(0x10c1) = CONST 
    0x34d: JUMP v34a(0x10c1)

    Begin block 0x10c1
    prev=[0x2ef], succ=[0x10fa, 0x10fe]
    =================================
    0x10c2: v10c2(0x0) = CONST 
    0x10c5: v10c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10da: v10da(0x0) = AND v10c5(0xffffffffffffffffffffffffffffffffffffffff), v10c2(0x0)
    0x10dc: v10dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f1: v10f1 = AND v10dc(0xffffffffffffffffffffffffffffffffffffffff), v334
    0x10f2: v10f2 = EQ v10f1, v10da(0x0)
    0x10f3: v10f3 = ISZERO v10f2
    0x10f4: v10f4 = ISZERO v10f3
    0x10f5: v10f5 = ISZERO v10f4
    0x10f6: v10f6(0x10fe) = CONST 
    0x10f9: JUMPI v10f6(0x10fe), v10f5

    Begin block 0x10fa
    prev=[0x10c1], succ=[]
    =================================
    0x10fa: v10fa(0x0) = CONST 
    0x10fd: REVERT v10fa(0x0), v10fa(0x0)

    Begin block 0x10fe
    prev=[0x10c1], succ=[0x1148, 0x114c]
    =================================
    0x10ff: v10ff(0x2) = CONST 
    0x1101: v1101(0x0) = CONST 
    0x1104: v1104(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1119: v1119 = AND v1104(0xffffffffffffffffffffffffffffffffffffffff), v314
    0x111a: v111a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x112f: v112f = AND v111a(0xffffffffffffffffffffffffffffffffffffffff), v1119
    0x1131: MSTORE v1101(0x0), v112f
    0x1132: v1132(0x20) = CONST 
    0x1134: v1134(0x20) = ADD v1132(0x20), v1101(0x0)
    0x1137: MSTORE v1134(0x20), v10ff(0x2)
    0x1138: v1138(0x20) = CONST 
    0x113a: v113a(0x40) = ADD v1138(0x20), v1134(0x20)
    0x113b: v113b(0x0) = CONST 
    0x113d: v113d = SHA3 v113b(0x0), v113a(0x40)
    0x113e: v113e = SLOAD v113d
    0x1140: v1140 = GT v33e, v113e
    0x1141: v1141 = ISZERO v1140
    0x1142: v1142 = ISZERO v1141
    0x1143: v1143 = ISZERO v1142
    0x1144: v1144(0x114c) = CONST 
    0x1147: JUMPI v1144(0x114c), v1143

    Begin block 0x1148
    prev=[0x10fe], succ=[]
    =================================
    0x1148: v1148(0x0) = CONST 
    0x114b: REVERT v1148(0x0), v1148(0x0)

    Begin block 0x114c
    prev=[0x10fe], succ=[0x11d3, 0x11d7]
    =================================
    0x114d: v114d(0x8) = CONST 
    0x114f: v114f(0x0) = CONST 
    0x1152: v1152(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1167: v1167 = AND v1152(0xffffffffffffffffffffffffffffffffffffffff), v314
    0x1168: v1168(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117d: v117d = AND v1168(0xffffffffffffffffffffffffffffffffffffffff), v1167
    0x117f: MSTORE v114f(0x0), v117d
    0x1180: v1180(0x20) = CONST 
    0x1182: v1182(0x20) = ADD v1180(0x20), v114f(0x0)
    0x1185: MSTORE v1182(0x20), v114d(0x8)
    0x1186: v1186(0x20) = CONST 
    0x1188: v1188(0x40) = ADD v1186(0x20), v1182(0x20)
    0x1189: v1189(0x0) = CONST 
    0x118b: v118b = SHA3 v1189(0x0), v1188(0x40)
    0x118c: v118c(0x0) = CONST 
    0x118e: v118e = CALLER 
    0x118f: v118f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a4: v11a4 = AND v118f(0xffffffffffffffffffffffffffffffffffffffff), v118e
    0x11a5: v11a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ba: v11ba = AND v11a5(0xffffffffffffffffffffffffffffffffffffffff), v11a4
    0x11bc: MSTORE v118c(0x0), v11ba
    0x11bd: v11bd(0x20) = CONST 
    0x11bf: v11bf(0x20) = ADD v11bd(0x20), v118c(0x0)
    0x11c2: MSTORE v11bf(0x20), v118b
    0x11c3: v11c3(0x20) = CONST 
    0x11c5: v11c5(0x40) = ADD v11c3(0x20), v11bf(0x20)
    0x11c6: v11c6(0x0) = CONST 
    0x11c8: v11c8 = SHA3 v11c6(0x0), v11c5(0x40)
    0x11c9: v11c9 = SLOAD v11c8
    0x11cb: v11cb = GT v33e, v11c9
    0x11cc: v11cc = ISZERO v11cb
    0x11cd: v11cd = ISZERO v11cc
    0x11ce: v11ce = ISZERO v11cd
    0x11cf: v11cf(0x11d7) = CONST 
    0x11d2: JUMPI v11cf(0x11d7), v11ce

    Begin block 0x11d3
    prev=[0x114c], succ=[]
    =================================
    0x11d3: v11d3(0x0) = CONST 
    0x11d6: REVERT v11d3(0x0), v11d3(0x0)

    Begin block 0x11d7
    prev=[0x114c], succ=[0x1220]
    =================================
    0x11d8: v11d8(0x1220) = CONST 
    0x11db: v11db(0x2) = CONST 
    0x11dd: v11dd(0x0) = CONST 
    0x11e0: v11e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f5: v11f5 = AND v11e0(0xffffffffffffffffffffffffffffffffffffffff), v314
    0x11f6: v11f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120b: v120b = AND v11f6(0xffffffffffffffffffffffffffffffffffffffff), v11f5
    0x120d: MSTORE v11dd(0x0), v120b
    0x120e: v120e(0x20) = CONST 
    0x1210: v1210(0x20) = ADD v120e(0x20), v11dd(0x0)
    0x1213: MSTORE v1210(0x20), v11db(0x2)
    0x1214: v1214(0x20) = CONST 
    0x1216: v1216(0x40) = ADD v1214(0x20), v1210(0x20)
    0x1217: v1217(0x0) = CONST 
    0x1219: v1219 = SHA3 v1217(0x0), v1216(0x40)
    0x121a: v121a = SLOAD v1219
    0x121c: v121c(0x1ef5) = CONST 
    0x121f: v121f_0 = CALLPRIVATE v121c(0x1ef5), v33e, v121a, v11d8(0x1220)

    Begin block 0x1220
    prev=[0x11d7], succ=[0x12ac]
    =================================
    0x1221: v1221(0x2) = CONST 
    0x1223: v1223(0x0) = CONST 
    0x1226: v1226(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123b: v123b = AND v1226(0xffffffffffffffffffffffffffffffffffffffff), v314
    0x123c: v123c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1251: v1251 = AND v123c(0xffffffffffffffffffffffffffffffffffffffff), v123b
    0x1253: MSTORE v1223(0x0), v1251
    0x1254: v1254(0x20) = CONST 
    0x1256: v1256(0x20) = ADD v1254(0x20), v1223(0x0)
    0x1259: MSTORE v1256(0x20), v1221(0x2)
    0x125a: v125a(0x20) = CONST 
    0x125c: v125c(0x40) = ADD v125a(0x20), v1256(0x20)
    0x125d: v125d(0x0) = CONST 
    0x125f: v125f = SHA3 v125d(0x0), v125c(0x40)
    0x1262: SSTORE v125f, v121f_0
    0x1264: v1264(0x12ac) = CONST 
    0x1267: v1267(0x2) = CONST 
    0x1269: v1269(0x0) = CONST 
    0x126c: v126c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1281: v1281 = AND v126c(0xffffffffffffffffffffffffffffffffffffffff), v334
    0x1282: v1282(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1297: v1297 = AND v1282(0xffffffffffffffffffffffffffffffffffffffff), v1281
    0x1299: MSTORE v1269(0x0), v1297
    0x129a: v129a(0x20) = CONST 
    0x129c: v129c(0x20) = ADD v129a(0x20), v1269(0x0)
    0x129f: MSTORE v129c(0x20), v1267(0x2)
    0x12a0: v12a0(0x20) = CONST 
    0x12a2: v12a2(0x40) = ADD v12a0(0x20), v129c(0x20)
    0x12a3: v12a3(0x0) = CONST 
    0x12a5: v12a5 = SHA3 v12a3(0x0), v12a2(0x40)
    0x12a6: v12a6 = SLOAD v12a5
    0x12a8: v12a8(0x1ed9) = CONST 
    0x12ab: v12ab_0 = CALLPRIVATE v12a8(0x1ed9), v33e, v12a6, v1264(0x12ac)

    Begin block 0x12ac
    prev=[0x1220], succ=[0x1375]
    =================================
    0x12ad: v12ad(0x2) = CONST 
    0x12af: v12af(0x0) = CONST 
    0x12b2: v12b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c7: v12c7 = AND v12b2(0xffffffffffffffffffffffffffffffffffffffff), v334
    0x12c8: v12c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12dd: v12dd = AND v12c8(0xffffffffffffffffffffffffffffffffffffffff), v12c7
    0x12df: MSTORE v12af(0x0), v12dd
    0x12e0: v12e0(0x20) = CONST 
    0x12e2: v12e2(0x20) = ADD v12e0(0x20), v12af(0x0)
    0x12e5: MSTORE v12e2(0x20), v12ad(0x2)
    0x12e6: v12e6(0x20) = CONST 
    0x12e8: v12e8(0x40) = ADD v12e6(0x20), v12e2(0x20)
    0x12e9: v12e9(0x0) = CONST 
    0x12eb: v12eb = SHA3 v12e9(0x0), v12e8(0x40)
    0x12ee: SSTORE v12eb, v12ab_0
    0x12f0: v12f0(0x1375) = CONST 
    0x12f3: v12f3(0x8) = CONST 
    0x12f5: v12f5(0x0) = CONST 
    0x12f8: v12f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x130d: v130d = AND v12f8(0xffffffffffffffffffffffffffffffffffffffff), v314
    0x130e: v130e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1323: v1323 = AND v130e(0xffffffffffffffffffffffffffffffffffffffff), v130d
    0x1325: MSTORE v12f5(0x0), v1323
    0x1326: v1326(0x20) = CONST 
    0x1328: v1328(0x20) = ADD v1326(0x20), v12f5(0x0)
    0x132b: MSTORE v1328(0x20), v12f3(0x8)
    0x132c: v132c(0x20) = CONST 
    0x132e: v132e(0x40) = ADD v132c(0x20), v1328(0x20)
    0x132f: v132f(0x0) = CONST 
    0x1331: v1331 = SHA3 v132f(0x0), v132e(0x40)
    0x1332: v1332(0x0) = CONST 
    0x1334: v1334 = CALLER 
    0x1335: v1335(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x134a: v134a = AND v1335(0xffffffffffffffffffffffffffffffffffffffff), v1334
    0x134b: v134b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1360: v1360 = AND v134b(0xffffffffffffffffffffffffffffffffffffffff), v134a
    0x1362: MSTORE v1332(0x0), v1360
    0x1363: v1363(0x20) = CONST 
    0x1365: v1365(0x20) = ADD v1363(0x20), v1332(0x0)
    0x1368: MSTORE v1365(0x20), v1331
    0x1369: v1369(0x20) = CONST 
    0x136b: v136b(0x40) = ADD v1369(0x20), v1365(0x20)
    0x136c: v136c(0x0) = CONST 
    0x136e: v136e = SHA3 v136c(0x0), v136b(0x40)
    0x136f: v136f = SLOAD v136e
    0x1371: v1371(0x1ef5) = CONST 
    0x1374: v1374_0 = CALLPRIVATE v1371(0x1ef5), v33e, v136f, v12f0(0x1375)

    Begin block 0x1375
    prev=[0x12ac], succ=[0x34e]
    =================================
    0x1376: v1376(0x8) = CONST 
    0x1378: v1378(0x0) = CONST 
    0x137b: v137b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1390: v1390 = AND v137b(0xffffffffffffffffffffffffffffffffffffffff), v314
    0x1391: v1391(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a6: v13a6 = AND v1391(0xffffffffffffffffffffffffffffffffffffffff), v1390
    0x13a8: MSTORE v1378(0x0), v13a6
    0x13a9: v13a9(0x20) = CONST 
    0x13ab: v13ab(0x20) = ADD v13a9(0x20), v1378(0x0)
    0x13ae: MSTORE v13ab(0x20), v1376(0x8)
    0x13af: v13af(0x20) = CONST 
    0x13b1: v13b1(0x40) = ADD v13af(0x20), v13ab(0x20)
    0x13b2: v13b2(0x0) = CONST 
    0x13b4: v13b4 = SHA3 v13b2(0x0), v13b1(0x40)
    0x13b5: v13b5(0x0) = CONST 
    0x13b7: v13b7 = CALLER 
    0x13b8: v13b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13cd: v13cd = AND v13b8(0xffffffffffffffffffffffffffffffffffffffff), v13b7
    0x13ce: v13ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e3: v13e3 = AND v13ce(0xffffffffffffffffffffffffffffffffffffffff), v13cd
    0x13e5: MSTORE v13b5(0x0), v13e3
    0x13e6: v13e6(0x20) = CONST 
    0x13e8: v13e8(0x20) = ADD v13e6(0x20), v13b5(0x0)
    0x13eb: MSTORE v13e8(0x20), v13b4
    0x13ec: v13ec(0x20) = CONST 
    0x13ee: v13ee(0x40) = ADD v13ec(0x20), v13e8(0x20)
    0x13ef: v13ef(0x0) = CONST 
    0x13f1: v13f1 = SHA3 v13ef(0x0), v13ee(0x40)
    0x13f4: SSTORE v13f1, v1374_0
    0x13f7: v13f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x140c: v140c = AND v13f7(0xffffffffffffffffffffffffffffffffffffffff), v334
    0x140e: v140e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1423: v1423 = AND v140e(0xffffffffffffffffffffffffffffffffffffffff), v314
    0x1424: v1424(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1446: v1446(0x40) = CONST 
    0x1448: v1448 = MLOAD v1446(0x40)
    0x144c: MSTORE v1448, v33e
    0x144d: v144d(0x20) = CONST 
    0x144f: v144f = ADD v144d(0x20), v1448
    0x1453: v1453(0x40) = CONST 
    0x1455: v1455 = MLOAD v1453(0x40)
    0x1458: v1458 = SUB v144f, v1455
    0x145a: LOG3 v1455, v1458, v1424(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1423, v140c
    0x145b: v145b(0x1) = CONST 
    0x1464: JUMP v2f1(0x34e)

    Begin block 0x34e
    prev=[0x1375], succ=[]
    =================================
    0x34f: v34f(0x40) = CONST 
    0x351: v351 = MLOAD v34f(0x40)
    0x354: v354 = ISZERO v145b(0x1)
    0x355: v355 = ISZERO v354
    0x356: v356 = ISZERO v355
    0x357: v357 = ISZERO v356
    0x359: MSTORE v351, v357
    0x35a: v35a(0x20) = CONST 
    0x35c: v35c = ADD v35a(0x20), v351
    0x360: v360(0x40) = CONST 
    0x362: v362 = MLOAD v360(0x40)
    0x365: v365 = SUB v35c, v362
    0x367: RETURN v362, v365

}

function decimals()() public {
    Begin block 0x368
    prev=[], succ=[0x370, 0x374]
    =================================
    0x369: v369 = CALLVALUE 
    0x36b: v36b = ISZERO v369
    0x36c: v36c(0x374) = CONST 
    0x36f: JUMPI v36c(0x374), v36b

    Begin block 0x370
    prev=[0x368], succ=[]
    =================================
    0x370: v370(0x0) = CONST 
    0x373: REVERT v370(0x0), v370(0x0)

    Begin block 0x374
    prev=[0x368], succ=[0x1465]
    =================================
    0x376: v376(0x37d) = CONST 
    0x379: v379(0x1465) = CONST 
    0x37c: JUMP v379(0x1465)

    Begin block 0x1465
    prev=[0x374], succ=[0x37d]
    =================================
    0x1466: v1466(0x5) = CONST 
    0x1468: v1468(0x0) = CONST 
    0x146b: v146b = SLOAD v1466(0x5)
    0x146d: v146d(0x100) = CONST 
    0x1470: v1470(0x1) = EXP v146d(0x100), v1468(0x0)
    0x1472: v1472 = DIV v146b, v1470(0x1)
    0x1473: v1473(0xff) = CONST 
    0x1475: v1475 = AND v1473(0xff), v1472
    0x1477: JUMP v376(0x37d)

    Begin block 0x37d
    prev=[0x1465], succ=[]
    =================================
    0x37e: v37e(0x40) = CONST 
    0x380: v380 = MLOAD v37e(0x40)
    0x383: v383(0xff) = CONST 
    0x385: v385 = AND v383(0xff), v1475
    0x386: v386(0xff) = CONST 
    0x388: v388 = AND v386(0xff), v385
    0x38a: MSTORE v380, v388
    0x38b: v38b(0x20) = CONST 
    0x38d: v38d = ADD v38b(0x20), v380
    0x391: v391(0x40) = CONST 
    0x393: v393 = MLOAD v391(0x40)
    0x396: v396 = SUB v38d, v393
    0x398: RETURN v393, v396

}

function direct_drop_rate()() public {
    Begin block 0x399
    prev=[], succ=[0x3a1, 0x3a5]
    =================================
    0x39a: v39a = CALLVALUE 
    0x39c: v39c = ISZERO v39a
    0x39d: v39d(0x3a5) = CONST 
    0x3a0: JUMPI v39d(0x3a5), v39c

    Begin block 0x3a1
    prev=[0x399], succ=[]
    =================================
    0x3a1: v3a1(0x0) = CONST 
    0x3a4: REVERT v3a1(0x0), v3a1(0x0)

    Begin block 0x3a5
    prev=[0x399], succ=[0x1478]
    =================================
    0x3a7: v3a7(0x3ae) = CONST 
    0x3aa: v3aa(0x1478) = CONST 
    0x3ad: JUMP v3aa(0x1478)

    Begin block 0x1478
    prev=[0x3a5], succ=[0x3ae]
    =================================
    0x1479: v1479(0xa) = CONST 
    0x147b: v147b = SLOAD v1479(0xa)
    0x147d: JUMP v3a7(0x3ae)

    Begin block 0x3ae
    prev=[0x1478], succ=[]
    =================================
    0x3af: v3af(0x40) = CONST 
    0x3b1: v3b1 = MLOAD v3af(0x40)
    0x3b5: MSTORE v3b1, v147b
    0x3b6: v3b6(0x20) = CONST 
    0x3b8: v3b8 = ADD v3b6(0x20), v3b1
    0x3bc: v3bc(0x40) = CONST 
    0x3be: v3be = MLOAD v3bc(0x40)
    0x3c1: v3c1 = SUB v3b8, v3be
    0x3c3: RETURN v3be, v3c1

}

function direct_drop_range_end()() public {
    Begin block 0x3c4
    prev=[], succ=[0x3cc, 0x3d0]
    =================================
    0x3c5: v3c5 = CALLVALUE 
    0x3c7: v3c7 = ISZERO v3c5
    0x3c8: v3c8(0x3d0) = CONST 
    0x3cb: JUMPI v3c8(0x3d0), v3c7

    Begin block 0x3cc
    prev=[0x3c4], succ=[]
    =================================
    0x3cc: v3cc(0x0) = CONST 
    0x3cf: REVERT v3cc(0x0), v3cc(0x0)

    Begin block 0x3d0
    prev=[0x3c4], succ=[0x147e]
    =================================
    0x3d2: v3d2(0x3d9) = CONST 
    0x3d5: v3d5(0x147e) = CONST 
    0x3d8: JUMP v3d5(0x147e)

    Begin block 0x147e
    prev=[0x3d0], succ=[0x3d9]
    =================================
    0x147f: v147f(0xe) = CONST 
    0x1481: v1481 = SLOAD v147f(0xe)
    0x1483: JUMP v3d2(0x3d9)

    Begin block 0x3d9
    prev=[0x147e], succ=[]
    =================================
    0x3da: v3da(0x40) = CONST 
    0x3dc: v3dc = MLOAD v3da(0x40)
    0x3e0: MSTORE v3dc, v1481
    0x3e1: v3e1(0x20) = CONST 
    0x3e3: v3e3 = ADD v3e1(0x20), v3dc
    0x3e7: v3e7(0x40) = CONST 
    0x3e9: v3e9 = MLOAD v3e7(0x40)
    0x3ec: v3ec = SUB v3e3, v3e9
    0x3ee: RETURN v3e9, v3ec

}

function direct_drop_switch()() public {
    Begin block 0x3ef
    prev=[], succ=[0x3f7, 0x3fb]
    =================================
    0x3f0: v3f0 = CALLVALUE 
    0x3f2: v3f2 = ISZERO v3f0
    0x3f3: v3f3(0x3fb) = CONST 
    0x3f6: JUMPI v3f3(0x3fb), v3f2

    Begin block 0x3f7
    prev=[0x3ef], succ=[]
    =================================
    0x3f7: v3f7(0x0) = CONST 
    0x3fa: REVERT v3f7(0x0), v3f7(0x0)

    Begin block 0x3fb
    prev=[0x3ef], succ=[0x1484]
    =================================
    0x3fd: v3fd(0x404) = CONST 
    0x400: v400(0x1484) = CONST 
    0x403: JUMP v400(0x1484)

    Begin block 0x1484
    prev=[0x3fb], succ=[0x404]
    =================================
    0x1485: v1485(0x9) = CONST 
    0x1487: v1487(0x0) = CONST 
    0x148a: v148a = SLOAD v1485(0x9)
    0x148c: v148c(0x100) = CONST 
    0x148f: v148f(0x1) = EXP v148c(0x100), v1487(0x0)
    0x1491: v1491 = DIV v148a, v148f(0x1)
    0x1492: v1492(0xff) = CONST 
    0x1494: v1494 = AND v1492(0xff), v1491
    0x1496: JUMP v3fd(0x404)

    Begin block 0x404
    prev=[0x1484], succ=[]
    =================================
    0x405: v405(0x40) = CONST 
    0x407: v407 = MLOAD v405(0x40)
    0x40a: v40a = ISZERO v1494
    0x40b: v40b = ISZERO v40a
    0x40c: v40c = ISZERO v40b
    0x40d: v40d = ISZERO v40c
    0x40f: MSTORE v407, v40d
    0x410: v410(0x20) = CONST 
    0x412: v412 = ADD v410(0x20), v407
    0x416: v416(0x40) = CONST 
    0x418: v418 = MLOAD v416(0x40)
    0x41b: v41b = SUB v412, v418
    0x41d: RETURN v418, v41b

}

function setDirectDrop(bool)() public {
    Begin block 0x41e
    prev=[], succ=[0x426, 0x42a]
    =================================
    0x41f: v41f = CALLVALUE 
    0x421: v421 = ISZERO v41f
    0x422: v422(0x42a) = CONST 
    0x425: JUMPI v422(0x42a), v421

    Begin block 0x426
    prev=[0x41e], succ=[]
    =================================
    0x426: v426(0x0) = CONST 
    0x429: REVERT v426(0x0), v426(0x0)

    Begin block 0x42a
    prev=[0x41e], succ=[0x1497]
    =================================
    0x42c: v42c(0x44b) = CONST 
    0x42f: v42f(0x4) = CONST 
    0x432: v432 = CALLDATASIZE 
    0x433: v433 = SUB v432, v42f(0x4)
    0x435: v435 = ADD v42f(0x4), v433
    0x439: v439 = CALLDATALOAD v42f(0x4)
    0x43a: v43a = ISZERO v439
    0x43b: v43b = ISZERO v43a
    0x43d: v43d(0x20) = CONST 
    0x43f: v43f(0x24) = ADD v43d(0x20), v42f(0x4)
    0x447: v447(0x1497) = CONST 
    0x44a: JUMP v447(0x1497)

    Begin block 0x1497
    prev=[0x42a], succ=[0x14f0, 0x14f4]
    =================================
    0x1498: v1498(0x0) = CONST 
    0x149b: v149b(0x0) = CONST 
    0x149e: v149e = SLOAD v1498(0x0)
    0x14a0: v14a0(0x100) = CONST 
    0x14a3: v14a3(0x1) = EXP v14a0(0x100), v149b(0x0)
    0x14a5: v14a5 = DIV v149e, v14a3(0x1)
    0x14a6: v14a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14bb: v14bb = AND v14a6(0xffffffffffffffffffffffffffffffffffffffff), v14a5
    0x14bc: v14bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14d1: v14d1 = AND v14bc(0xffffffffffffffffffffffffffffffffffffffff), v14bb
    0x14d2: v14d2 = CALLER 
    0x14d3: v14d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e8: v14e8 = AND v14d3(0xffffffffffffffffffffffffffffffffffffffff), v14d2
    0x14e9: v14e9 = EQ v14e8, v14d1
    0x14ea: v14ea = ISZERO v14e9
    0x14eb: v14eb = ISZERO v14ea
    0x14ec: v14ec(0x14f4) = CONST 
    0x14ef: JUMPI v14ec(0x14f4), v14eb

    Begin block 0x14f0
    prev=[0x1497], succ=[]
    =================================
    0x14f0: v14f0(0x0) = CONST 
    0x14f3: REVERT v14f0(0x0), v14f0(0x0)

    Begin block 0x14f4
    prev=[0x1497], succ=[0x44b]
    =================================
    0x14f6: v14f6(0x9) = CONST 
    0x14f8: v14f8(0x0) = CONST 
    0x14fa: v14fa(0x100) = CONST 
    0x14fd: v14fd(0x1) = EXP v14fa(0x100), v14f8(0x0)
    0x14ff: v14ff = SLOAD v14f6(0x9)
    0x1501: v1501(0xff) = CONST 
    0x1503: v1503(0xff) = MUL v1501(0xff), v14fd(0x1)
    0x1504: v1504(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1503(0xff)
    0x1505: v1505 = AND v1504(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v14ff
    0x1508: v1508 = ISZERO v43b
    0x1509: v1509 = ISZERO v1508
    0x150a: v150a = MUL v1509, v14fd(0x1)
    0x150b: v150b = OR v150a, v1505
    0x150d: SSTORE v14f6(0x9), v150b
    0x150f: v150f(0x1) = CONST 
    0x1516: JUMP v42c(0x44b)

    Begin block 0x44b
    prev=[0x14f4], succ=[]
    =================================
    0x44c: v44c(0x40) = CONST 
    0x44e: v44e = MLOAD v44c(0x40)
    0x451: v451 = ISZERO v150f(0x1)
    0x452: v452 = ISZERO v451
    0x453: v453 = ISZERO v452
    0x454: v454 = ISZERO v453
    0x456: MSTORE v44e, v454
    0x457: v457(0x20) = CONST 
    0x459: v459 = ADD v457(0x20), v44e
    0x45d: v45d(0x40) = CONST 
    0x45f: v45f = MLOAD v45d(0x40)
    0x462: v462 = SUB v459, v45f
    0x464: RETURN v45f, v462

}

function burn(uint256)() public {
    Begin block 0x465
    prev=[], succ=[0x46d, 0x471]
    =================================
    0x466: v466 = CALLVALUE 
    0x468: v468 = ISZERO v466
    0x469: v469(0x471) = CONST 
    0x46c: JUMPI v469(0x471), v468

    Begin block 0x46d
    prev=[0x465], succ=[]
    =================================
    0x46d: v46d(0x0) = CONST 
    0x470: REVERT v46d(0x0), v46d(0x0)

    Begin block 0x471
    prev=[0x465], succ=[0x490]
    =================================
    0x473: v473(0x490) = CONST 
    0x476: v476(0x4) = CONST 
    0x479: v479 = CALLDATASIZE 
    0x47a: v47a = SUB v479, v476(0x4)
    0x47c: v47c = ADD v476(0x4), v47a
    0x480: v480 = CALLDATALOAD v476(0x4)
    0x482: v482(0x20) = CONST 
    0x484: v484(0x24) = ADD v482(0x20), v476(0x4)
    0x48c: v48c(0x1517) = CONST 
    0x48f: CALLPRIVATE v48c(0x1517), v480, v473(0x490)

    Begin block 0x490
    prev=[0x471], succ=[]
    =================================
    0x491: STOP 

}

function direct_drop_range_start()() public {
    Begin block 0x492
    prev=[], succ=[0x49a, 0x49e]
    =================================
    0x493: v493 = CALLVALUE 
    0x495: v495 = ISZERO v493
    0x496: v496(0x49e) = CONST 
    0x499: JUMPI v496(0x49e), v495

    Begin block 0x49a
    prev=[0x492], succ=[]
    =================================
    0x49a: v49a(0x0) = CONST 
    0x49d: REVERT v49a(0x0), v49a(0x0)

    Begin block 0x49e
    prev=[0x492], succ=[0x1524]
    =================================
    0x4a0: v4a0(0x4a7) = CONST 
    0x4a3: v4a3(0x1524) = CONST 
    0x4a6: JUMP v4a3(0x1524)

    Begin block 0x1524
    prev=[0x49e], succ=[0x4a7]
    =================================
    0x1525: v1525(0xd) = CONST 
    0x1527: v1527 = SLOAD v1525(0xd)
    0x1529: JUMP v4a0(0x4a7)

    Begin block 0x4a7
    prev=[0x1524], succ=[]
    =================================
    0x4a8: v4a8(0x40) = CONST 
    0x4aa: v4aa = MLOAD v4a8(0x40)
    0x4ae: MSTORE v4aa, v1527
    0x4af: v4af(0x20) = CONST 
    0x4b1: v4b1 = ADD v4af(0x20), v4aa
    0x4b5: v4b5(0x40) = CONST 
    0x4b7: v4b7 = MLOAD v4b5(0x40)
    0x4ba: v4ba = SUB v4b1, v4b7
    0x4bc: RETURN v4b7, v4ba

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x4bd
    prev=[], succ=[0x4c5, 0x4c9]
    =================================
    0x4be: v4be = CALLVALUE 
    0x4c0: v4c0 = ISZERO v4be
    0x4c1: v4c1(0x4c9) = CONST 
    0x4c4: JUMPI v4c1(0x4c9), v4c0

    Begin block 0x4c5
    prev=[0x4bd], succ=[]
    =================================
    0x4c5: v4c5(0x0) = CONST 
    0x4c8: REVERT v4c5(0x0), v4c5(0x0)

    Begin block 0x4c9
    prev=[0x4bd], succ=[0x152a]
    =================================
    0x4cb: v4cb(0x508) = CONST 
    0x4ce: v4ce(0x4) = CONST 
    0x4d1: v4d1 = CALLDATASIZE 
    0x4d2: v4d2 = SUB v4d1, v4ce(0x4)
    0x4d4: v4d4 = ADD v4ce(0x4), v4d2
    0x4d8: v4d8 = CALLDATALOAD v4ce(0x4)
    0x4d9: v4d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ee: v4ee = AND v4d9(0xffffffffffffffffffffffffffffffffffffffff), v4d8
    0x4f0: v4f0(0x20) = CONST 
    0x4f2: v4f2(0x24) = ADD v4f0(0x20), v4ce(0x4)
    0x4f8: v4f8 = CALLDATALOAD v4f2(0x24)
    0x4fa: v4fa(0x20) = CONST 
    0x4fc: v4fc(0x44) = ADD v4fa(0x20), v4f2(0x24)
    0x504: v504(0x152a) = CONST 
    0x507: JUMP v504(0x152a)

    Begin block 0x152a
    prev=[0x4c9], succ=[0x15b5, 0x163b]
    =================================
    0x152b: v152b(0x0) = CONST 
    0x152e: v152e(0x8) = CONST 
    0x1530: v1530(0x0) = CONST 
    0x1532: v1532 = CALLER 
    0x1533: v1533(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1548: v1548 = AND v1533(0xffffffffffffffffffffffffffffffffffffffff), v1532
    0x1549: v1549(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x155e: v155e = AND v1549(0xffffffffffffffffffffffffffffffffffffffff), v1548
    0x1560: MSTORE v1530(0x0), v155e
    0x1561: v1561(0x20) = CONST 
    0x1563: v1563(0x20) = ADD v1561(0x20), v1530(0x0)
    0x1566: MSTORE v1563(0x20), v152e(0x8)
    0x1567: v1567(0x20) = CONST 
    0x1569: v1569(0x40) = ADD v1567(0x20), v1563(0x20)
    0x156a: v156a(0x0) = CONST 
    0x156c: v156c = SHA3 v156a(0x0), v1569(0x40)
    0x156d: v156d(0x0) = CONST 
    0x1570: v1570(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1585: v1585 = AND v1570(0xffffffffffffffffffffffffffffffffffffffff), v4ee
    0x1586: v1586(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159b: v159b = AND v1586(0xffffffffffffffffffffffffffffffffffffffff), v1585
    0x159d: MSTORE v156d(0x0), v159b
    0x159e: v159e(0x20) = CONST 
    0x15a0: v15a0(0x20) = ADD v159e(0x20), v156d(0x0)
    0x15a3: MSTORE v15a0(0x20), v156c
    0x15a4: v15a4(0x20) = CONST 
    0x15a6: v15a6(0x40) = ADD v15a4(0x20), v15a0(0x20)
    0x15a7: v15a7(0x0) = CONST 
    0x15a9: v15a9 = SHA3 v15a7(0x0), v15a6(0x40)
    0x15aa: v15aa = SLOAD v15a9
    0x15af: v15af = GT v4f8, v15aa
    0x15b0: v15b0 = ISZERO v15af
    0x15b1: v15b1(0x163b) = CONST 
    0x15b4: JUMPI v15b1(0x163b), v15b0

    Begin block 0x15b5
    prev=[0x152a], succ=[0x16c6]
    =================================
    0x15b5: v15b5(0x0) = CONST 
    0x15b7: v15b7(0x8) = CONST 
    0x15b9: v15b9(0x0) = CONST 
    0x15bb: v15bb = CALLER 
    0x15bc: v15bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d1: v15d1 = AND v15bc(0xffffffffffffffffffffffffffffffffffffffff), v15bb
    0x15d2: v15d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15e7: v15e7 = AND v15d2(0xffffffffffffffffffffffffffffffffffffffff), v15d1
    0x15e9: MSTORE v15b9(0x0), v15e7
    0x15ea: v15ea(0x20) = CONST 
    0x15ec: v15ec(0x20) = ADD v15ea(0x20), v15b9(0x0)
    0x15ef: MSTORE v15ec(0x20), v15b7(0x8)
    0x15f0: v15f0(0x20) = CONST 
    0x15f2: v15f2(0x40) = ADD v15f0(0x20), v15ec(0x20)
    0x15f3: v15f3(0x0) = CONST 
    0x15f5: v15f5 = SHA3 v15f3(0x0), v15f2(0x40)
    0x15f6: v15f6(0x0) = CONST 
    0x15f9: v15f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x160e: v160e = AND v15f9(0xffffffffffffffffffffffffffffffffffffffff), v4ee
    0x160f: v160f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1624: v1624 = AND v160f(0xffffffffffffffffffffffffffffffffffffffff), v160e
    0x1626: MSTORE v15f6(0x0), v1624
    0x1627: v1627(0x20) = CONST 
    0x1629: v1629(0x20) = ADD v1627(0x20), v15f6(0x0)
    0x162c: MSTORE v1629(0x20), v15f5
    0x162d: v162d(0x20) = CONST 
    0x162f: v162f(0x40) = ADD v162d(0x20), v1629(0x20)
    0x1630: v1630(0x0) = CONST 
    0x1632: v1632 = SHA3 v1630(0x0), v162f(0x40)
    0x1635: SSTORE v1632, v15b5(0x0)
    0x1637: v1637(0x16c6) = CONST 
    0x163a: JUMP v1637(0x16c6)

    Begin block 0x16c6
    prev=[0x15b5, 0x1645], succ=[0x508]
    =================================
    0x16c8: v16c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16dd: v16dd = AND v16c8(0xffffffffffffffffffffffffffffffffffffffff), v4ee
    0x16de: v16de = CALLER 
    0x16df: v16df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16f4: v16f4 = AND v16df(0xffffffffffffffffffffffffffffffffffffffff), v16de
    0x16f5: v16f5(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1716: v1716(0x8) = CONST 
    0x1718: v1718(0x0) = CONST 
    0x171a: v171a = CALLER 
    0x171b: v171b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1730: v1730 = AND v171b(0xffffffffffffffffffffffffffffffffffffffff), v171a
    0x1731: v1731(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1746: v1746 = AND v1731(0xffffffffffffffffffffffffffffffffffffffff), v1730
    0x1748: MSTORE v1718(0x0), v1746
    0x1749: v1749(0x20) = CONST 
    0x174b: v174b(0x20) = ADD v1749(0x20), v1718(0x0)
    0x174e: MSTORE v174b(0x20), v1716(0x8)
    0x174f: v174f(0x20) = CONST 
    0x1751: v1751(0x40) = ADD v174f(0x20), v174b(0x20)
    0x1752: v1752(0x0) = CONST 
    0x1754: v1754 = SHA3 v1752(0x0), v1751(0x40)
    0x1755: v1755(0x0) = CONST 
    0x1758: v1758(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176d: v176d = AND v1758(0xffffffffffffffffffffffffffffffffffffffff), v4ee
    0x176e: v176e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1783: v1783 = AND v176e(0xffffffffffffffffffffffffffffffffffffffff), v176d
    0x1785: MSTORE v1755(0x0), v1783
    0x1786: v1786(0x20) = CONST 
    0x1788: v1788(0x20) = ADD v1786(0x20), v1755(0x0)
    0x178b: MSTORE v1788(0x20), v1754
    0x178c: v178c(0x20) = CONST 
    0x178e: v178e(0x40) = ADD v178c(0x20), v1788(0x20)
    0x178f: v178f(0x0) = CONST 
    0x1791: v1791 = SHA3 v178f(0x0), v178e(0x40)
    0x1792: v1792 = SLOAD v1791
    0x1793: v1793(0x40) = CONST 
    0x1795: v1795 = MLOAD v1793(0x40)
    0x1799: MSTORE v1795, v1792
    0x179a: v179a(0x20) = CONST 
    0x179c: v179c = ADD v179a(0x20), v1795
    0x17a0: v17a0(0x40) = CONST 
    0x17a2: v17a2 = MLOAD v17a0(0x40)
    0x17a5: v17a5 = SUB v179c, v17a2
    0x17a7: LOG3 v17a2, v17a5, v16f5(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v16f4, v16dd
    0x17a8: v17a8(0x1) = CONST 
    0x17b1: JUMP v4cb(0x508)

    Begin block 0x508
    prev=[0x16c6], succ=[]
    =================================
    0x509: v509(0x40) = CONST 
    0x50b: v50b = MLOAD v509(0x40)
    0x50e: v50e = ISZERO v17a8(0x1)
    0x50f: v50f = ISZERO v50e
    0x510: v510 = ISZERO v50f
    0x511: v511 = ISZERO v510
    0x513: MSTORE v50b, v511
    0x514: v514(0x20) = CONST 
    0x516: v516 = ADD v514(0x20), v50b
    0x51a: v51a(0x40) = CONST 
    0x51c: v51c = MLOAD v51a(0x40)
    0x51f: v51f = SUB v516, v51c
    0x521: RETURN v51c, v51f

    Begin block 0x163b
    prev=[0x152a], succ=[0x1645]
    =================================
    0x163c: v163c(0x1645) = CONST 
    0x1641: v1641(0x1ef5) = CONST 
    0x1644: v1644_0 = CALLPRIVATE v1641(0x1ef5), v4f8, v15aa, v163c(0x1645)

    Begin block 0x1645
    prev=[0x163b], succ=[0x16c6]
    =================================
    0x1646: v1646(0x8) = CONST 
    0x1648: v1648(0x0) = CONST 
    0x164a: v164a = CALLER 
    0x164b: v164b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1660: v1660 = AND v164b(0xffffffffffffffffffffffffffffffffffffffff), v164a
    0x1661: v1661(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1676: v1676 = AND v1661(0xffffffffffffffffffffffffffffffffffffffff), v1660
    0x1678: MSTORE v1648(0x0), v1676
    0x1679: v1679(0x20) = CONST 
    0x167b: v167b(0x20) = ADD v1679(0x20), v1648(0x0)
    0x167e: MSTORE v167b(0x20), v1646(0x8)
    0x167f: v167f(0x20) = CONST 
    0x1681: v1681(0x40) = ADD v167f(0x20), v167b(0x20)
    0x1682: v1682(0x0) = CONST 
    0x1684: v1684 = SHA3 v1682(0x0), v1681(0x40)
    0x1685: v1685(0x0) = CONST 
    0x1688: v1688(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x169d: v169d = AND v1688(0xffffffffffffffffffffffffffffffffffffffff), v4ee
    0x169e: v169e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16b3: v16b3 = AND v169e(0xffffffffffffffffffffffffffffffffffffffff), v169d
    0x16b5: MSTORE v1685(0x0), v16b3
    0x16b6: v16b6(0x20) = CONST 
    0x16b8: v16b8(0x20) = ADD v16b6(0x20), v1685(0x0)
    0x16bb: MSTORE v16b8(0x20), v1684
    0x16bc: v16bc(0x20) = CONST 
    0x16be: v16be(0x40) = ADD v16bc(0x20), v16b8(0x20)
    0x16bf: v16bf(0x0) = CONST 
    0x16c1: v16c1 = SHA3 v16bf(0x0), v16be(0x40)
    0x16c4: SSTORE v16c1, v1644_0
    0x9bda: v9bda(0x16c6) = CONST 
    0x9bfa: JUMP v9bda(0x16c6)

}

function account_address()() public {
    Begin block 0x522
    prev=[], succ=[0x52a, 0x52e]
    =================================
    0x523: v523 = CALLVALUE 
    0x525: v525 = ISZERO v523
    0x526: v526(0x52e) = CONST 
    0x529: JUMPI v526(0x52e), v525

    Begin block 0x52a
    prev=[0x522], succ=[]
    =================================
    0x52a: v52a(0x0) = CONST 
    0x52d: REVERT v52a(0x0), v52a(0x0)

    Begin block 0x52e
    prev=[0x522], succ=[0x17b2]
    =================================
    0x530: v530(0x537) = CONST 
    0x533: v533(0x17b2) = CONST 
    0x536: JUMP v533(0x17b2)

    Begin block 0x17b2
    prev=[0x52e], succ=[0x537]
    =================================
    0x17b3: v17b3(0x1) = CONST 
    0x17b5: v17b5(0x0) = CONST 
    0x17b8: v17b8 = SLOAD v17b3(0x1)
    0x17ba: v17ba(0x100) = CONST 
    0x17bd: v17bd(0x1) = EXP v17ba(0x100), v17b5(0x0)
    0x17bf: v17bf = DIV v17b8, v17bd(0x1)
    0x17c0: v17c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17d5: v17d5 = AND v17c0(0xffffffffffffffffffffffffffffffffffffffff), v17bf
    0x17d7: JUMP v530(0x537)

    Begin block 0x537
    prev=[0x17b2], succ=[]
    =================================
    0x538: v538(0x40) = CONST 
    0x53a: v53a = MLOAD v538(0x40)
    0x53d: v53d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x552: v552 = AND v53d(0xffffffffffffffffffffffffffffffffffffffff), v17d5
    0x553: v553(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x568: v568 = AND v553(0xffffffffffffffffffffffffffffffffffffffff), v552
    0x56a: MSTORE v53a, v568
    0x56b: v56b(0x20) = CONST 
    0x56d: v56d = ADD v56b(0x20), v53a
    0x571: v571(0x40) = CONST 
    0x573: v573 = MLOAD v571(0x40)
    0x576: v576 = SUB v56d, v573
    0x578: RETURN v573, v576

}

function setAdmin(address)() public {
    Begin block 0x579
    prev=[], succ=[0x581, 0x585]
    =================================
    0x57a: v57a = CALLVALUE 
    0x57c: v57c = ISZERO v57a
    0x57d: v57d(0x585) = CONST 
    0x580: JUMPI v57d(0x585), v57c

    Begin block 0x581
    prev=[0x579], succ=[]
    =================================
    0x581: v581(0x0) = CONST 
    0x584: REVERT v581(0x0), v581(0x0)

    Begin block 0x585
    prev=[0x579], succ=[0x17d8]
    =================================
    0x587: v587(0x5ba) = CONST 
    0x58a: v58a(0x4) = CONST 
    0x58d: v58d = CALLDATASIZE 
    0x58e: v58e = SUB v58d, v58a(0x4)
    0x590: v590 = ADD v58a(0x4), v58e
    0x594: v594 = CALLDATALOAD v58a(0x4)
    0x595: v595(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5aa: v5aa = AND v595(0xffffffffffffffffffffffffffffffffffffffff), v594
    0x5ac: v5ac(0x20) = CONST 
    0x5ae: v5ae(0x24) = ADD v5ac(0x20), v58a(0x4)
    0x5b6: v5b6(0x17d8) = CONST 
    0x5b9: JUMP v5b6(0x17d8)

    Begin block 0x17d8
    prev=[0x585], succ=[0x1831, 0x1835]
    =================================
    0x17d9: v17d9(0x0) = CONST 
    0x17dc: v17dc(0x0) = CONST 
    0x17df: v17df = SLOAD v17d9(0x0)
    0x17e1: v17e1(0x100) = CONST 
    0x17e4: v17e4(0x1) = EXP v17e1(0x100), v17dc(0x0)
    0x17e6: v17e6 = DIV v17df, v17e4(0x1)
    0x17e7: v17e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17fc: v17fc = AND v17e7(0xffffffffffffffffffffffffffffffffffffffff), v17e6
    0x17fd: v17fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1812: v1812 = AND v17fd(0xffffffffffffffffffffffffffffffffffffffff), v17fc
    0x1813: v1813 = CALLER 
    0x1814: v1814(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1829: v1829 = AND v1814(0xffffffffffffffffffffffffffffffffffffffff), v1813
    0x182a: v182a = EQ v1829, v1812
    0x182b: v182b = ISZERO v182a
    0x182c: v182c = ISZERO v182b
    0x182d: v182d(0x1835) = CONST 
    0x1830: JUMPI v182d(0x1835), v182c

    Begin block 0x1831
    prev=[0x17d8], succ=[]
    =================================
    0x1831: v1831(0x0) = CONST 
    0x1834: REVERT v1831(0x0), v1831(0x0)

    Begin block 0x1835
    prev=[0x17d8], succ=[0x186d, 0x1871]
    =================================
    0x1836: v1836(0x0) = CONST 
    0x1838: v1838(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x184d: v184d(0x0) = AND v1838(0xffffffffffffffffffffffffffffffffffffffff), v1836(0x0)
    0x184f: v184f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1864: v1864 = AND v184f(0xffffffffffffffffffffffffffffffffffffffff), v5aa
    0x1865: v1865 = EQ v1864, v184d(0x0)
    0x1866: v1866 = ISZERO v1865
    0x1867: v1867 = ISZERO v1866
    0x1868: v1868 = ISZERO v1867
    0x1869: v1869(0x1871) = CONST 
    0x186c: JUMPI v1869(0x1871), v1868

    Begin block 0x186d
    prev=[0x1835], succ=[]
    =================================
    0x186d: v186d(0x0) = CONST 
    0x1870: REVERT v186d(0x0), v186d(0x0)

    Begin block 0x1871
    prev=[0x1835], succ=[0x5ba]
    =================================
    0x1873: v1873(0x0) = CONST 
    0x1876: v1876(0x100) = CONST 
    0x1879: v1879(0x1) = EXP v1876(0x100), v1873(0x0)
    0x187b: v187b = SLOAD v1873(0x0)
    0x187d: v187d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1892: v1892(0xffffffffffffffffffffffffffffffffffffffff) = MUL v187d(0xffffffffffffffffffffffffffffffffffffffff), v1879(0x1)
    0x1893: v1893(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1892(0xffffffffffffffffffffffffffffffffffffffff)
    0x1894: v1894 = AND v1893(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v187b
    0x1897: v1897(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18ac: v18ac = AND v1897(0xffffffffffffffffffffffffffffffffffffffff), v5aa
    0x18ad: v18ad = MUL v18ac, v1879(0x1)
    0x18ae: v18ae = OR v18ad, v1894
    0x18b0: SSTORE v1873(0x0), v18ae
    0x18b2: v18b2(0x1) = CONST 
    0x18b9: JUMP v587(0x5ba)

    Begin block 0x5ba
    prev=[0x1871], succ=[]
    =================================
    0x5bb: v5bb(0x40) = CONST 
    0x5bd: v5bd = MLOAD v5bb(0x40)
    0x5c0: v5c0 = ISZERO v18b2(0x1)
    0x5c1: v5c1 = ISZERO v5c0
    0x5c2: v5c2 = ISZERO v5c1
    0x5c3: v5c3 = ISZERO v5c2
    0x5c5: MSTORE v5bd, v5c3
    0x5c6: v5c6(0x20) = CONST 
    0x5c8: v5c8 = ADD v5c6(0x20), v5bd
    0x5cc: v5cc(0x40) = CONST 
    0x5ce: v5ce = MLOAD v5cc(0x40)
    0x5d1: v5d1 = SUB v5c8, v5ce
    0x5d3: RETURN v5ce, v5d1

}

function balanceOf(address)() public {
    Begin block 0x5d4
    prev=[], succ=[0x5dc, 0x5e0]
    =================================
    0x5d5: v5d5 = CALLVALUE 
    0x5d7: v5d7 = ISZERO v5d5
    0x5d8: v5d8(0x5e0) = CONST 
    0x5db: JUMPI v5d8(0x5e0), v5d7

    Begin block 0x5dc
    prev=[0x5d4], succ=[]
    =================================
    0x5dc: v5dc(0x0) = CONST 
    0x5df: REVERT v5dc(0x0), v5dc(0x0)

    Begin block 0x5e0
    prev=[0x5d4], succ=[0x18ba]
    =================================
    0x5e2: v5e2(0x615) = CONST 
    0x5e5: v5e5(0x4) = CONST 
    0x5e8: v5e8 = CALLDATASIZE 
    0x5e9: v5e9 = SUB v5e8, v5e5(0x4)
    0x5eb: v5eb = ADD v5e5(0x4), v5e9
    0x5ef: v5ef = CALLDATALOAD v5e5(0x4)
    0x5f0: v5f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x605: v605 = AND v5f0(0xffffffffffffffffffffffffffffffffffffffff), v5ef
    0x607: v607(0x20) = CONST 
    0x609: v609(0x24) = ADD v607(0x20), v5e5(0x4)
    0x611: v611(0x18ba) = CONST 
    0x614: JUMP v611(0x18ba)

    Begin block 0x18ba
    prev=[0x5e0], succ=[0x615]
    =================================
    0x18bb: v18bb(0x0) = CONST 
    0x18bd: v18bd(0x2) = CONST 
    0x18bf: v18bf(0x0) = CONST 
    0x18c2: v18c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d7: v18d7 = AND v18c2(0xffffffffffffffffffffffffffffffffffffffff), v605
    0x18d8: v18d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18ed: v18ed = AND v18d8(0xffffffffffffffffffffffffffffffffffffffff), v18d7
    0x18ef: MSTORE v18bf(0x0), v18ed
    0x18f0: v18f0(0x20) = CONST 
    0x18f2: v18f2(0x20) = ADD v18f0(0x20), v18bf(0x0)
    0x18f5: MSTORE v18f2(0x20), v18bd(0x2)
    0x18f6: v18f6(0x20) = CONST 
    0x18f8: v18f8(0x40) = ADD v18f6(0x20), v18f2(0x20)
    0x18f9: v18f9(0x0) = CONST 
    0x18fb: v18fb = SHA3 v18f9(0x0), v18f8(0x40)
    0x18fc: v18fc = SLOAD v18fb
    0x1902: JUMP v5e2(0x615)

    Begin block 0x615
    prev=[0x18ba], succ=[]
    =================================
    0x616: v616(0x40) = CONST 
    0x618: v618 = MLOAD v616(0x40)
    0x61c: MSTORE v618, v18fc
    0x61d: v61d(0x20) = CONST 
    0x61f: v61f = ADD v61d(0x20), v618
    0x623: v623(0x40) = CONST 
    0x625: v625 = MLOAD v623(0x40)
    0x628: v628 = SUB v61f, v625
    0x62a: RETURN v625, v628

}

function symbol()() public {
    Begin block 0x62b
    prev=[], succ=[0x633, 0x637]
    =================================
    0x62c: v62c = CALLVALUE 
    0x62e: v62e = ISZERO v62c
    0x62f: v62f(0x637) = CONST 
    0x632: JUMPI v62f(0x637), v62e

    Begin block 0x633
    prev=[0x62b], succ=[]
    =================================
    0x633: v633(0x0) = CONST 
    0x636: REVERT v633(0x0), v633(0x0)

    Begin block 0x637
    prev=[0x62b], succ=[0x640]
    =================================
    0x639: v639(0x640) = CONST 
    0x63c: v63c(0x1903) = CONST 
    0x63f: v63f_0, v63f_1 = CALLPRIVATE v63c(0x1903), v639(0x640)

    Begin block 0x640
    prev=[0x637], succ=[0x665]
    =================================
    0x641: v641(0x40) = CONST 
    0x643: v643 = MLOAD v641(0x40)
    0x646: v646(0x20) = CONST 
    0x648: v648 = ADD v646(0x20), v643
    0x64b: v64b = SUB v648, v643
    0x64d: MSTORE v643, v64b
    0x651: v651 = MLOAD v63f_0
    0x653: MSTORE v648, v651
    0x654: v654(0x20) = CONST 
    0x656: v656 = ADD v654(0x20), v648
    0x65a: v65a = MLOAD v63f_0
    0x65c: v65c(0x20) = CONST 
    0x65e: v65e = ADD v65c(0x20), v63f_0
    0x663: v663(0x0) = CONST 
    0x55da: v55da(0x665) = CONST 
    0x55fa: JUMP v55da(0x665)

    Begin block 0x665
    prev=[0x640, 0x66e], succ=[0x66e, 0x680]
    =================================
    0x665_0x0: v665_0 = PHI v663(0x0), v679
    0x668: v668 = LT v665_0, v65a
    0x669: v669 = ISZERO v668
    0x66a: v66a(0x680) = CONST 
    0x66d: JUMPI v66a(0x680), v669

    Begin block 0x66e
    prev=[0x665], succ=[0x665]
    =================================
    0x66e_0x0: v66e_0 = PHI v663(0x0), v679
    0x670: v670 = ADD v65e, v66e_0
    0x671: v671 = MLOAD v670
    0x674: v674 = ADD v656, v66e_0
    0x675: MSTORE v674, v671
    0x676: v676(0x20) = CONST 
    0x679: v679 = ADD v66e_0, v676(0x20)
    0x67c: v67c(0x665) = CONST 
    0x67f: JUMP v67c(0x665)

    Begin block 0x680
    prev=[0x665], succ=[0x694, 0x6ad]
    =================================
    0x689: v689 = ADD v65a, v656
    0x68b: v68b(0x1f) = CONST 
    0x68d: v68d = AND v68b(0x1f), v65a
    0x68f: v68f = ISZERO v68d
    0x690: v690(0x6ad) = CONST 
    0x693: JUMPI v690(0x6ad), v68f

    Begin block 0x694
    prev=[0x680], succ=[0x6ad]
    =================================
    0x696: v696 = SUB v689, v68d
    0x698: v698 = MLOAD v696
    0x699: v699(0x1) = CONST 
    0x69c: v69c(0x20) = CONST 
    0x69e: v69e = SUB v69c(0x20), v68d
    0x69f: v69f(0x100) = CONST 
    0x6a2: v6a2 = EXP v69f(0x100), v69e
    0x6a3: v6a3 = SUB v6a2, v699(0x1)
    0x6a4: v6a4 = NOT v6a3
    0x6a5: v6a5 = AND v6a4, v698
    0x6a7: MSTORE v696, v6a5
    0x6a8: v6a8(0x20) = CONST 
    0x6aa: v6aa = ADD v6a8(0x20), v696
    0x5fda: v5fda(0x6ad) = CONST 
    0x5ffa: JUMP v5fda(0x6ad)

    Begin block 0x6ad
    prev=[0x680, 0x694], succ=[]
    =================================
    0x6ad_0x1: v6ad_1 = PHI v689, v6aa
    0x6b3: v6b3(0x40) = CONST 
    0x6b5: v6b5 = MLOAD v6b3(0x40)
    0x6b8: v6b8 = SUB v6ad_1, v6b5
    0x6ba: RETURN v6b5, v6b8

}

function transfer(address,uint256)() public {
    Begin block 0x6bb
    prev=[], succ=[0x6c3, 0x6c7]
    =================================
    0x6bc: v6bc = CALLVALUE 
    0x6be: v6be = ISZERO v6bc
    0x6bf: v6bf(0x6c7) = CONST 
    0x6c2: JUMPI v6bf(0x6c7), v6be

    Begin block 0x6c3
    prev=[0x6bb], succ=[]
    =================================
    0x6c3: v6c3(0x0) = CONST 
    0x6c6: REVERT v6c3(0x0), v6c3(0x0)

    Begin block 0x6c7
    prev=[0x6bb], succ=[0x19a1]
    =================================
    0x6c9: v6c9(0x706) = CONST 
    0x6cc: v6cc(0x4) = CONST 
    0x6cf: v6cf = CALLDATASIZE 
    0x6d0: v6d0 = SUB v6cf, v6cc(0x4)
    0x6d2: v6d2 = ADD v6cc(0x4), v6d0
    0x6d6: v6d6 = CALLDATALOAD v6cc(0x4)
    0x6d7: v6d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ec: v6ec = AND v6d7(0xffffffffffffffffffffffffffffffffffffffff), v6d6
    0x6ee: v6ee(0x20) = CONST 
    0x6f0: v6f0(0x24) = ADD v6ee(0x20), v6cc(0x4)
    0x6f6: v6f6 = CALLDATALOAD v6f0(0x24)
    0x6f8: v6f8(0x20) = CONST 
    0x6fa: v6fa(0x44) = ADD v6f8(0x20), v6f0(0x24)
    0x702: v702(0x19a1) = CONST 
    0x705: JUMP v702(0x19a1)

    Begin block 0x19a1
    prev=[0x6c7], succ=[0x19da, 0x19de]
    =================================
    0x19a2: v19a2(0x0) = CONST 
    0x19a5: v19a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ba: v19ba(0x0) = AND v19a5(0xffffffffffffffffffffffffffffffffffffffff), v19a2(0x0)
    0x19bc: v19bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d1: v19d1 = AND v19bc(0xffffffffffffffffffffffffffffffffffffffff), v6ec
    0x19d2: v19d2 = EQ v19d1, v19ba(0x0)
    0x19d3: v19d3 = ISZERO v19d2
    0x19d4: v19d4 = ISZERO v19d3
    0x19d5: v19d5 = ISZERO v19d4
    0x19d6: v19d6(0x19de) = CONST 
    0x19d9: JUMPI v19d6(0x19de), v19d5

    Begin block 0x19da
    prev=[0x19a1], succ=[]
    =================================
    0x19da: v19da(0x0) = CONST 
    0x19dd: REVERT v19da(0x0), v19da(0x0)

    Begin block 0x19de
    prev=[0x19a1], succ=[0x1a28, 0x1a2c]
    =================================
    0x19df: v19df(0x2) = CONST 
    0x19e1: v19e1(0x0) = CONST 
    0x19e3: v19e3 = CALLER 
    0x19e4: v19e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19f9: v19f9 = AND v19e4(0xffffffffffffffffffffffffffffffffffffffff), v19e3
    0x19fa: v19fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a0f: v1a0f = AND v19fa(0xffffffffffffffffffffffffffffffffffffffff), v19f9
    0x1a11: MSTORE v19e1(0x0), v1a0f
    0x1a12: v1a12(0x20) = CONST 
    0x1a14: v1a14(0x20) = ADD v1a12(0x20), v19e1(0x0)
    0x1a17: MSTORE v1a14(0x20), v19df(0x2)
    0x1a18: v1a18(0x20) = CONST 
    0x1a1a: v1a1a(0x40) = ADD v1a18(0x20), v1a14(0x20)
    0x1a1b: v1a1b(0x0) = CONST 
    0x1a1d: v1a1d = SHA3 v1a1b(0x0), v1a1a(0x40)
    0x1a1e: v1a1e = SLOAD v1a1d
    0x1a20: v1a20 = GT v6f6, v1a1e
    0x1a21: v1a21 = ISZERO v1a20
    0x1a22: v1a22 = ISZERO v1a21
    0x1a23: v1a23 = ISZERO v1a22
    0x1a24: v1a24(0x1a2c) = CONST 
    0x1a27: JUMPI v1a24(0x1a2c), v1a23

    Begin block 0x1a28
    prev=[0x19de], succ=[]
    =================================
    0x1a28: v1a28(0x0) = CONST 
    0x1a2b: REVERT v1a28(0x0), v1a28(0x0)

    Begin block 0x1a2c
    prev=[0x19de], succ=[0x1a75]
    =================================
    0x1a2d: v1a2d(0x1a75) = CONST 
    0x1a30: v1a30(0x2) = CONST 
    0x1a32: v1a32(0x0) = CONST 
    0x1a34: v1a34 = CALLER 
    0x1a35: v1a35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a4a: v1a4a = AND v1a35(0xffffffffffffffffffffffffffffffffffffffff), v1a34
    0x1a4b: v1a4b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a60: v1a60 = AND v1a4b(0xffffffffffffffffffffffffffffffffffffffff), v1a4a
    0x1a62: MSTORE v1a32(0x0), v1a60
    0x1a63: v1a63(0x20) = CONST 
    0x1a65: v1a65(0x20) = ADD v1a63(0x20), v1a32(0x0)
    0x1a68: MSTORE v1a65(0x20), v1a30(0x2)
    0x1a69: v1a69(0x20) = CONST 
    0x1a6b: v1a6b(0x40) = ADD v1a69(0x20), v1a65(0x20)
    0x1a6c: v1a6c(0x0) = CONST 
    0x1a6e: v1a6e = SHA3 v1a6c(0x0), v1a6b(0x40)
    0x1a6f: v1a6f = SLOAD v1a6e
    0x1a71: v1a71(0x1ef5) = CONST 
    0x1a74: v1a74_0 = CALLPRIVATE v1a71(0x1ef5), v6f6, v1a6f, v1a2d(0x1a75)

    Begin block 0x1a75
    prev=[0x1a2c], succ=[0x1b01]
    =================================
    0x1a76: v1a76(0x2) = CONST 
    0x1a78: v1a78(0x0) = CONST 
    0x1a7a: v1a7a = CALLER 
    0x1a7b: v1a7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a90: v1a90 = AND v1a7b(0xffffffffffffffffffffffffffffffffffffffff), v1a7a
    0x1a91: v1a91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aa6: v1aa6 = AND v1a91(0xffffffffffffffffffffffffffffffffffffffff), v1a90
    0x1aa8: MSTORE v1a78(0x0), v1aa6
    0x1aa9: v1aa9(0x20) = CONST 
    0x1aab: v1aab(0x20) = ADD v1aa9(0x20), v1a78(0x0)
    0x1aae: MSTORE v1aab(0x20), v1a76(0x2)
    0x1aaf: v1aaf(0x20) = CONST 
    0x1ab1: v1ab1(0x40) = ADD v1aaf(0x20), v1aab(0x20)
    0x1ab2: v1ab2(0x0) = CONST 
    0x1ab4: v1ab4 = SHA3 v1ab2(0x0), v1ab1(0x40)
    0x1ab7: SSTORE v1ab4, v1a74_0
    0x1ab9: v1ab9(0x1b01) = CONST 
    0x1abc: v1abc(0x2) = CONST 
    0x1abe: v1abe(0x0) = CONST 
    0x1ac1: v1ac1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ad6: v1ad6 = AND v1ac1(0xffffffffffffffffffffffffffffffffffffffff), v6ec
    0x1ad7: v1ad7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aec: v1aec = AND v1ad7(0xffffffffffffffffffffffffffffffffffffffff), v1ad6
    0x1aee: MSTORE v1abe(0x0), v1aec
    0x1aef: v1aef(0x20) = CONST 
    0x1af1: v1af1(0x20) = ADD v1aef(0x20), v1abe(0x0)
    0x1af4: MSTORE v1af1(0x20), v1abc(0x2)
    0x1af5: v1af5(0x20) = CONST 
    0x1af7: v1af7(0x40) = ADD v1af5(0x20), v1af1(0x20)
    0x1af8: v1af8(0x0) = CONST 
    0x1afa: v1afa = SHA3 v1af8(0x0), v1af7(0x40)
    0x1afb: v1afb = SLOAD v1afa
    0x1afd: v1afd(0x1ed9) = CONST 
    0x1b00: v1b00_0 = CALLPRIVATE v1afd(0x1ed9), v6f6, v1afb, v1ab9(0x1b01)

    Begin block 0x1b01
    prev=[0x1a75], succ=[0x706]
    =================================
    0x1b02: v1b02(0x2) = CONST 
    0x1b04: v1b04(0x0) = CONST 
    0x1b07: v1b07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b1c: v1b1c = AND v1b07(0xffffffffffffffffffffffffffffffffffffffff), v6ec
    0x1b1d: v1b1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b32: v1b32 = AND v1b1d(0xffffffffffffffffffffffffffffffffffffffff), v1b1c
    0x1b34: MSTORE v1b04(0x0), v1b32
    0x1b35: v1b35(0x20) = CONST 
    0x1b37: v1b37(0x20) = ADD v1b35(0x20), v1b04(0x0)
    0x1b3a: MSTORE v1b37(0x20), v1b02(0x2)
    0x1b3b: v1b3b(0x20) = CONST 
    0x1b3d: v1b3d(0x40) = ADD v1b3b(0x20), v1b37(0x20)
    0x1b3e: v1b3e(0x0) = CONST 
    0x1b40: v1b40 = SHA3 v1b3e(0x0), v1b3d(0x40)
    0x1b43: SSTORE v1b40, v1b00_0
    0x1b46: v1b46(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b5b: v1b5b = AND v1b46(0xffffffffffffffffffffffffffffffffffffffff), v6ec
    0x1b5c: v1b5c = CALLER 
    0x1b5d: v1b5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b72: v1b72 = AND v1b5d(0xffffffffffffffffffffffffffffffffffffffff), v1b5c
    0x1b73: v1b73(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1b95: v1b95(0x40) = CONST 
    0x1b97: v1b97 = MLOAD v1b95(0x40)
    0x1b9b: MSTORE v1b97, v6f6
    0x1b9c: v1b9c(0x20) = CONST 
    0x1b9e: v1b9e = ADD v1b9c(0x20), v1b97
    0x1ba2: v1ba2(0x40) = CONST 
    0x1ba4: v1ba4 = MLOAD v1ba2(0x40)
    0x1ba7: v1ba7 = SUB v1b9e, v1ba4
    0x1ba9: LOG3 v1ba4, v1ba7, v1b73(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1b72, v1b5b
    0x1baa: v1baa(0x1) = CONST 
    0x1bb2: JUMP v6c9(0x706)

    Begin block 0x706
    prev=[0x1b01], succ=[]
    =================================
    0x707: v707(0x40) = CONST 
    0x709: v709 = MLOAD v707(0x40)
    0x70c: v70c = ISZERO v1baa(0x1)
    0x70d: v70d = ISZERO v70c
    0x70e: v70e = ISZERO v70d
    0x70f: v70f = ISZERO v70e
    0x711: MSTORE v709, v70f
    0x712: v712(0x20) = CONST 
    0x714: v714 = ADD v712(0x20), v709
    0x718: v718(0x40) = CONST 
    0x71a: v71a = MLOAD v718(0x40)
    0x71d: v71d = SUB v714, v71a
    0x71f: RETURN v71a, v71d

}

function direct_drop_address()() public {
    Begin block 0x720
    prev=[], succ=[0x728, 0x72c]
    =================================
    0x721: v721 = CALLVALUE 
    0x723: v723 = ISZERO v721
    0x724: v724(0x72c) = CONST 
    0x727: JUMPI v724(0x72c), v723

    Begin block 0x728
    prev=[0x720], succ=[]
    =================================
    0x728: v728(0x0) = CONST 
    0x72b: REVERT v728(0x0), v728(0x0)

    Begin block 0x72c
    prev=[0x720], succ=[0x1bb3]
    =================================
    0x72e: v72e(0x735) = CONST 
    0x731: v731(0x1bb3) = CONST 
    0x734: JUMP v731(0x1bb3)

    Begin block 0x1bb3
    prev=[0x72c], succ=[0x735]
    =================================
    0x1bb4: v1bb4(0xb) = CONST 
    0x1bb6: v1bb6(0x0) = CONST 
    0x1bb9: v1bb9 = SLOAD v1bb4(0xb)
    0x1bbb: v1bbb(0x100) = CONST 
    0x1bbe: v1bbe(0x1) = EXP v1bbb(0x100), v1bb6(0x0)
    0x1bc0: v1bc0 = DIV v1bb9, v1bbe(0x1)
    0x1bc1: v1bc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bd6: v1bd6 = AND v1bc1(0xffffffffffffffffffffffffffffffffffffffff), v1bc0
    0x1bd8: JUMP v72e(0x735)

    Begin block 0x735
    prev=[0x1bb3], succ=[]
    =================================
    0x736: v736(0x40) = CONST 
    0x738: v738 = MLOAD v736(0x40)
    0x73b: v73b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x750: v750 = AND v73b(0xffffffffffffffffffffffffffffffffffffffff), v1bd6
    0x751: v751(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x766: v766 = AND v751(0xffffffffffffffffffffffffffffffffffffffff), v750
    0x768: MSTORE v738, v766
    0x769: v769(0x20) = CONST 
    0x76b: v76b = ADD v769(0x20), v738
    0x76f: v76f(0x40) = CONST 
    0x771: v771 = MLOAD v76f(0x40)
    0x774: v774 = SUB v76b, v771
    0x776: RETURN v771, v774

}

function increaseApproval(address,uint256)() public {
    Begin block 0x777
    prev=[], succ=[0x77f, 0x783]
    =================================
    0x778: v778 = CALLVALUE 
    0x77a: v77a = ISZERO v778
    0x77b: v77b(0x783) = CONST 
    0x77e: JUMPI v77b(0x783), v77a

    Begin block 0x77f
    prev=[0x777], succ=[]
    =================================
    0x77f: v77f(0x0) = CONST 
    0x782: REVERT v77f(0x0), v77f(0x0)

    Begin block 0x783
    prev=[0x777], succ=[0x1bd9]
    =================================
    0x785: v785(0x7c2) = CONST 
    0x788: v788(0x4) = CONST 
    0x78b: v78b = CALLDATASIZE 
    0x78c: v78c = SUB v78b, v788(0x4)
    0x78e: v78e = ADD v788(0x4), v78c
    0x792: v792 = CALLDATALOAD v788(0x4)
    0x793: v793(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a8: v7a8 = AND v793(0xffffffffffffffffffffffffffffffffffffffff), v792
    0x7aa: v7aa(0x20) = CONST 
    0x7ac: v7ac(0x24) = ADD v7aa(0x20), v788(0x4)
    0x7b2: v7b2 = CALLDATALOAD v7ac(0x24)
    0x7b4: v7b4(0x20) = CONST 
    0x7b6: v7b6(0x44) = ADD v7b4(0x20), v7ac(0x24)
    0x7be: v7be(0x1bd9) = CONST 
    0x7c1: JUMP v7be(0x1bd9)

    Begin block 0x1bd9
    prev=[0x783], succ=[0x1c61]
    =================================
    0x1bda: v1bda(0x0) = CONST 
    0x1bdc: v1bdc(0x1c61) = CONST 
    0x1bdf: v1bdf(0x8) = CONST 
    0x1be1: v1be1(0x0) = CONST 
    0x1be3: v1be3 = CALLER 
    0x1be4: v1be4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bf9: v1bf9 = AND v1be4(0xffffffffffffffffffffffffffffffffffffffff), v1be3
    0x1bfa: v1bfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c0f: v1c0f = AND v1bfa(0xffffffffffffffffffffffffffffffffffffffff), v1bf9
    0x1c11: MSTORE v1be1(0x0), v1c0f
    0x1c12: v1c12(0x20) = CONST 
    0x1c14: v1c14(0x20) = ADD v1c12(0x20), v1be1(0x0)
    0x1c17: MSTORE v1c14(0x20), v1bdf(0x8)
    0x1c18: v1c18(0x20) = CONST 
    0x1c1a: v1c1a(0x40) = ADD v1c18(0x20), v1c14(0x20)
    0x1c1b: v1c1b(0x0) = CONST 
    0x1c1d: v1c1d = SHA3 v1c1b(0x0), v1c1a(0x40)
    0x1c1e: v1c1e(0x0) = CONST 
    0x1c21: v1c21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c36: v1c36 = AND v1c21(0xffffffffffffffffffffffffffffffffffffffff), v7a8
    0x1c37: v1c37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c4c: v1c4c = AND v1c37(0xffffffffffffffffffffffffffffffffffffffff), v1c36
    0x1c4e: MSTORE v1c1e(0x0), v1c4c
    0x1c4f: v1c4f(0x20) = CONST 
    0x1c51: v1c51(0x20) = ADD v1c4f(0x20), v1c1e(0x0)
    0x1c54: MSTORE v1c51(0x20), v1c1d
    0x1c55: v1c55(0x20) = CONST 
    0x1c57: v1c57(0x40) = ADD v1c55(0x20), v1c51(0x20)
    0x1c58: v1c58(0x0) = CONST 
    0x1c5a: v1c5a = SHA3 v1c58(0x0), v1c57(0x40)
    0x1c5b: v1c5b = SLOAD v1c5a
    0x1c5d: v1c5d(0x1ed9) = CONST 
    0x1c60: v1c60_0 = CALLPRIVATE v1c5d(0x1ed9), v7b2, v1c5b, v1bdc(0x1c61)

    Begin block 0x1c61
    prev=[0x1bd9], succ=[0x7c2]
    =================================
    0x1c62: v1c62(0x8) = CONST 
    0x1c64: v1c64(0x0) = CONST 
    0x1c66: v1c66 = CALLER 
    0x1c67: v1c67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c7c: v1c7c = AND v1c67(0xffffffffffffffffffffffffffffffffffffffff), v1c66
    0x1c7d: v1c7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c92: v1c92 = AND v1c7d(0xffffffffffffffffffffffffffffffffffffffff), v1c7c
    0x1c94: MSTORE v1c64(0x0), v1c92
    0x1c95: v1c95(0x20) = CONST 
    0x1c97: v1c97(0x20) = ADD v1c95(0x20), v1c64(0x0)
    0x1c9a: MSTORE v1c97(0x20), v1c62(0x8)
    0x1c9b: v1c9b(0x20) = CONST 
    0x1c9d: v1c9d(0x40) = ADD v1c9b(0x20), v1c97(0x20)
    0x1c9e: v1c9e(0x0) = CONST 
    0x1ca0: v1ca0 = SHA3 v1c9e(0x0), v1c9d(0x40)
    0x1ca1: v1ca1(0x0) = CONST 
    0x1ca4: v1ca4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cb9: v1cb9 = AND v1ca4(0xffffffffffffffffffffffffffffffffffffffff), v7a8
    0x1cba: v1cba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ccf: v1ccf = AND v1cba(0xffffffffffffffffffffffffffffffffffffffff), v1cb9
    0x1cd1: MSTORE v1ca1(0x0), v1ccf
    0x1cd2: v1cd2(0x20) = CONST 
    0x1cd4: v1cd4(0x20) = ADD v1cd2(0x20), v1ca1(0x0)
    0x1cd7: MSTORE v1cd4(0x20), v1ca0
    0x1cd8: v1cd8(0x20) = CONST 
    0x1cda: v1cda(0x40) = ADD v1cd8(0x20), v1cd4(0x20)
    0x1cdb: v1cdb(0x0) = CONST 
    0x1cdd: v1cdd = SHA3 v1cdb(0x0), v1cda(0x40)
    0x1ce0: SSTORE v1cdd, v1c60_0
    0x1ce3: v1ce3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cf8: v1cf8 = AND v1ce3(0xffffffffffffffffffffffffffffffffffffffff), v7a8
    0x1cf9: v1cf9 = CALLER 
    0x1cfa: v1cfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d0f: v1d0f = AND v1cfa(0xffffffffffffffffffffffffffffffffffffffff), v1cf9
    0x1d10: v1d10(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1d31: v1d31(0x8) = CONST 
    0x1d33: v1d33(0x0) = CONST 
    0x1d35: v1d35 = CALLER 
    0x1d36: v1d36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d4b: v1d4b = AND v1d36(0xffffffffffffffffffffffffffffffffffffffff), v1d35
    0x1d4c: v1d4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d61: v1d61 = AND v1d4c(0xffffffffffffffffffffffffffffffffffffffff), v1d4b
    0x1d63: MSTORE v1d33(0x0), v1d61
    0x1d64: v1d64(0x20) = CONST 
    0x1d66: v1d66(0x20) = ADD v1d64(0x20), v1d33(0x0)
    0x1d69: MSTORE v1d66(0x20), v1d31(0x8)
    0x1d6a: v1d6a(0x20) = CONST 
    0x1d6c: v1d6c(0x40) = ADD v1d6a(0x20), v1d66(0x20)
    0x1d6d: v1d6d(0x0) = CONST 
    0x1d6f: v1d6f = SHA3 v1d6d(0x0), v1d6c(0x40)
    0x1d70: v1d70(0x0) = CONST 
    0x1d73: v1d73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d88: v1d88 = AND v1d73(0xffffffffffffffffffffffffffffffffffffffff), v7a8
    0x1d89: v1d89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d9e: v1d9e = AND v1d89(0xffffffffffffffffffffffffffffffffffffffff), v1d88
    0x1da0: MSTORE v1d70(0x0), v1d9e
    0x1da1: v1da1(0x20) = CONST 
    0x1da3: v1da3(0x20) = ADD v1da1(0x20), v1d70(0x0)
    0x1da6: MSTORE v1da3(0x20), v1d6f
    0x1da7: v1da7(0x20) = CONST 
    0x1da9: v1da9(0x40) = ADD v1da7(0x20), v1da3(0x20)
    0x1daa: v1daa(0x0) = CONST 
    0x1dac: v1dac = SHA3 v1daa(0x0), v1da9(0x40)
    0x1dad: v1dad = SLOAD v1dac
    0x1dae: v1dae(0x40) = CONST 
    0x1db0: v1db0 = MLOAD v1dae(0x40)
    0x1db4: MSTORE v1db0, v1dad
    0x1db5: v1db5(0x20) = CONST 
    0x1db7: v1db7 = ADD v1db5(0x20), v1db0
    0x1dbb: v1dbb(0x40) = CONST 
    0x1dbd: v1dbd = MLOAD v1dbb(0x40)
    0x1dc0: v1dc0 = SUB v1db7, v1dbd
    0x1dc2: LOG3 v1dbd, v1dc0, v1d10(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1d0f, v1cf8
    0x1dc3: v1dc3(0x1) = CONST 
    0x1dcb: JUMP v785(0x7c2)

    Begin block 0x7c2
    prev=[0x1c61], succ=[]
    =================================
    0x7c3: v7c3(0x40) = CONST 
    0x7c5: v7c5 = MLOAD v7c3(0x40)
    0x7c8: v7c8 = ISZERO v1dc3(0x1)
    0x7c9: v7c9 = ISZERO v7c8
    0x7ca: v7ca = ISZERO v7c9
    0x7cb: v7cb = ISZERO v7ca
    0x7cd: MSTORE v7c5, v7cb
    0x7ce: v7ce(0x20) = CONST 
    0x7d0: v7d0 = ADD v7ce(0x20), v7c5
    0x7d4: v7d4(0x40) = CONST 
    0x7d6: v7d6 = MLOAD v7d4(0x40)
    0x7d9: v7d9 = SUB v7d0, v7d6
    0x7db: RETURN v7d6, v7d9

}

function allowance(address,address)() public {
    Begin block 0x7dc
    prev=[], succ=[0x7e4, 0x7e8]
    =================================
    0x7dd: v7dd = CALLVALUE 
    0x7df: v7df = ISZERO v7dd
    0x7e0: v7e0(0x7e8) = CONST 
    0x7e3: JUMPI v7e0(0x7e8), v7df

    Begin block 0x7e4
    prev=[0x7dc], succ=[]
    =================================
    0x7e4: v7e4(0x0) = CONST 
    0x7e7: REVERT v7e4(0x0), v7e4(0x0)

    Begin block 0x7e8
    prev=[0x7dc], succ=[0x1dcc]
    =================================
    0x7ea: v7ea(0x83d) = CONST 
    0x7ed: v7ed(0x4) = CONST 
    0x7f0: v7f0 = CALLDATASIZE 
    0x7f1: v7f1 = SUB v7f0, v7ed(0x4)
    0x7f3: v7f3 = ADD v7ed(0x4), v7f1
    0x7f7: v7f7 = CALLDATALOAD v7ed(0x4)
    0x7f8: v7f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x80d: v80d = AND v7f8(0xffffffffffffffffffffffffffffffffffffffff), v7f7
    0x80f: v80f(0x20) = CONST 
    0x811: v811(0x24) = ADD v80f(0x20), v7ed(0x4)
    0x817: v817 = CALLDATALOAD v811(0x24)
    0x818: v818(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82d: v82d = AND v818(0xffffffffffffffffffffffffffffffffffffffff), v817
    0x82f: v82f(0x20) = CONST 
    0x831: v831(0x44) = ADD v82f(0x20), v811(0x24)
    0x839: v839(0x1dcc) = CONST 
    0x83c: JUMP v839(0x1dcc)

    Begin block 0x1dcc
    prev=[0x7e8], succ=[0x83d]
    =================================
    0x1dcd: v1dcd(0x0) = CONST 
    0x1dcf: v1dcf(0x8) = CONST 
    0x1dd1: v1dd1(0x0) = CONST 
    0x1dd4: v1dd4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1de9: v1de9 = AND v1dd4(0xffffffffffffffffffffffffffffffffffffffff), v80d
    0x1dea: v1dea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dff: v1dff = AND v1dea(0xffffffffffffffffffffffffffffffffffffffff), v1de9
    0x1e01: MSTORE v1dd1(0x0), v1dff
    0x1e02: v1e02(0x20) = CONST 
    0x1e04: v1e04(0x20) = ADD v1e02(0x20), v1dd1(0x0)
    0x1e07: MSTORE v1e04(0x20), v1dcf(0x8)
    0x1e08: v1e08(0x20) = CONST 
    0x1e0a: v1e0a(0x40) = ADD v1e08(0x20), v1e04(0x20)
    0x1e0b: v1e0b(0x0) = CONST 
    0x1e0d: v1e0d = SHA3 v1e0b(0x0), v1e0a(0x40)
    0x1e0e: v1e0e(0x0) = CONST 
    0x1e11: v1e11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e26: v1e26 = AND v1e11(0xffffffffffffffffffffffffffffffffffffffff), v82d
    0x1e27: v1e27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e3c: v1e3c = AND v1e27(0xffffffffffffffffffffffffffffffffffffffff), v1e26
    0x1e3e: MSTORE v1e0e(0x0), v1e3c
    0x1e3f: v1e3f(0x20) = CONST 
    0x1e41: v1e41(0x20) = ADD v1e3f(0x20), v1e0e(0x0)
    0x1e44: MSTORE v1e41(0x20), v1e0d
    0x1e45: v1e45(0x20) = CONST 
    0x1e47: v1e47(0x40) = ADD v1e45(0x20), v1e41(0x20)
    0x1e48: v1e48(0x0) = CONST 
    0x1e4a: v1e4a = SHA3 v1e48(0x0), v1e47(0x40)
    0x1e4b: v1e4b = SLOAD v1e4a
    0x1e52: JUMP v7ea(0x83d)

    Begin block 0x83d
    prev=[0x1dcc], succ=[]
    =================================
    0x83e: v83e(0x40) = CONST 
    0x840: v840 = MLOAD v83e(0x40)
    0x844: MSTORE v840, v1e4b
    0x845: v845(0x20) = CONST 
    0x847: v847 = ADD v845(0x20), v840
    0x84b: v84b(0x40) = CONST 
    0x84d: v84d = MLOAD v84b(0x40)
    0x850: v850 = SUB v847, v84d
    0x852: RETURN v84d, v850

}

function direct_drop_range()() public {
    Begin block 0x853
    prev=[], succ=[0x85b, 0x85f]
    =================================
    0x854: v854 = CALLVALUE 
    0x856: v856 = ISZERO v854
    0x857: v857(0x85f) = CONST 
    0x85a: JUMPI v857(0x85f), v856

    Begin block 0x85b
    prev=[0x853], succ=[]
    =================================
    0x85b: v85b(0x0) = CONST 
    0x85e: REVERT v85b(0x0), v85b(0x0)

    Begin block 0x85f
    prev=[0x853], succ=[0x1e53]
    =================================
    0x861: v861(0x868) = CONST 
    0x864: v864(0x1e53) = CONST 
    0x867: JUMP v864(0x1e53)

    Begin block 0x1e53
    prev=[0x85f], succ=[0x868]
    =================================
    0x1e54: v1e54(0xc) = CONST 
    0x1e56: v1e56(0x14) = CONST 
    0x1e59: v1e59 = SLOAD v1e54(0xc)
    0x1e5b: v1e5b(0x100) = CONST 
    0x1e5e: v1e5e(0x10000000000000000000000000000000000000000) = EXP v1e5b(0x100), v1e56(0x14)
    0x1e60: v1e60 = DIV v1e59, v1e5e(0x10000000000000000000000000000000000000000)
    0x1e61: v1e61(0xff) = CONST 
    0x1e63: v1e63 = AND v1e61(0xff), v1e60
    0x1e65: JUMP v861(0x868)

    Begin block 0x868
    prev=[0x1e53], succ=[]
    =================================
    0x869: v869(0x40) = CONST 
    0x86b: v86b = MLOAD v869(0x40)
    0x86e: v86e = ISZERO v1e63
    0x86f: v86f = ISZERO v86e
    0x870: v870 = ISZERO v86f
    0x871: v871 = ISZERO v870
    0x873: MSTORE v86b, v871
    0x874: v874(0x20) = CONST 
    0x876: v876 = ADD v874(0x20), v86b
    0x87a: v87a(0x40) = CONST 
    0x87c: v87c = MLOAD v87a(0x40)
    0x87f: v87f = SUB v876, v87c
    0x881: RETURN v87c, v87f

}

function buyTokens(address)() public {
    Begin block 0x882
    prev=[], succ=[0x8b6]
    =================================
    0x883: v883(0x8b6) = CONST 
    0x886: v886(0x4) = CONST 
    0x889: v889 = CALLDATASIZE 
    0x88a: v88a = SUB v889, v886(0x4)
    0x88c: v88c = ADD v886(0x4), v88a
    0x890: v890 = CALLDATALOAD v886(0x4)
    0x891: v891(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a6: v8a6 = AND v891(0xffffffffffffffffffffffffffffffffffffffff), v890
    0x8a8: v8a8(0x20) = CONST 
    0x8aa: v8aa(0x24) = ADD v8a8(0x20), v886(0x4)
    0x8b2: v8b2(0x927) = CONST 
    0x8b5: v8b5_0 = CALLPRIVATE v8b2(0x927), v8a6, v883(0x8b6)

    Begin block 0x8b6
    prev=[0x882], succ=[]
    =================================
    0x8b7: v8b7(0x40) = CONST 
    0x8b9: v8b9 = MLOAD v8b7(0x40)
    0x8bc: v8bc = ISZERO v8b5_0
    0x8bd: v8bd = ISZERO v8bc
    0x8be: v8be = ISZERO v8bd
    0x8bf: v8bf = ISZERO v8be
    0x8c1: MSTORE v8b9, v8bf
    0x8c2: v8c2(0x20) = CONST 
    0x8c4: v8c4 = ADD v8c2(0x20), v8b9
    0x8c8: v8c8(0x40) = CONST 
    0x8ca: v8ca = MLOAD v8c8(0x40)
    0x8cd: v8cd = SUB v8c4, v8ca
    0x8cf: RETURN v8ca, v8cd

}

function admin_address()() public {
    Begin block 0x8d0
    prev=[], succ=[0x8d8, 0x8dc]
    =================================
    0x8d1: v8d1 = CALLVALUE 
    0x8d3: v8d3 = ISZERO v8d1
    0x8d4: v8d4(0x8dc) = CONST 
    0x8d7: JUMPI v8d4(0x8dc), v8d3

    Begin block 0x8d8
    prev=[0x8d0], succ=[]
    =================================
    0x8d8: v8d8(0x0) = CONST 
    0x8db: REVERT v8d8(0x0), v8d8(0x0)

    Begin block 0x8dc
    prev=[0x8d0], succ=[0x1e66]
    =================================
    0x8de: v8de(0x8e5) = CONST 
    0x8e1: v8e1(0x1e66) = CONST 
    0x8e4: JUMP v8e1(0x1e66)

    Begin block 0x1e66
    prev=[0x8dc], succ=[0x8e5]
    =================================
    0x1e67: v1e67(0x0) = CONST 
    0x1e6b: v1e6b = SLOAD v1e67(0x0)
    0x1e6d: v1e6d(0x100) = CONST 
    0x1e70: v1e70(0x1) = EXP v1e6d(0x100), v1e67(0x0)
    0x1e72: v1e72 = DIV v1e6b, v1e70(0x1)
    0x1e73: v1e73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e88: v1e88 = AND v1e73(0xffffffffffffffffffffffffffffffffffffffff), v1e72
    0x1e8a: JUMP v8de(0x8e5)

    Begin block 0x8e5
    prev=[0x1e66], succ=[]
    =================================
    0x8e6: v8e6(0x40) = CONST 
    0x8e8: v8e8 = MLOAD v8e6(0x40)
    0x8eb: v8eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x900: v900 = AND v8eb(0xffffffffffffffffffffffffffffffffffffffff), v1e88
    0x901: v901(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x916: v916 = AND v901(0xffffffffffffffffffffffffffffffffffffffff), v900
    0x918: MSTORE v8e8, v916
    0x919: v919(0x20) = CONST 
    0x91b: v91b = ADD v919(0x20), v8e8
    0x91f: v91f(0x40) = CONST 
    0x921: v921 = MLOAD v91f(0x40)
    0x924: v924 = SUB v91b, v921
    0x926: RETURN v921, v924

}

function 0x927(v927arg0, v927arg1) private {
    Begin block 0x927
    prev=[], succ=[0x944, 0x948]
    =================================
    0x928: v928(0x0) = CONST 
    0x92b: v92b(0x0) = CONST 
    0x92e: v92e(0x9) = CONST 
    0x930: v930(0x0) = CONST 
    0x933: v933 = SLOAD v92e(0x9)
    0x935: v935(0x100) = CONST 
    0x938: v938(0x1) = EXP v935(0x100), v930(0x0)
    0x93a: v93a = DIV v933, v938(0x1)
    0x93b: v93b(0xff) = CONST 
    0x93d: v93d = AND v93b(0xff), v93a
    0x93e: v93e = ISZERO v93d
    0x93f: v93f = ISZERO v93e
    0x940: v940(0x948) = CONST 
    0x943: JUMPI v940(0x948), v93f

    Begin block 0x944
    prev=[0x927], succ=[]
    =================================
    0x944: v944(0x0) = CONST 
    0x947: REVERT v944(0x0), v944(0x0)

    Begin block 0x948
    prev=[0x927], succ=[0x980, 0x984]
    =================================
    0x949: v949(0x0) = CONST 
    0x94b: v94b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x960: v960(0x0) = AND v94b(0xffffffffffffffffffffffffffffffffffffffff), v949(0x0)
    0x962: v962(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x977: v977 = AND v962(0xffffffffffffffffffffffffffffffffffffffff), v927arg0
    0x978: v978 = EQ v977, v960(0x0)
    0x979: v979 = ISZERO v978
    0x97a: v97a = ISZERO v979
    0x97b: v97b = ISZERO v97a
    0x97c: v97c(0x984) = CONST 
    0x97f: JUMPI v97c(0x984), v97b

    Begin block 0x980
    prev=[0x948], succ=[]
    =================================
    0x980: v980(0x0) = CONST 
    0x983: REVERT v980(0x0), v980(0x0)

    Begin block 0x984
    prev=[0x948], succ=[0x99a, 0x9b9]
    =================================
    0x985: v985(0xc) = CONST 
    0x987: v987(0x14) = CONST 
    0x98a: v98a = SLOAD v985(0xc)
    0x98c: v98c(0x100) = CONST 
    0x98f: v98f(0x10000000000000000000000000000000000000000) = EXP v98c(0x100), v987(0x14)
    0x991: v991 = DIV v98a, v98f(0x10000000000000000000000000000000000000000)
    0x992: v992(0xff) = CONST 
    0x994: v994 = AND v992(0xff), v991
    0x995: v995 = ISZERO v994
    0x996: v996(0x9b9) = CONST 
    0x999: JUMPI v996(0x9b9), v995

    Begin block 0x99a
    prev=[0x984], succ=[0x9a6, 0x9ad]
    =================================
    0x99a: v99a(0xd) = CONST 
    0x99c: v99c = SLOAD v99a(0xd)
    0x99d: v99d = TIMESTAMP 
    0x99e: v99e = LT v99d, v99c
    0x99f: v99f = ISZERO v99e
    0x9a1: v9a1 = ISZERO v99f
    0x9a2: v9a2(0x9ad) = CONST 
    0x9a5: JUMPI v9a2(0x9ad), v9a1

    Begin block 0x9a6
    prev=[0x99a], succ=[0x9ad]
    =================================
    0x9a7: v9a7(0xe) = CONST 
    0x9a9: v9a9 = SLOAD v9a7(0xe)
    0x9aa: v9aa = TIMESTAMP 
    0x9ab: v9ab = GT v9aa, v9a9
    0x9ac: v9ac = ISZERO v9ab
    0x69da: v69da(0x9ad) = CONST 
    0x69fa: JUMP v69da(0x9ad)

    Begin block 0x9ad
    prev=[0x99a, 0x9a6], succ=[0x9b4, 0x9b8]
    =================================
    0x9ad_0x0: v9ad_0 = PHI v99f, v9ac
    0x9ae: v9ae = ISZERO v9ad_0
    0x9af: v9af = ISZERO v9ae
    0x9b0: v9b0(0x9b8) = CONST 
    0x9b3: JUMPI v9b0(0x9b8), v9af

    Begin block 0x9b4
    prev=[0x9ad], succ=[]
    =================================
    0x9b4: v9b4(0x0) = CONST 
    0x9b7: REVERT v9b4(0x0), v9b4(0x0)

    Begin block 0x9b8
    prev=[0x9ad], succ=[0x9b9]
    =================================
    0x73da: v73da(0x9b9) = CONST 
    0x73fa: JUMP v73da(0x9b9)

    Begin block 0x9b9
    prev=[0x984, 0x9b8], succ=[0x9c8]
    =================================
    0x9ba: v9ba(0x9d6) = CONST 
    0x9bd: v9bd(0x9c8) = CONST 
    0x9c0: v9c0 = CALLVALUE 
    0x9c1: v9c1(0xa) = CONST 
    0x9c3: v9c3 = SLOAD v9c1(0xa)
    0x9c4: v9c4(0x1e8b) = CONST 
    0x9c7: v9c7_0 = CALLPRIVATE v9c4(0x1e8b), v9c3, v9c0, v9bd(0x9c8)

    Begin block 0x9c8
    prev=[0x9b9], succ=[0x1ec3]
    =================================
    0x9c9: v9c9(0xde0b6b3a7640000) = CONST 
    0x9d2: v9d2(0x1ec3) = CONST 
    0x9d5: JUMP v9d2(0x1ec3)

    Begin block 0x1ec3
    prev=[0x9c8], succ=[0x1ecf, 0x1ed0]
    =================================
    0x1ec4: v1ec4(0x0) = CONST 
    0x1ec9: v1ec9 = ISZERO v9c9(0xde0b6b3a7640000)
    0x1eca: v1eca = ISZERO v1ec9
    0x1ecb: v1ecb(0x1ed0) = CONST 
    0x1ece: JUMPI v1ecb(0x1ed0), v1eca

    Begin block 0x1ecf
    prev=[0x1ec3], succ=[]
    =================================
    0x1ecf: THROW 

    Begin block 0x1ed0
    prev=[0x1ec3], succ=[0x9d6]
    =================================
    0x1ed1: v1ed1 = DIV v9c7_0, v9c9(0xde0b6b3a7640000)
    0x1ed8: JUMP v9ba(0x9d6)

    Begin block 0x9d6
    prev=[0x1ed0], succ=[0x9f7]
    =================================
    0x9d9: v9d9(0x9f7) = CONST 
    0x9dc: v9dc(0x5) = CONST 
    0x9de: v9de(0x0) = CONST 
    0x9e1: v9e1 = SLOAD v9dc(0x5)
    0x9e3: v9e3(0x100) = CONST 
    0x9e6: v9e6(0x1) = EXP v9e3(0x100), v9de(0x0)
    0x9e8: v9e8 = DIV v9e1, v9e6(0x1)
    0x9e9: v9e9(0xff) = CONST 
    0x9eb: v9eb = AND v9e9(0xff), v9e8
    0x9ec: v9ec(0xff) = CONST 
    0x9ee: v9ee = AND v9ec(0xff), v9eb
    0x9ef: v9ef(0xa) = CONST 
    0x9f1: v9f1 = EXP v9ef(0xa), v9ee
    0x9f3: v9f3(0x1e8b) = CONST 
    0x9f6: v9f6_0 = CALLPRIVATE v9f3(0x1e8b), v1ed1, v9f1, v9d9(0x9f7)

    Begin block 0x9f7
    prev=[0x9d6], succ=[0xa65, 0xa69]
    =================================
    0x9fb: v9fb(0x2) = CONST 
    0x9fd: v9fd(0x0) = CONST 
    0x9ff: v9ff(0xb) = CONST 
    0xa01: va01(0x0) = CONST 
    0xa04: va04 = SLOAD v9ff(0xb)
    0xa06: va06(0x100) = CONST 
    0xa09: va09(0x1) = EXP va06(0x100), va01(0x0)
    0xa0b: va0b = DIV va04, va09(0x1)
    0xa0c: va0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa21: va21 = AND va0c(0xffffffffffffffffffffffffffffffffffffffff), va0b
    0xa22: va22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa37: va37 = AND va22(0xffffffffffffffffffffffffffffffffffffffff), va21
    0xa38: va38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4d: va4d = AND va38(0xffffffffffffffffffffffffffffffffffffffff), va37
    0xa4f: MSTORE v9fd(0x0), va4d
    0xa50: va50(0x20) = CONST 
    0xa52: va52(0x20) = ADD va50(0x20), v9fd(0x0)
    0xa55: MSTORE va52(0x20), v9fb(0x2)
    0xa56: va56(0x20) = CONST 
    0xa58: va58(0x40) = ADD va56(0x20), va52(0x20)
    0xa59: va59(0x0) = CONST 
    0xa5b: va5b = SHA3 va59(0x0), va58(0x40)
    0xa5c: va5c = SLOAD va5b
    0xa5d: va5d = LT va5c, v9f6_0
    0xa5e: va5e = ISZERO va5d
    0xa5f: va5f = ISZERO va5e
    0xa60: va60 = ISZERO va5f
    0xa61: va61(0xa69) = CONST 
    0xa64: JUMPI va61(0xa69), va60

    Begin block 0xa65
    prev=[0x9f7], succ=[]
    =================================
    0xa65: va65(0x0) = CONST 
    0xa68: REVERT va65(0x0), va65(0x0)

    Begin block 0xa69
    prev=[0x9f7], succ=[0xa74, 0xa75]
    =================================
    0xa6a: va6a(0x0) = CONST 
    0xa6d: va6d = GT v9f6_0, va6a(0x0)
    0xa6e: va6e = ISZERO va6d
    0xa6f: va6f = ISZERO va6e
    0xa70: va70(0xa75) = CONST 
    0xa73: JUMPI va70(0xa75), va6f

    Begin block 0xa74
    prev=[0xa69], succ=[]
    =================================
    0xa74: THROW 

    Begin block 0xa75
    prev=[0xa69], succ=[0xb1f]
    =================================
    0xa76: va76(0xb1f) = CONST 
    0xa79: va79(0x2) = CONST 
    0xa7b: va7b(0x0) = CONST 
    0xa7d: va7d(0xb) = CONST 
    0xa7f: va7f(0x0) = CONST 
    0xa82: va82 = SLOAD va7d(0xb)
    0xa84: va84(0x100) = CONST 
    0xa87: va87(0x1) = EXP va84(0x100), va7f(0x0)
    0xa89: va89 = DIV va82, va87(0x1)
    0xa8a: va8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa9f: va9f = AND va8a(0xffffffffffffffffffffffffffffffffffffffff), va89
    0xaa0: vaa0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab5: vab5 = AND vaa0(0xffffffffffffffffffffffffffffffffffffffff), va9f
    0xab6: vab6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xacb: vacb = AND vab6(0xffffffffffffffffffffffffffffffffffffffff), vab5
    0xacd: MSTORE va7b(0x0), vacb
    0xace: vace(0x20) = CONST 
    0xad0: vad0(0x20) = ADD vace(0x20), va7b(0x0)
    0xad3: MSTORE vad0(0x20), va79(0x2)
    0xad4: vad4(0x20) = CONST 
    0xad6: vad6(0x40) = ADD vad4(0x20), vad0(0x20)
    0xad7: vad7(0x0) = CONST 
    0xad9: vad9 = SHA3 vad7(0x0), vad6(0x40)
    0xada: vada = SLOAD vad9
    0xadb: vadb(0x2) = CONST 
    0xadd: vadd(0x0) = CONST 
    0xae0: vae0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf5: vaf5 = AND vae0(0xffffffffffffffffffffffffffffffffffffffff), v927arg0
    0xaf6: vaf6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0b: vb0b = AND vaf6(0xffffffffffffffffffffffffffffffffffffffff), vaf5
    0xb0d: MSTORE vadd(0x0), vb0b
    0xb0e: vb0e(0x20) = CONST 
    0xb10: vb10(0x20) = ADD vb0e(0x20), vadd(0x0)
    0xb13: MSTORE vb10(0x20), vadb(0x2)
    0xb14: vb14(0x20) = CONST 
    0xb16: vb16(0x40) = ADD vb14(0x20), vb10(0x20)
    0xb17: vb17(0x0) = CONST 
    0xb19: vb19 = SHA3 vb17(0x0), vb16(0x40)
    0xb1a: vb1a = SLOAD vb19
    0xb1b: vb1b(0x1ed9) = CONST 
    0xb1e: vb1e_0 = CALLPRIVATE vb1b(0x1ed9), vb1a, vada, va76(0xb1f)

    Begin block 0xb1f
    prev=[0xa75], succ=[0xb8c]
    =================================
    0xb22: vb22(0xb8c) = CONST 
    0xb25: vb25(0x2) = CONST 
    0xb27: vb27(0x0) = CONST 
    0xb29: vb29(0xb) = CONST 
    0xb2b: vb2b(0x0) = CONST 
    0xb2e: vb2e = SLOAD vb29(0xb)
    0xb30: vb30(0x100) = CONST 
    0xb33: vb33(0x1) = EXP vb30(0x100), vb2b(0x0)
    0xb35: vb35 = DIV vb2e, vb33(0x1)
    0xb36: vb36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb4b: vb4b = AND vb36(0xffffffffffffffffffffffffffffffffffffffff), vb35
    0xb4c: vb4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb61: vb61 = AND vb4c(0xffffffffffffffffffffffffffffffffffffffff), vb4b
    0xb62: vb62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb77: vb77 = AND vb62(0xffffffffffffffffffffffffffffffffffffffff), vb61
    0xb79: MSTORE vb27(0x0), vb77
    0xb7a: vb7a(0x20) = CONST 
    0xb7c: vb7c(0x20) = ADD vb7a(0x20), vb27(0x0)
    0xb7f: MSTORE vb7c(0x20), vb25(0x2)
    0xb80: vb80(0x20) = CONST 
    0xb82: vb82(0x40) = ADD vb80(0x20), vb7c(0x20)
    0xb83: vb83(0x0) = CONST 
    0xb85: vb85 = SHA3 vb83(0x0), vb82(0x40)
    0xb86: vb86 = SLOAD vb85
    0xb88: vb88(0x1ef5) = CONST 
    0xb8b: vb8b_0 = CALLPRIVATE vb88(0x1ef5), v9f6_0, vb86, vb22(0xb8c)

    Begin block 0xb8c
    prev=[0xb1f], succ=[0xc3a]
    =================================
    0xb8d: vb8d(0x2) = CONST 
    0xb8f: vb8f(0x0) = CONST 
    0xb91: vb91(0xb) = CONST 
    0xb93: vb93(0x0) = CONST 
    0xb96: vb96 = SLOAD vb91(0xb)
    0xb98: vb98(0x100) = CONST 
    0xb9b: vb9b(0x1) = EXP vb98(0x100), vb93(0x0)
    0xb9d: vb9d = DIV vb96, vb9b(0x1)
    0xb9e: vb9e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb3: vbb3 = AND vb9e(0xffffffffffffffffffffffffffffffffffffffff), vb9d
    0xbb4: vbb4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc9: vbc9 = AND vbb4(0xffffffffffffffffffffffffffffffffffffffff), vbb3
    0xbca: vbca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbdf: vbdf = AND vbca(0xffffffffffffffffffffffffffffffffffffffff), vbc9
    0xbe1: MSTORE vb8f(0x0), vbdf
    0xbe2: vbe2(0x20) = CONST 
    0xbe4: vbe4(0x20) = ADD vbe2(0x20), vb8f(0x0)
    0xbe7: MSTORE vbe4(0x20), vb8d(0x2)
    0xbe8: vbe8(0x20) = CONST 
    0xbea: vbea(0x40) = ADD vbe8(0x20), vbe4(0x20)
    0xbeb: vbeb(0x0) = CONST 
    0xbed: vbed = SHA3 vbeb(0x0), vbea(0x40)
    0xbf0: SSTORE vbed, vb8b_0
    0xbf2: vbf2(0xc3a) = CONST 
    0xbf5: vbf5(0x2) = CONST 
    0xbf7: vbf7(0x0) = CONST 
    0xbfa: vbfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0f: vc0f = AND vbfa(0xffffffffffffffffffffffffffffffffffffffff), v927arg0
    0xc10: vc10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc25: vc25 = AND vc10(0xffffffffffffffffffffffffffffffffffffffff), vc0f
    0xc27: MSTORE vbf7(0x0), vc25
    0xc28: vc28(0x20) = CONST 
    0xc2a: vc2a(0x20) = ADD vc28(0x20), vbf7(0x0)
    0xc2d: MSTORE vc2a(0x20), vbf5(0x2)
    0xc2e: vc2e(0x20) = CONST 
    0xc30: vc30(0x40) = ADD vc2e(0x20), vc2a(0x20)
    0xc31: vc31(0x0) = CONST 
    0xc33: vc33 = SHA3 vc31(0x0), vc30(0x40)
    0xc34: vc34 = SLOAD vc33
    0xc36: vc36(0x1ed9) = CONST 
    0xc39: vc39_0 = CALLPRIVATE vc36(0x1ed9), v9f6_0, vc34, vbf2(0xc3a)

    Begin block 0xc3a
    prev=[0xb8c], succ=[0xd27]
    =================================
    0xc3b: vc3b(0x2) = CONST 
    0xc3d: vc3d(0x0) = CONST 
    0xc40: vc40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc55: vc55 = AND vc40(0xffffffffffffffffffffffffffffffffffffffff), v927arg0
    0xc56: vc56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6b: vc6b = AND vc56(0xffffffffffffffffffffffffffffffffffffffff), vc55
    0xc6d: MSTORE vc3d(0x0), vc6b
    0xc6e: vc6e(0x20) = CONST 
    0xc70: vc70(0x20) = ADD vc6e(0x20), vc3d(0x0)
    0xc73: MSTORE vc70(0x20), vc3b(0x2)
    0xc74: vc74(0x20) = CONST 
    0xc76: vc76(0x40) = ADD vc74(0x20), vc70(0x20)
    0xc77: vc77(0x0) = CONST 
    0xc79: vc79 = SHA3 vc77(0x0), vc76(0x40)
    0xc7c: SSTORE vc79, vc39_0
    0xc7e: vc7e(0xd27) = CONST 
    0xc81: vc81(0x2) = CONST 
    0xc83: vc83(0x0) = CONST 
    0xc85: vc85(0xb) = CONST 
    0xc87: vc87(0x0) = CONST 
    0xc8a: vc8a = SLOAD vc85(0xb)
    0xc8c: vc8c(0x100) = CONST 
    0xc8f: vc8f(0x1) = EXP vc8c(0x100), vc87(0x0)
    0xc91: vc91 = DIV vc8a, vc8f(0x1)
    0xc92: vc92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca7: vca7 = AND vc92(0xffffffffffffffffffffffffffffffffffffffff), vc91
    0xca8: vca8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbd: vcbd = AND vca8(0xffffffffffffffffffffffffffffffffffffffff), vca7
    0xcbe: vcbe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd3: vcd3 = AND vcbe(0xffffffffffffffffffffffffffffffffffffffff), vcbd
    0xcd5: MSTORE vc83(0x0), vcd3
    0xcd6: vcd6(0x20) = CONST 
    0xcd8: vcd8(0x20) = ADD vcd6(0x20), vc83(0x0)
    0xcdb: MSTORE vcd8(0x20), vc81(0x2)
    0xcdc: vcdc(0x20) = CONST 
    0xcde: vcde(0x40) = ADD vcdc(0x20), vcd8(0x20)
    0xcdf: vcdf(0x0) = CONST 
    0xce1: vce1 = SHA3 vcdf(0x0), vcde(0x40)
    0xce2: vce2 = SLOAD vce1
    0xce3: vce3(0x2) = CONST 
    0xce5: vce5(0x0) = CONST 
    0xce8: vce8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfd: vcfd = AND vce8(0xffffffffffffffffffffffffffffffffffffffff), v927arg0
    0xcfe: vcfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd13: vd13 = AND vcfe(0xffffffffffffffffffffffffffffffffffffffff), vcfd
    0xd15: MSTORE vce5(0x0), vd13
    0xd16: vd16(0x20) = CONST 
    0xd18: vd18(0x20) = ADD vd16(0x20), vce5(0x0)
    0xd1b: MSTORE vd18(0x20), vce3(0x2)
    0xd1c: vd1c(0x20) = CONST 
    0xd1e: vd1e(0x40) = ADD vd1c(0x20), vd18(0x20)
    0xd1f: vd1f(0x0) = CONST 
    0xd21: vd21 = SHA3 vd1f(0x0), vd1e(0x40)
    0xd22: vd22 = SLOAD vd21
    0xd23: vd23(0x1ed9) = CONST 
    0xd26: vd26_0 = CALLPRIVATE vd23(0x1ed9), vd22, vce2, vc7e(0xd27)

    Begin block 0xd27
    prev=[0xc3a], succ=[0xd30, 0xd31]
    =================================
    0xd29: vd29 = EQ vb1e_0, vd26_0
    0xd2a: vd2a = ISZERO vd29
    0xd2b: vd2b = ISZERO vd2a
    0xd2c: vd2c(0xd31) = CONST 
    0xd2f: JUMPI vd2c(0xd31), vd2b

    Begin block 0xd30
    prev=[0xd27], succ=[]
    =================================
    0xd30: THROW 

    Begin block 0xd31
    prev=[0xd27], succ=[]
    =================================
    0xd33: vd33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd48: vd48 = AND vd33(0xffffffffffffffffffffffffffffffffffffffff), v927arg0
    0xd49: vd49 = CALLER 
    0xd4a: vd4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5f: vd5f = AND vd4a(0xffffffffffffffffffffffffffffffffffffffff), vd49
    0xd60: vd60(0x623b3804fa71d67900d064613da8f94b9617215ee90799290593e1745087ad18) = CONST 
    0xd81: vd81 = CALLVALUE 
    0xd83: vd83(0x40) = CONST 
    0xd85: vd85 = MLOAD vd83(0x40)
    0xd89: MSTORE vd85, vd81
    0xd8a: vd8a(0x20) = CONST 
    0xd8c: vd8c = ADD vd8a(0x20), vd85
    0xd8f: MSTORE vd8c, v1ed1
    0xd90: vd90(0x20) = CONST 
    0xd92: vd92 = ADD vd90(0x20), vd8c
    0xd97: vd97(0x40) = CONST 
    0xd99: vd99 = MLOAD vd97(0x40)
    0xd9c: vd9c = SUB vd92, vd99
    0xd9e: LOG3 vd99, vd9c, vd60(0x623b3804fa71d67900d064613da8f94b9617215ee90799290593e1745087ad18), vd5f, vd48
    0xd9f: vd9f(0x1) = CONST 
    0xda9: RETURNPRIVATE v927arg1, vd9f(0x1)

}

function 0xdaa(vdaaarg0) private {
    Begin block 0xdaa
    prev=[], succ=[0xdfa, 0x17414]
    =================================
    0xdab: vdab(0x3) = CONST 
    0xdae: vdae = SLOAD vdab(0x3)
    0xdaf: vdaf(0x1) = CONST 
    0xdb2: vdb2(0x1) = CONST 
    0xdb4: vdb4 = AND vdb2(0x1), vdae
    0xdb5: vdb5 = ISZERO vdb4
    0xdb6: vdb6(0x100) = CONST 
    0xdb9: vdb9 = MUL vdb6(0x100), vdb5
    0xdba: vdba = SUB vdb9, vdaf(0x1)
    0xdbb: vdbb = AND vdba, vdae
    0xdbc: vdbc(0x2) = CONST 
    0xdbf: vdbf = DIV vdbb, vdbc(0x2)
    0xdc1: vdc1(0x1f) = CONST 
    0xdc3: vdc3 = ADD vdc1(0x1f), vdbf
    0xdc4: vdc4(0x20) = CONST 
    0xdc8: vdc8 = DIV vdc3, vdc4(0x20)
    0xdc9: vdc9 = MUL vdc8, vdc4(0x20)
    0xdca: vdca(0x20) = CONST 
    0xdcc: vdcc = ADD vdca(0x20), vdc9
    0xdcd: vdcd(0x40) = CONST 
    0xdcf: vdcf = MLOAD vdcd(0x40)
    0xdd2: vdd2 = ADD vdcf, vdcc
    0xdd3: vdd3(0x40) = CONST 
    0xdd5: MSTORE vdd3(0x40), vdd2
    0xddc: MSTORE vdcf, vdbf
    0xddd: vddd(0x20) = CONST 
    0xddf: vddf = ADD vddd(0x20), vdcf
    0xde2: vde2 = SLOAD vdab(0x3)
    0xde3: vde3(0x1) = CONST 
    0xde6: vde6(0x1) = CONST 
    0xde8: vde8 = AND vde6(0x1), vde2
    0xde9: vde9 = ISZERO vde8
    0xdea: vdea(0x100) = CONST 
    0xded: vded = MUL vdea(0x100), vde9
    0xdee: vdee = SUB vded, vde3(0x1)
    0xdef: vdef = AND vdee, vde2
    0xdf0: vdf0(0x2) = CONST 
    0xdf3: vdf3 = DIV vdef, vdf0(0x2)
    0xdf5: vdf5 = ISZERO vdf3
    0xdf6: vdf6(0x17414) = CONST 
    0xdf9: JUMPI vdf6(0x17414), vdf5

    Begin block 0xdfa
    prev=[0xdaa], succ=[0xe02, 0xe15]
    =================================
    0xdfb: vdfb(0x1f) = CONST 
    0xdfd: vdfd = LT vdfb(0x1f), vdf3
    0xdfe: vdfe(0xe15) = CONST 
    0xe01: JUMPI vdfe(0xe15), vdfd

    Begin block 0xe02
    prev=[0xdfa], succ=[0x1743b]
    =================================
    0xe02: ve02(0x100) = CONST 
    0xe07: ve07 = SLOAD vdab(0x3)
    0xe08: ve08 = DIV ve07, ve02(0x100)
    0xe09: ve09 = MUL ve08, ve02(0x100)
    0xe0b: MSTORE vddf, ve09
    0xe0d: ve0d(0x20) = CONST 
    0xe0f: ve0f = ADD ve0d(0x20), vddf
    0xe11: ve11(0x1743b) = CONST 
    0xe14: JUMP ve11(0x1743b)

    Begin block 0x1743b
    prev=[0xe02], succ=[]
    =================================
    0x17442: RETURNPRIVATE vdaaarg0, vdcf, vdaaarg0

    Begin block 0xe15
    prev=[0xdfa], succ=[0xe23]
    =================================
    0xe17: ve17 = ADD vddf, vdf3
    0xe1a: ve1a(0x0) = CONST 
    0xe1c: MSTORE ve1a(0x0), vdab(0x3)
    0xe1d: ve1d(0x20) = CONST 
    0xe1f: ve1f(0x0) = CONST 
    0xe21: ve21 = SHA3 ve1f(0x0), ve1d(0x20)
    0x7dda: v7dda(0xe23) = CONST 
    0x7dfa: JUMP v7dda(0xe23)

    Begin block 0xe23
    prev=[0xe15, 0xe23], succ=[0xe23, 0xe37]
    =================================
    0xe23_0x0: ve23_0 = PHI vddf, ve2f
    0xe23_0x1: ve23_1 = PHI ve21, ve2b
    0xe25: ve25 = SLOAD ve23_1
    0xe27: MSTORE ve23_0, ve25
    0xe29: ve29(0x1) = CONST 
    0xe2b: ve2b = ADD ve29(0x1), ve23_1
    0xe2d: ve2d(0x20) = CONST 
    0xe2f: ve2f = ADD ve2d(0x20), ve23_0
    0xe32: ve32 = GT ve17, ve2f
    0xe33: ve33(0xe23) = CONST 
    0xe36: JUMPI ve33(0xe23), ve32

    Begin block 0xe37
    prev=[0xe23], succ=[0x174fc]
    =================================
    0xe39: ve39 = SUB ve2f, ve17
    0xe3a: ve3a(0x1f) = CONST 
    0xe3c: ve3c = AND ve3a(0x1f), ve39
    0xe3e: ve3e = ADD ve17, ve3c
    0x87da: v87da(0x174fc) = CONST 
    0x87fa: JUMP v87da(0x174fc)

    Begin block 0x174fc
    prev=[0xe37], succ=[]
    =================================
    0x17503: RETURNPRIVATE vdaaarg0, vdcf, vdaaarg0

    Begin block 0x17414
    prev=[0xdaa], succ=[]
    =================================
    0x1741b: RETURNPRIVATE vdaaarg0, vdcf, vdaaarg0

}

function 0xf60(vf60arg0) private {
    Begin block 0xf60
    prev=[], succ=[0xfb6, 0x1008]
    =================================
    0xf61: vf61(0x0) = CONST 
    0xf65: vf65 = SLOAD vf61(0x0)
    0xf67: vf67(0x100) = CONST 
    0xf6a: vf6a(0x1) = EXP vf67(0x100), vf61(0x0)
    0xf6c: vf6c = DIV vf65, vf6a(0x1)
    0xf6d: vf6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf82: vf82 = AND vf6d(0xffffffffffffffffffffffffffffffffffffffff), vf6c
    0xf83: vf83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf98: vf98 = AND vf83(0xffffffffffffffffffffffffffffffffffffffff), vf82
    0xf99: vf99 = CALLER 
    0xf9a: vf9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfaf: vfaf = AND vf9a(0xffffffffffffffffffffffffffffffffffffffff), vf99
    0xfb0: vfb0 = EQ vfaf, vf98
    0xfb2: vfb2(0x1008) = CONST 
    0xfb5: JUMPI vfb2(0x1008), vfb0

    Begin block 0xfb6
    prev=[0xf60], succ=[0x1008]
    =================================
    0xfb7: vfb7(0xc) = CONST 
    0xfb9: vfb9(0x0) = CONST 
    0xfbc: vfbc = SLOAD vfb7(0xc)
    0xfbe: vfbe(0x100) = CONST 
    0xfc1: vfc1(0x1) = EXP vfbe(0x100), vfb9(0x0)
    0xfc3: vfc3 = DIV vfbc, vfc1(0x1)
    0xfc4: vfc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd9: vfd9 = AND vfc4(0xffffffffffffffffffffffffffffffffffffffff), vfc3
    0xfda: vfda(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfef: vfef = AND vfda(0xffffffffffffffffffffffffffffffffffffffff), vfd9
    0xff0: vff0 = CALLER 
    0xff1: vff1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1006: v1006 = AND vff1(0xffffffffffffffffffffffffffffffffffffffff), vff0
    0x1007: v1007 = EQ v1006, vfef
    0x91da: v91da(0x1008) = CONST 
    0x91fa: JUMP v91da(0x1008)

    Begin block 0x1008
    prev=[0xf60, 0xfb6], succ=[0x100f, 0x1013]
    =================================
    0x1008_0x0: v1008_0 = PHI vfb0, v1007
    0x1009: v1009 = ISZERO v1008_0
    0x100a: v100a = ISZERO v1009
    0x100b: v100b(0x1013) = CONST 
    0x100e: JUMPI v100b(0x1013), v100a

    Begin block 0x100f
    prev=[0x1008], succ=[]
    =================================
    0x100f: v100f(0x0) = CONST 
    0x1012: REVERT v100f(0x0), v100f(0x0)

    Begin block 0x1013
    prev=[0x1008], succ=[0x1035, 0x1039]
    =================================
    0x1014: v1014(0x0) = CONST 
    0x1016: v1016 = ADDRESS 
    0x1017: v1017(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102c: v102c = AND v1017(0xffffffffffffffffffffffffffffffffffffffff), v1016
    0x102d: v102d = BALANCE v102c
    0x102e: v102e = GT v102d, v1014(0x0)
    0x102f: v102f = ISZERO v102e
    0x1030: v1030 = ISZERO v102f
    0x1031: v1031(0x1039) = CONST 
    0x1034: JUMPI v1031(0x1039), v1030

    Begin block 0x1035
    prev=[0x1013], succ=[]
    =================================
    0x1035: v1035(0x0) = CONST 
    0x1038: REVERT v1035(0x0), v1035(0x0)

    Begin block 0x1039
    prev=[0x1013], succ=[0x10af, 0x10b8]
    =================================
    0x103a: v103a(0xc) = CONST 
    0x103c: v103c(0x0) = CONST 
    0x103f: v103f = SLOAD v103a(0xc)
    0x1041: v1041(0x100) = CONST 
    0x1044: v1044(0x1) = EXP v1041(0x100), v103c(0x0)
    0x1046: v1046 = DIV v103f, v1044(0x1)
    0x1047: v1047(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x105c: v105c = AND v1047(0xffffffffffffffffffffffffffffffffffffffff), v1046
    0x105d: v105d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1072: v1072 = AND v105d(0xffffffffffffffffffffffffffffffffffffffff), v105c
    0x1073: v1073(0x8fc) = CONST 
    0x1076: v1076 = ADDRESS 
    0x1077: v1077(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108c: v108c = AND v1077(0xffffffffffffffffffffffffffffffffffffffff), v1076
    0x108d: v108d = BALANCE v108c
    0x1090: v1090 = ISZERO v108d
    0x1091: v1091 = MUL v1090, v1073(0x8fc)
    0x1093: v1093(0x40) = CONST 
    0x1095: v1095 = MLOAD v1093(0x40)
    0x1096: v1096(0x0) = CONST 
    0x1098: v1098(0x40) = CONST 
    0x109a: v109a = MLOAD v1098(0x40)
    0x109d: v109d = SUB v1095, v109a
    0x10a2: v10a2 = CALL v1091, v1072, v108d, v109a, v109d, v109a, v1096(0x0)
    0x10a8: v10a8 = ISZERO v10a2
    0x10aa: v10aa = ISZERO v10a8
    0x10ab: v10ab(0x10b8) = CONST 
    0x10ae: JUMPI v10ab(0x10b8), v10aa

    Begin block 0x10af
    prev=[0x1039], succ=[]
    =================================
    0x10af: v10af = RETURNDATASIZE 
    0x10b0: v10b0(0x0) = CONST 
    0x10b3: RETURNDATACOPY v10b0(0x0), v10b0(0x0), v10af
    0x10b4: v10b4 = RETURNDATASIZE 
    0x10b5: v10b5(0x0) = CONST 
    0x10b7: REVERT v10b5(0x0), v10b4

    Begin block 0x10b8
    prev=[0x1039], succ=[]
    =================================
    0x10ba: RETURNPRIVATE vf60arg0

}

