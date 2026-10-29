// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1233
// Public functions (29):
//   accountLockupTime(address)  [0x15e0d7d1]
//   admin()  [0xf851a440]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   changeFrozenStatus(address,bool)  [0x831064b3]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   frozenAccounts(address)  [0x860838a5]
//   getHolderCount()  [0x7136982b]
//   getHolders()  [0x5fe8e7cc]
//   issueFirstRoundToken()  [0xa968d5e]
//   issueReserveToken(uint256)  [0x397b90a5]
//   lockupAccount(address,uint256)  [0xaa8acdfd]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   pause()  [0x8456cb59]
//   paused()  [0x5c975abb]
//   setAdmin(address)  [0x704b6c02]
//   setName(string)  [0xc47f0027]
//   setSymbol(string)  [0xb84c8246]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   unpause()  [0x3f4ba83a]
// Storage (16 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0xb, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xc, type: address[]   [from StorageOffset_Type]
//   slot 0xd, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xd_0_0]
//   slot 0xd, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0xd_1_1]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
// Access-guarded functions (12):
//   approve(address,uint256) guarded by 0x9
//   approve(address,uint256) guarded by 0xa
//   approve(address,uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   approve(address,uint256) guarded by stor0x7_0_19 [owner/access-guarded]
//   burn(uint256) guarded by 0x5
//   burn(uint256) guarded by 0x9
//   burn(uint256) guarded by 0xa
//   burn(uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   burn(uint256) guarded by stor0x7_0_19 [owner/access-guarded]
//   burnFrom(address,uint256) guarded by 0x4
//   burnFrom(address,uint256) guarded by 0x9
//   burnFrom(address,uint256) guarded by 0xa
//   burnFrom(address,uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   burnFrom(address,uint256) guarded by stor0x7_0_19 [owner/access-guarded]
//   changeFrozenStatus(address,bool) guarded by stor0x6_0_19 [owner/access-guarded]
//   changeFrozenStatus(address,bool) guarded by stor0x7_0_19 [owner/access-guarded]
//   issueFirstRoundToken() guarded by stor0x6_0_19 [owner/access-guarded]
//   issueReserveToken(uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   lockupAccount(address,uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   lockupAccount(address,uint256) guarded by stor0x7_0_19 [owner/access-guarded]
//   pause() guarded by stor0x6_0_19 [owner/access-guarded]
//   pause() guarded by stor0x7_0_19 [owner/access-guarded]
//   setAdmin(address) guarded by stor0x6_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x4
//   transferFrom(address,address,uint256) guarded by 0x9
//   transferFrom(address,address,uint256) guarded by 0xa
//   transferFrom(address,address,uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by stor0x7_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x6_0_19 [owner/access-guarded]
//   unpause() guarded by stor0x6_0_19 [owner/access-guarded]
//   unpause() guarded by stor0x7_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x8ab40]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x78940: v78940(0x8ab40) = CONST 
    0x78960: JUMPI v78940(0x8ab40), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x8b540]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x79340: v79340(0x8b540) = CONST 
    0x79360: JUMPI v79340(0x8b540), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x8bf40]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x79d40: v79d40(0x8bf40) = CONST 
    0x79d60: JUMPI v79d40(0x8bf40), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x8c940]
    =================================
    0x4c: v4c(0xa968d5e) = CONST 
    0x51: v51 = EQ v4c(0xa968d5e), v34
    0x7a740: v7a740(0x8c940) = CONST 
    0x7a760: JUMPI v7a740(0x8c940), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x8d340]
    =================================
    0x57: v57(0x15e0d7d1) = CONST 
    0x5c: v5c = EQ v57(0x15e0d7d1), v34
    0x7b140: v7b140(0x8d340) = CONST 
    0x7b160: JUMPI v7b140(0x8d340), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x8dd40]
    =================================
    0x62: v62(0x18160ddd) = CONST 
    0x67: v67 = EQ v62(0x18160ddd), v34
    0x7bb40: v7bb40(0x8dd40) = CONST 
    0x7bb60: JUMPI v7bb40(0x8dd40), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x8e740]
    =================================
    0x6d: v6d(0x23b872dd) = CONST 
    0x72: v72 = EQ v6d(0x23b872dd), v34
    0x7c540: v7c540(0x8e740) = CONST 
    0x7c560: JUMPI v7c540(0x8e740), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x8f140]
    =================================
    0x78: v78(0x313ce567) = CONST 
    0x7d: v7d = EQ v78(0x313ce567), v34
    0x7cf40: v7cf40(0x8f140) = CONST 
    0x7cf60: JUMPI v7cf40(0x8f140), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x8fb40]
    =================================
    0x83: v83(0x397b90a5) = CONST 
    0x88: v88 = EQ v83(0x397b90a5), v34
    0x7d940: v7d940(0x8fb40) = CONST 
    0x7d960: JUMPI v7d940(0x8fb40), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x90540]
    =================================
    0x8e: v8e(0x3f4ba83a) = CONST 
    0x93: v93 = EQ v8e(0x3f4ba83a), v34
    0x7e340: v7e340(0x90540) = CONST 
    0x7e360: JUMPI v7e340(0x90540), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x90f40]
    =================================
    0x99: v99(0x42966c68) = CONST 
    0x9e: v9e = EQ v99(0x42966c68), v34
    0x7ed40: v7ed40(0x90f40) = CONST 
    0x7ed60: JUMPI v7ed40(0x90f40), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x91940]
    =================================
    0xa4: va4(0x5c975abb) = CONST 
    0xa9: va9 = EQ va4(0x5c975abb), v34
    0x7f740: v7f740(0x91940) = CONST 
    0x7f760: JUMPI v7f740(0x91940), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x92340]
    =================================
    0xaf: vaf(0x5fe8e7cc) = CONST 
    0xb4: vb4 = EQ vaf(0x5fe8e7cc), v34
    0x80140: v80140(0x92340) = CONST 
    0x80160: JUMPI v80140(0x92340), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x92d40]
    =================================
    0xba: vba(0x704b6c02) = CONST 
    0xbf: vbf = EQ vba(0x704b6c02), v34
    0x80b40: v80b40(0x92d40) = CONST 
    0x80b60: JUMPI v80b40(0x92d40), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x93740]
    =================================
    0xc5: vc5(0x70a08231) = CONST 
    0xca: vca = EQ vc5(0x70a08231), v34
    0x81540: v81540(0x93740) = CONST 
    0x81560: JUMPI v81540(0x93740), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x94140]
    =================================
    0xd0: vd0(0x7136982b) = CONST 
    0xd5: vd5 = EQ vd0(0x7136982b), v34
    0x81f40: v81f40(0x94140) = CONST 
    0x81f60: JUMPI v81f40(0x94140), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x94b40]
    =================================
    0xdb: vdb(0x79cc6790) = CONST 
    0xe0: ve0 = EQ vdb(0x79cc6790), v34
    0x82940: v82940(0x94b40) = CONST 
    0x82960: JUMPI v82940(0x94b40), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x95540]
    =================================
    0xe6: ve6(0x831064b3) = CONST 
    0xeb: veb = EQ ve6(0x831064b3), v34
    0x83340: v83340(0x95540) = CONST 
    0x83360: JUMPI v83340(0x95540), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x95f40]
    =================================
    0xf1: vf1(0x8456cb59) = CONST 
    0xf6: vf6 = EQ vf1(0x8456cb59), v34
    0x83d40: v83d40(0x95f40) = CONST 
    0x83d60: JUMPI v83d40(0x95f40), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x96940]
    =================================
    0xfc: vfc(0x860838a5) = CONST 
    0x101: v101 = EQ vfc(0x860838a5), v34
    0x84740: v84740(0x96940) = CONST 
    0x84760: JUMPI v84740(0x96940), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x97340]
    =================================
    0x107: v107(0x8da5cb5b) = CONST 
    0x10c: v10c = EQ v107(0x8da5cb5b), v34
    0x85140: v85140(0x97340) = CONST 
    0x85160: JUMPI v85140(0x97340), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x97d40]
    =================================
    0x112: v112(0x95d89b41) = CONST 
    0x117: v117 = EQ v112(0x95d89b41), v34
    0x85b40: v85b40(0x97d40) = CONST 
    0x85b60: JUMPI v85b40(0x97d40), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x98740]
    =================================
    0x11d: v11d(0xa9059cbb) = CONST 
    0x122: v122 = EQ v11d(0xa9059cbb), v34
    0x86540: v86540(0x98740) = CONST 
    0x86560: JUMPI v86540(0x98740), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x99140]
    =================================
    0x128: v128(0xaa8acdfd) = CONST 
    0x12d: v12d = EQ v128(0xaa8acdfd), v34
    0x86f40: v86f40(0x99140) = CONST 
    0x86f60: JUMPI v86f40(0x99140), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x99b40]
    =================================
    0x133: v133(0xb84c8246) = CONST 
    0x138: v138 = EQ v133(0xb84c8246), v34
    0x87940: v87940(0x99b40) = CONST 
    0x87960: JUMPI v87940(0x99b40), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x9a540]
    =================================
    0x13e: v13e(0xc47f0027) = CONST 
    0x143: v143 = EQ v13e(0xc47f0027), v34
    0x88340: v88340(0x9a540) = CONST 
    0x88360: JUMPI v88340(0x9a540), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x153, 0x9af40]
    =================================
    0x149: v149(0xdd62ed3e) = CONST 
    0x14e: v14e = EQ v149(0xdd62ed3e), v34
    0x88d40: v88d40(0x9af40) = CONST 
    0x88d60: JUMPI v88d40(0x9af40), v14e

    Begin block 0x153
    prev=[0x148], succ=[0x15e, 0x9b940]
    =================================
    0x154: v154(0xf2fde38b) = CONST 
    0x159: v159 = EQ v154(0xf2fde38b), v34
    0x89740: v89740(0x9b940) = CONST 
    0x89760: JUMPI v89740(0x9b940), v159

    Begin block 0x15e
    prev=[0x153], succ=[0x8ab40, 0x9c340]
    =================================
    0x15f: v15f(0xf851a440) = CONST 
    0x164: v164 = EQ v15f(0xf851a440), v34
    0x8a140: v8a140(0x9c340) = CONST 
    0x8a160: JUMPI v8a140(0x9c340), v164

    Begin block 0x8ab40
    prev=[0x0, 0x15e], succ=[]
    =================================
    0x8ab60: v8ab60(0x169) = CONST 
    0x8ab80: CALLPRIVATE v8ab60(0x169)

    Begin block 0x9c340
    prev=[0x15e], succ=[]
    =================================
    0x9c360: v9c360(0x5c5) = CONST 
    0x9c380: CALLPRIVATE v9c360(0x5c5)

    Begin block 0x9b940
    prev=[0x153], succ=[]
    =================================
    0x9b960: v9b960(0x5a6) = CONST 
    0x9b980: CALLPRIVATE v9b960(0x5a6)

    Begin block 0x9af40
    prev=[0x148], succ=[]
    =================================
    0x9af60: v9af60(0x581) = CONST 
    0x9af80: CALLPRIVATE v9af60(0x581)

    Begin block 0x9a540
    prev=[0x13d], succ=[]
    =================================
    0x9a560: v9a560(0x530) = CONST 
    0x9a580: CALLPRIVATE v9a560(0x530)

    Begin block 0x99b40
    prev=[0x132], succ=[]
    =================================
    0x99b60: v99b60(0x4df) = CONST 
    0x99b80: CALLPRIVATE v99b60(0x4df)

    Begin block 0x99140
    prev=[0x127], succ=[]
    =================================
    0x99160: v99160(0x4bd) = CONST 
    0x99180: CALLPRIVATE v99160(0x4bd)

    Begin block 0x98740
    prev=[0x11c], succ=[]
    =================================
    0x98760: v98760(0x49b) = CONST 
    0x98780: CALLPRIVATE v98760(0x49b)

    Begin block 0x97d40
    prev=[0x111], succ=[]
    =================================
    0x97d60: v97d60(0x488) = CONST 
    0x97d80: CALLPRIVATE v97d60(0x488)

    Begin block 0x97340
    prev=[0x106], succ=[]
    =================================
    0x97360: v97360(0x459) = CONST 
    0x97380: CALLPRIVATE v97360(0x459)

    Begin block 0x96940
    prev=[0xfb], succ=[]
    =================================
    0x96960: v96960(0x43a) = CONST 
    0x96980: CALLPRIVATE v96960(0x43a)

    Begin block 0x95f40
    prev=[0xf0], succ=[]
    =================================
    0x95f60: v95f60(0x427) = CONST 
    0x95f80: CALLPRIVATE v95f60(0x427)

    Begin block 0x95540
    prev=[0xe5], succ=[]
    =================================
    0x95560: v95560(0x403) = CONST 
    0x95580: CALLPRIVATE v95560(0x403)

    Begin block 0x94b40
    prev=[0xda], succ=[]
    =================================
    0x94b60: v94b60(0x3e1) = CONST 
    0x94b80: CALLPRIVATE v94b60(0x3e1)

    Begin block 0x94140
    prev=[0xcf], succ=[]
    =================================
    0x94160: v94160(0x3ce) = CONST 
    0x94180: CALLPRIVATE v94160(0x3ce)

    Begin block 0x93740
    prev=[0xc4], succ=[]
    =================================
    0x93760: v93760(0x3af) = CONST 
    0x93780: CALLPRIVATE v93760(0x3af)

    Begin block 0x92d40
    prev=[0xb9], succ=[]
    =================================
    0x92d60: v92d60(0x390) = CONST 
    0x92d80: CALLPRIVATE v92d60(0x390)

    Begin block 0x92340
    prev=[0xae], succ=[]
    =================================
    0x92360: v92360(0x32a) = CONST 
    0x92380: CALLPRIVATE v92360(0x32a)

    Begin block 0x91940
    prev=[0xa3], succ=[]
    =================================
    0x91960: v91960(0x317) = CONST 
    0x91980: CALLPRIVATE v91960(0x317)

    Begin block 0x90f40
    prev=[0x98], succ=[]
    =================================
    0x90f60: v90f60(0x301) = CONST 
    0x90f80: CALLPRIVATE v90f60(0x301)

    Begin block 0x90540
    prev=[0x8d], succ=[]
    =================================
    0x90560: v90560(0x2ee) = CONST 
    0x90580: CALLPRIVATE v90560(0x2ee)

    Begin block 0x8fb40
    prev=[0x82], succ=[]
    =================================
    0x8fb60: v8fb60(0x2d8) = CONST 
    0x8fb80: CALLPRIVATE v8fb60(0x2d8)

    Begin block 0x8f140
    prev=[0x77], succ=[]
    =================================
    0x8f160: v8f160(0x2af) = CONST 
    0x8f180: CALLPRIVATE v8f160(0x2af)

    Begin block 0x8e740
    prev=[0x6c], succ=[]
    =================================
    0x8e760: v8e760(0x287) = CONST 
    0x8e780: CALLPRIVATE v8e760(0x287)

    Begin block 0x8dd40
    prev=[0x61], succ=[]
    =================================
    0x8dd60: v8dd60(0x274) = CONST 
    0x8dd80: CALLPRIVATE v8dd60(0x274)

    Begin block 0x8d340
    prev=[0x56], succ=[]
    =================================
    0x8d360: v8d360(0x243) = CONST 
    0x8d380: CALLPRIVATE v8d360(0x243)

    Begin block 0x8c940
    prev=[0x4b], succ=[]
    =================================
    0x8c960: v8c960(0x22e) = CONST 
    0x8c980: CALLPRIVATE v8c960(0x22e)

    Begin block 0x8bf40
    prev=[0x40], succ=[]
    =================================
    0x8bf60: v8bf60(0x1f8) = CONST 
    0x8bf80: CALLPRIVATE v8bf60(0x1f8)

    Begin block 0x8b540
    prev=[0xd], succ=[]
    =================================
    0x8b560: v8b560(0x16e) = CONST 
    0x8b580: CALLPRIVATE v8b560(0x16e)

}

function 0x10c3(v10c3arg0) private {
    Begin block 0x10c3
    prev=[], succ=[0x1113, 0x3c2bc]
    =================================
    0x10c4: v10c4(0x1) = CONST 
    0x10c7: v10c7 = SLOAD v10c4(0x1)
    0x10c8: v10c8(0x1) = CONST 
    0x10cb: v10cb(0x1) = CONST 
    0x10cd: v10cd = AND v10cb(0x1), v10c7
    0x10ce: v10ce = ISZERO v10cd
    0x10cf: v10cf(0x100) = CONST 
    0x10d2: v10d2 = MUL v10cf(0x100), v10ce
    0x10d3: v10d3 = SUB v10d2, v10c8(0x1)
    0x10d4: v10d4 = AND v10d3, v10c7
    0x10d5: v10d5(0x2) = CONST 
    0x10d8: v10d8 = DIV v10d4, v10d5(0x2)
    0x10da: v10da(0x1f) = CONST 
    0x10dc: v10dc = ADD v10da(0x1f), v10d8
    0x10dd: v10dd(0x20) = CONST 
    0x10e1: v10e1 = DIV v10dc, v10dd(0x20)
    0x10e2: v10e2 = MUL v10e1, v10dd(0x20)
    0x10e3: v10e3(0x20) = CONST 
    0x10e5: v10e5 = ADD v10e3(0x20), v10e2
    0x10e6: v10e6(0x40) = CONST 
    0x10e8: v10e8 = MLOAD v10e6(0x40)
    0x10eb: v10eb = ADD v10e8, v10e5
    0x10ec: v10ec(0x40) = CONST 
    0x10ee: MSTORE v10ec(0x40), v10eb
    0x10f5: MSTORE v10e8, v10d8
    0x10f6: v10f6(0x20) = CONST 
    0x10f8: v10f8 = ADD v10f6(0x20), v10e8
    0x10fb: v10fb = SLOAD v10c4(0x1)
    0x10fc: v10fc(0x1) = CONST 
    0x10ff: v10ff(0x1) = CONST 
    0x1101: v1101 = AND v10ff(0x1), v10fb
    0x1102: v1102 = ISZERO v1101
    0x1103: v1103(0x100) = CONST 
    0x1106: v1106 = MUL v1103(0x100), v1102
    0x1107: v1107 = SUB v1106, v10fc(0x1)
    0x1108: v1108 = AND v1107, v10fb
    0x1109: v1109(0x2) = CONST 
    0x110c: v110c = DIV v1108, v1109(0x2)
    0x110e: v110e = ISZERO v110c
    0x110f: v110f(0x3c2bc) = CONST 
    0x1112: JUMPI v110f(0x3c2bc), v110e

    Begin block 0x1113
    prev=[0x10c3], succ=[0x111b, 0x6430x10c3]
    =================================
    0x1114: v1114(0x1f) = CONST 
    0x1116: v1116 = LT v1114(0x1f), v110c
    0x1117: v1117(0x643) = CONST 
    0x111a: JUMPI v1117(0x643), v1116

    Begin block 0x111b
    prev=[0x1113], succ=[0x3c2e3]
    =================================
    0x111b: v111b(0x100) = CONST 
    0x1120: v1120 = SLOAD v10c4(0x1)
    0x1121: v1121 = DIV v1120, v111b(0x100)
    0x1122: v1122 = MUL v1121, v111b(0x100)
    0x1124: MSTORE v10f8, v1122
    0x1126: v1126(0x20) = CONST 
    0x1128: v1128 = ADD v1126(0x20), v10f8
    0x112a: v112a(0x3c2e3) = CONST 
    0x112d: JUMP v112a(0x3c2e3)

    Begin block 0x3c2e3
    prev=[0x111b], succ=[]
    =================================
    0x3c2ea: RETURNPRIVATE v10c3arg0, v10e8, v10c3arg0

    Begin block 0x6430x10c3
    prev=[0x1113], succ=[0x6510x10c3]
    =================================
    0x6450x10c3: v10c3645 = ADD v10f8, v110c
    0x6480x10c3: v10c3648(0x0) = CONST 
    0x64a0x10c3: MSTORE v10c3648(0x0), v10c4(0x1)
    0x64b0x10c3: v10c364b(0x20) = CONST 
    0x64d0x10c3: v10c364d(0x0) = CONST 
    0x64f0x10c3: v10c364f = SHA3 v10c364d(0x0), v10c364b(0x20)
    0x4b220x10c3: v10c34b22(0x651) = CONST 
    0x4b420x10c3: JUMP v10c34b22(0x651)

    Begin block 0x6510x10c3
    prev=[0x6430x10c3, 0x6510x10c3], succ=[0x6510x10c3, 0x6650x10c3]
    =================================
    0x6510x10c3_0x0: v65110c3_0 = PHI v10f8, v10c365d
    0x6510x10c3_0x1: v65110c3_1 = PHI v10c3659, v10c364f
    0x6530x10c3: v10c3653 = SLOAD v65110c3_1
    0x6550x10c3: MSTORE v65110c3_0, v10c3653
    0x6570x10c3: v10c3657(0x1) = CONST 
    0x6590x10c3: v10c3659 = ADD v10c3657(0x1), v65110c3_1
    0x65b0x10c3: v10c365b(0x20) = CONST 
    0x65d0x10c3: v10c365d = ADD v10c365b(0x20), v65110c3_0
    0x6600x10c3: v10c3660 = GT v10c3645, v10c365d
    0x6610x10c3: v10c3661(0x651) = CONST 
    0x6640x10c3: JUMPI v10c3661(0x651), v10c3660

    Begin block 0x6650x10c3
    prev=[0x6510x10c3], succ=[0x3c4450x10c3]
    =================================
    0x6670x10c3: v10c3667 = SUB v10c365d, v10c3645
    0x6680x10c3: v10c3668(0x1f) = CONST 
    0x66a0x10c3: v10c366a = AND v10c3668(0x1f), v10c3667
    0x66c0x10c3: v10c366c = ADD v10c3645, v10c366a
    0x55220x10c3: v10c35522(0x3c445) = CONST 
    0x55420x10c3: JUMP v10c35522(0x3c445)

    Begin block 0x3c4450x10c3
    prev=[0x6650x10c3], succ=[]
    =================================
    0x3c44c0x10c3: RETURNPRIVATE v10c3arg0, v10e8, v10c3arg0

    Begin block 0x3c2bc
    prev=[0x10c3], succ=[]
    =================================
    0x3c2c3: RETURNPRIVATE v10c3arg0, v10e8, v10c3arg0

}

function 0x112e(v112earg0, v112earg1, v112earg2) private {
    Begin block 0x112e
    prev=[], succ=[0x3c30a]
    =================================
    0x112f: v112f(0x3c30a) = CONST 
    0x1132: v1132 = CALLER 
    0x1135: v1135(0x13a8) = CONST 
    0x1138: CALLPRIVATE v1135(0x13a8), v112earg0, v112earg1, v1132, v112f(0x3c30a)

    Begin block 0x3c30a
    prev=[0x112e], succ=[]
    =================================
    0x3c30d: RETURNPRIVATE v112earg2

}

function 0x1216(v1216arg0, v1216arg1) private {
    Begin block 0x1216
    prev=[], succ=[0x122d, 0x1231]
    =================================
    0x1217: v1217(0x6) = CONST 
    0x1219: v1219 = SLOAD v1217(0x6)
    0x121a: v121a = CALLER 
    0x121b: v121b(0x1) = CONST 
    0x121d: v121d(0xa0) = CONST 
    0x121f: v121f(0x2) = CONST 
    0x1221: v1221(0x10000000000000000000000000000000000000000) = EXP v121f(0x2), v121d(0xa0)
    0x1222: v1222(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1221(0x10000000000000000000000000000000000000000), v121b(0x1)
    0x1225: v1225 = AND v1222(0xffffffffffffffffffffffffffffffffffffffff), v121a
    0x1227: v1227 = AND v1219, v1222(0xffffffffffffffffffffffffffffffffffffffff)
    0x1228: v1228 = EQ v1227, v1225
    0x1229: v1229(0x1231) = CONST 
    0x122c: JUMPI v1229(0x1231), v1228

    Begin block 0x122d
    prev=[0x1216], succ=[]
    =================================
    0x122d: v122d(0x0) = CONST 
    0x1230: REVERT v122d(0x0), v122d(0x0)

    Begin block 0x1231
    prev=[0x1216], succ=[0x3c32d]
    =================================
    0x1232: v1232(0x1) = CONST 
    0x1236: v1236 = MLOAD v1216arg0
    0x1237: v1237(0x3c32d) = CONST 
    0x123c: v123c(0x20) = CONST 
    0x123e: v123e = ADD v123c(0x20), v1216arg0
    0x1240: v1240(0x159c) = CONST 
    0x1243: v1243_0 = CALLPRIVATE v1240(0x159c), v1236, v123e, v1232(0x1), v1237(0x3c32d)

    Begin block 0x3c32d
    prev=[0x1231], succ=[]
    =================================
    0x3c330: RETURNPRIVATE v1216arg1

}

function 0x1244(v1244arg0, v1244arg1) private {
    Begin block 0x1244
    prev=[], succ=[0x125b, 0x125f]
    =================================
    0x1245: v1245(0x6) = CONST 
    0x1247: v1247 = SLOAD v1245(0x6)
    0x1248: v1248 = CALLER 
    0x1249: v1249(0x1) = CONST 
    0x124b: v124b(0xa0) = CONST 
    0x124d: v124d(0x2) = CONST 
    0x124f: v124f(0x10000000000000000000000000000000000000000) = EXP v124d(0x2), v124b(0xa0)
    0x1250: v1250(0xffffffffffffffffffffffffffffffffffffffff) = SUB v124f(0x10000000000000000000000000000000000000000), v1249(0x1)
    0x1253: v1253 = AND v1250(0xffffffffffffffffffffffffffffffffffffffff), v1248
    0x1255: v1255 = AND v1247, v1250(0xffffffffffffffffffffffffffffffffffffffff)
    0x1256: v1256 = EQ v1255, v1253
    0x1257: v1257(0x125f) = CONST 
    0x125a: JUMPI v1257(0x125f), v1256

    Begin block 0x125b
    prev=[0x1244], succ=[]
    =================================
    0x125b: v125b(0x0) = CONST 
    0x125e: REVERT v125b(0x0), v125b(0x0)

    Begin block 0x125f
    prev=[0x1244], succ=[0x3c350]
    =================================
    0x1260: v1260(0x0) = CONST 
    0x1264: v1264 = MLOAD v1244arg0
    0x1265: v1265(0x3c350) = CONST 
    0x126a: v126a(0x20) = CONST 
    0x126c: v126c = ADD v126a(0x20), v1244arg0
    0x126e: v126e(0x159c) = CONST 
    0x1271: v1271_0 = CALLPRIVATE v126e(0x159c), v1264, v126c, v1260(0x0), v1265(0x3c350)

    Begin block 0x3c350
    prev=[0x125f], succ=[]
    =================================
    0x3c353: RETURNPRIVATE v1244arg1

}

function 0x12fd(v12fdarg0, v12fdarg1, v12fdarg2) private {
    Begin block 0x12fd
    prev=[], succ=[0x130b, 0x130c]
    =================================
    0x12fe: v12fe(0x0) = CONST 
    0x1302: v1302 = ADD v12fdarg0, v12fdarg1
    0x1305: v1305 = LT v1302, v12fdarg1
    0x1306: v1306 = ISZERO v1305
    0x1307: v1307(0x130c) = CONST 
    0x130a: JUMPI v1307(0x130c), v1306

    Begin block 0x130b
    prev=[0x12fd], succ=[]
    =================================
    0x130b: THROW 

    Begin block 0x130c
    prev=[0x12fd], succ=[]
    =================================
    0x1312: RETURNPRIVATE v12fdarg2, v1302

}

function 0x1313(v1313arg0, v1313arg1) private {
    Begin block 0x1313
    prev=[], succ=[0x1333, 0x3c373]
    =================================
    0x1314: v1314(0x1) = CONST 
    0x1316: v1316(0xa0) = CONST 
    0x1318: v1318(0x2) = CONST 
    0x131a: v131a(0x10000000000000000000000000000000000000000) = EXP v1318(0x2), v1316(0xa0)
    0x131b: v131b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v131a(0x10000000000000000000000000000000000000000), v1314(0x1)
    0x131d: v131d = AND v1313arg0, v131b(0xffffffffffffffffffffffffffffffffffffffff)
    0x131e: v131e(0x0) = CONST 
    0x1322: MSTORE v131e(0x0), v131d
    0x1323: v1323(0xb) = CONST 
    0x1325: v1325(0x20) = CONST 
    0x1327: MSTORE v1325(0x20), v1323(0xb)
    0x1328: v1328(0x40) = CONST 
    0x132b: v132b = SHA3 v131e(0x0), v1328(0x40)
    0x132c: v132c = SLOAD v132b
    0x132d: v132d = ISZERO v132c
    0x132e: v132e = ISZERO v132d
    0x132f: v132f(0x3c373) = CONST 
    0x1332: JUMPI v132f(0x3c373), v132e

    Begin block 0x1333
    prev=[0x1313], succ=[0x1344]
    =================================
    0x1333: v1333(0xc) = CONST 
    0x1336: v1336 = SLOAD v1333(0xc)
    0x1338: v1338(0x1344) = CONST 
    0x133c: v133c(0x1) = CONST 
    0x133f: v133f = ADD v1336, v133c(0x1)
    0x1340: v1340(0x161a) = CONST 
    0x1343: CALLPRIVATE v1340(0x161a), v133f, v1333(0xc), v1338(0x1344)

    Begin block 0x1344
    prev=[0x1333], succ=[0x136d, 0x136e]
    =================================
    0x1345: v1345(0x1) = CONST 
    0x1347: v1347(0xa0) = CONST 
    0x1349: v1349(0x2) = CONST 
    0x134b: v134b(0x10000000000000000000000000000000000000000) = EXP v1349(0x2), v1347(0xa0)
    0x134c: v134c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v134b(0x10000000000000000000000000000000000000000), v1345(0x1)
    0x134e: v134e = AND v1313arg0, v134c(0xffffffffffffffffffffffffffffffffffffffff)
    0x134f: v134f(0x0) = CONST 
    0x1353: MSTORE v134f(0x0), v134e
    0x1354: v1354(0xb) = CONST 
    0x1356: v1356(0x20) = CONST 
    0x1358: MSTORE v1356(0x20), v1354(0xb)
    0x1359: v1359(0x40) = CONST 
    0x135c: v135c = SHA3 v134f(0x0), v1359(0x40)
    0x135f: SSTORE v135c, v1336
    0x1360: v1360(0xc) = CONST 
    0x1363: v1363 = SLOAD v1360(0xc)
    0x1368: v1368 = LT v1336, v1363
    0x1369: v1369(0x136e) = CONST 
    0x136c: JUMPI v1369(0x136e), v1368

    Begin block 0x136d
    prev=[0x1344], succ=[]
    =================================
    0x136d: THROW 

    Begin block 0x136e
    prev=[0x1344], succ=[0x3c48e]
    =================================
    0x136f: v136f(0x0) = CONST 
    0x1373: MSTORE v136f(0x0), v1360(0xc)
    0x1374: v1374(0x20) = CONST 
    0x1378: v1378 = SHA3 v136f(0x0), v1374(0x20)
    0x1379: v1379 = ADD v1378, v1336
    0x137b: v137b = SLOAD v1379
    0x137c: v137c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1391: v1391(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v137c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1392: v1392 = AND v1391(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v137b
    0x1393: v1393(0x1) = CONST 
    0x1395: v1395(0xa0) = CONST 
    0x1397: v1397(0x2) = CONST 
    0x1399: v1399(0x10000000000000000000000000000000000000000) = EXP v1397(0x2), v1395(0xa0)
    0x139a: v139a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1399(0x10000000000000000000000000000000000000000), v1393(0x1)
    0x139e: v139e = AND v139a(0xffffffffffffffffffffffffffffffffffffffff), v1313arg0
    0x13a2: v13a2 = OR v139e, v1392
    0x13a4: SSTORE v1379, v13a2
    0x17722: v17722(0x3c48e) = CONST 
    0x17742: JUMP v17722(0x3c48e)

    Begin block 0x3c48e
    prev=[0x136e], succ=[]
    =================================
    0x3c490: RETURNPRIVATE v1313arg1

    Begin block 0x3c373
    prev=[0x1313], succ=[]
    =================================
    0x3c375: RETURNPRIVATE v1313arg1

}

function 0x13a8(v13a8arg0, v13a8arg1, v13a8arg2, v13a8arg3) private {
    Begin block 0x13a8
    prev=[], succ=[0x13d1, 0x13ed]
    =================================
    0x13a9: v13a9(0x1) = CONST 
    0x13ab: v13ab(0xa0) = CONST 
    0x13ad: v13ad(0x2) = CONST 
    0x13af: v13af(0x10000000000000000000000000000000000000000) = EXP v13ad(0x2), v13ab(0xa0)
    0x13b0: v13b0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13af(0x10000000000000000000000000000000000000000), v13a9(0x1)
    0x13b1: v13b1 = CALLER 
    0x13b2: v13b2 = AND v13b1, v13b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x13b3: v13b3(0x0) = CONST 
    0x13b7: MSTORE v13b3(0x0), v13b2
    0x13b8: v13b8(0xa) = CONST 
    0x13ba: v13ba(0x20) = CONST 
    0x13bc: MSTORE v13ba(0x20), v13b8(0xa)
    0x13bd: v13bd(0x40) = CONST 
    0x13c0: v13c0 = SHA3 v13b3(0x0), v13bd(0x40)
    0x13c1: v13c1 = SLOAD v13c0
    0x13c2: v13c2(0xff) = CONST 
    0x13c4: v13c4 = AND v13c2(0xff), v13c1
    0x13c5: v13c5 = ISZERO v13c4
    0x13c6: v13c6 = ISZERO v13c5
    0x13c7: v13c7(0x1) = CONST 
    0x13c9: v13c9 = EQ v13c7(0x1), v13c6
    0x13cb: v13cb = ISZERO v13c9
    0x13cd: v13cd(0x13ed) = CONST 
    0x13d0: JUMPI v13cd(0x13ed), v13c9

    Begin block 0x13d1
    prev=[0x13a8], succ=[0x13ed]
    =================================
    0x13d2: v13d2(0x1) = CONST 
    0x13d4: v13d4(0xa0) = CONST 
    0x13d6: v13d6(0x2) = CONST 
    0x13d8: v13d8(0x10000000000000000000000000000000000000000) = EXP v13d6(0x2), v13d4(0xa0)
    0x13d9: v13d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13d8(0x10000000000000000000000000000000000000000), v13d2(0x1)
    0x13da: v13da = CALLER 
    0x13db: v13db = AND v13da, v13d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x13dc: v13dc(0x0) = CONST 
    0x13e0: MSTORE v13dc(0x0), v13db
    0x13e1: v13e1(0x9) = CONST 
    0x13e3: v13e3(0x20) = CONST 
    0x13e5: MSTORE v13e3(0x20), v13e1(0x9)
    0x13e6: v13e6(0x40) = CONST 
    0x13e9: v13e9 = SHA3 v13dc(0x0), v13e6(0x40)
    0x13ea: v13ea = SLOAD v13e9
    0x13eb: v13eb = TIMESTAMP 
    0x13ec: v13ec = GT v13eb, v13ea
    0x18122: v18122(0x13ed) = CONST 
    0x18142: JUMP v18122(0x13ed)

    Begin block 0x13ed
    prev=[0x13a8, 0x13d1], succ=[0x13f4, 0x13f8]
    =================================
    0x13ed_0x0: v13ed_0 = PHI v13cb, v13ec
    0x13ee: v13ee = ISZERO v13ed_0
    0x13ef: v13ef = ISZERO v13ee
    0x13f0: v13f0(0x13f8) = CONST 
    0x13f3: JUMPI v13f0(0x13f8), v13ef

    Begin block 0x13f4
    prev=[0x13ed], succ=[]
    =================================
    0x13f4: v13f4(0x0) = CONST 
    0x13f7: REVERT v13f4(0x0), v13f4(0x0)

    Begin block 0x13f8
    prev=[0x13ed], succ=[0x1411, 0x141d]
    =================================
    0x13f9: v13f9(0x6) = CONST 
    0x13fb: v13fb = SLOAD v13f9(0x6)
    0x13fc: v13fc = CALLER 
    0x13fd: v13fd(0x1) = CONST 
    0x13ff: v13ff(0xa0) = CONST 
    0x1401: v1401(0x2) = CONST 
    0x1403: v1403(0x10000000000000000000000000000000000000000) = EXP v1401(0x2), v13ff(0xa0)
    0x1404: v1404(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1403(0x10000000000000000000000000000000000000000), v13fd(0x1)
    0x1407: v1407 = AND v1404(0xffffffffffffffffffffffffffffffffffffffff), v13fc
    0x1409: v1409 = AND v13fb, v1404(0xffffffffffffffffffffffffffffffffffffffff)
    0x140a: v140a = EQ v1409, v1407
    0x140c: v140c = ISZERO v140a
    0x140d: v140d(0x141d) = CONST 
    0x1410: JUMPI v140d(0x141d), v140c

    Begin block 0x1411
    prev=[0x13f8], succ=[0x141d]
    =================================
    0x1412: v1412(0xd) = CONST 
    0x1414: v1414 = SLOAD v1412(0xd)
    0x1415: v1415(0x100) = CONST 
    0x1419: v1419 = DIV v1414, v1415(0x100)
    0x141a: v141a(0xff) = CONST 
    0x141c: v141c = AND v141a(0xff), v1419
    0x18b22: v18b22(0x141d) = CONST 
    0x18b42: JUMP v18b22(0x141d)

    Begin block 0x141d
    prev=[0x13f8, 0x1411], succ=[0x1423, 0x1448]
    =================================
    0x141d_0x0: v141d_0 = PHI v140a, v141c
    0x141f: v141f(0x1448) = CONST 
    0x1422: JUMPI v141f(0x1448), v141d_0

    Begin block 0x1423
    prev=[0x141d], succ=[0x143c, 0x1448]
    =================================
    0x1424: v1424(0x7) = CONST 
    0x1426: v1426 = SLOAD v1424(0x7)
    0x1427: v1427 = CALLER 
    0x1428: v1428(0x1) = CONST 
    0x142a: v142a(0xa0) = CONST 
    0x142c: v142c(0x2) = CONST 
    0x142e: v142e(0x10000000000000000000000000000000000000000) = EXP v142c(0x2), v142a(0xa0)
    0x142f: v142f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v142e(0x10000000000000000000000000000000000000000), v1428(0x1)
    0x1432: v1432 = AND v142f(0xffffffffffffffffffffffffffffffffffffffff), v1427
    0x1434: v1434 = AND v1426, v142f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1435: v1435 = EQ v1434, v1432
    0x1437: v1437 = ISZERO v1435
    0x1438: v1438(0x1448) = CONST 
    0x143b: JUMPI v1438(0x1448), v1437

    Begin block 0x143c
    prev=[0x1423], succ=[0x1448]
    =================================
    0x143d: v143d(0xd) = CONST 
    0x143f: v143f = SLOAD v143d(0xd)
    0x1440: v1440(0x100) = CONST 
    0x1444: v1444 = DIV v143f, v1440(0x100)
    0x1445: v1445(0xff) = CONST 
    0x1447: v1447 = AND v1445(0xff), v1444
    0x19522: v19522(0x1448) = CONST 
    0x19542: JUMP v19522(0x1448)

    Begin block 0x1448
    prev=[0x141d, 0x1423, 0x143c], succ=[0x144e, 0x145b]
    =================================
    0x1448_0x0: v1448_0 = PHI v140a, v141c, v1435, v1447
    0x144a: v144a(0x145b) = CONST 
    0x144d: JUMPI v144a(0x145b), v1448_0

    Begin block 0x144e
    prev=[0x1448], succ=[0x145b]
    =================================
    0x144f: v144f(0xd) = CONST 
    0x1451: v1451 = SLOAD v144f(0xd)
    0x1452: v1452(0x100) = CONST 
    0x1456: v1456 = DIV v1451, v1452(0x100)
    0x1457: v1457(0xff) = CONST 
    0x1459: v1459 = AND v1457(0xff), v1456
    0x145a: v145a = ISZERO v1459
    0x19f22: v19f22(0x145b) = CONST 
    0x19f42: JUMP v19f22(0x145b)

    Begin block 0x145b
    prev=[0x1448, 0x144e], succ=[0x1462, 0x1466]
    =================================
    0x145b_0x0: v145b_0 = PHI v140a, v141c, v1435, v1447, v145a
    0x145c: v145c = ISZERO v145b_0
    0x145d: v145d = ISZERO v145c
    0x145e: v145e(0x1466) = CONST 
    0x1461: JUMPI v145e(0x1466), v145d

    Begin block 0x1462
    prev=[0x145b], succ=[]
    =================================
    0x1462: v1462(0x0) = CONST 
    0x1465: REVERT v1462(0x0), v1462(0x0)

    Begin block 0x1466
    prev=[0x145b], succ=[0x1477, 0x147b]
    =================================
    0x1467: v1467(0x1) = CONST 
    0x1469: v1469(0xa0) = CONST 
    0x146b: v146b(0x2) = CONST 
    0x146d: v146d(0x10000000000000000000000000000000000000000) = EXP v146b(0x2), v1469(0xa0)
    0x146e: v146e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v146d(0x10000000000000000000000000000000000000000), v1467(0x1)
    0x1470: v1470 = AND v13a8arg1, v146e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1471: v1471 = ISZERO v1470
    0x1472: v1472 = ISZERO v1471
    0x1473: v1473(0x147b) = CONST 
    0x1476: JUMPI v1473(0x147b), v1472

    Begin block 0x1477
    prev=[0x1466], succ=[]
    =================================
    0x1477: v1477(0x0) = CONST 
    0x147a: REVERT v1477(0x0), v1477(0x0)

    Begin block 0x147b
    prev=[0x1466], succ=[0x149d, 0x14a1]
    =================================
    0x147c: v147c(0x1) = CONST 
    0x147e: v147e(0xa0) = CONST 
    0x1480: v1480(0x2) = CONST 
    0x1482: v1482(0x10000000000000000000000000000000000000000) = EXP v1480(0x2), v147e(0xa0)
    0x1483: v1483(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1482(0x10000000000000000000000000000000000000000), v147c(0x1)
    0x1485: v1485 = AND v13a8arg2, v1483(0xffffffffffffffffffffffffffffffffffffffff)
    0x1486: v1486(0x0) = CONST 
    0x148a: MSTORE v1486(0x0), v1485
    0x148b: v148b(0x5) = CONST 
    0x148d: v148d(0x20) = CONST 
    0x148f: MSTORE v148d(0x20), v148b(0x5)
    0x1490: v1490(0x40) = CONST 
    0x1493: v1493 = SHA3 v1486(0x0), v1490(0x40)
    0x1494: v1494 = SLOAD v1493
    0x1497: v1497 = LT v1494, v13a8arg0
    0x1498: v1498 = ISZERO v1497
    0x1499: v1499(0x14a1) = CONST 
    0x149c: JUMPI v1499(0x14a1), v1498

    Begin block 0x149d
    prev=[0x147b], succ=[]
    =================================
    0x149d: v149d(0x0) = CONST 
    0x14a0: REVERT v149d(0x0), v149d(0x0)

    Begin block 0x14a1
    prev=[0x147b], succ=[0x14c3, 0x14c7]
    =================================
    0x14a2: v14a2(0x1) = CONST 
    0x14a4: v14a4(0xa0) = CONST 
    0x14a6: v14a6(0x2) = CONST 
    0x14a8: v14a8(0x10000000000000000000000000000000000000000) = EXP v14a6(0x2), v14a4(0xa0)
    0x14a9: v14a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14a8(0x10000000000000000000000000000000000000000), v14a2(0x1)
    0x14ab: v14ab = AND v13a8arg1, v14a9(0xffffffffffffffffffffffffffffffffffffffff)
    0x14ac: v14ac(0x0) = CONST 
    0x14b0: MSTORE v14ac(0x0), v14ab
    0x14b1: v14b1(0x5) = CONST 
    0x14b3: v14b3(0x20) = CONST 
    0x14b5: MSTORE v14b3(0x20), v14b1(0x5)
    0x14b6: v14b6(0x40) = CONST 
    0x14b9: v14b9 = SHA3 v14ac(0x0), v14b6(0x40)
    0x14ba: v14ba = SLOAD v14b9
    0x14bd: v14bd = ADD v14ba, v13a8arg0
    0x14be: v14be = GT v14bd, v14ba
    0x14bf: v14bf(0x14c7) = CONST 
    0x14c2: JUMPI v14bf(0x14c7), v14be

    Begin block 0x14c3
    prev=[0x14a1], succ=[]
    =================================
    0x14c3: v14c3(0x0) = CONST 
    0x14c6: REVERT v14c3(0x0), v14c3(0x0)

    Begin block 0x14c7
    prev=[0x14a1], succ=[0x1508]
    =================================
    0x14c9: v14c9(0x1) = CONST 
    0x14cb: v14cb(0xa0) = CONST 
    0x14cd: v14cd(0x2) = CONST 
    0x14cf: v14cf(0x10000000000000000000000000000000000000000) = EXP v14cd(0x2), v14cb(0xa0)
    0x14d0: v14d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14cf(0x10000000000000000000000000000000000000000), v14c9(0x1)
    0x14d3: v14d3 = AND v13a8arg1, v14d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x14d4: v14d4(0x0) = CONST 
    0x14d8: MSTORE v14d4(0x0), v14d3
    0x14d9: v14d9(0x5) = CONST 
    0x14db: v14db(0x20) = CONST 
    0x14dd: MSTORE v14db(0x20), v14d9(0x5)
    0x14de: v14de(0x40) = CONST 
    0x14e2: v14e2 = SHA3 v14d4(0x0), v14de(0x40)
    0x14e4: v14e4 = SLOAD v14e2
    0x14e7: v14e7 = AND v13a8arg2, v14d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x14e9: MSTORE v14d4(0x0), v14e7
    0x14ec: v14ec = SHA3 v14d4(0x0), v14de(0x40)
    0x14ee: v14ee = SLOAD v14ec
    0x14f1: v14f1 = SUB v14ee, v13a8arg0
    0x14f4: SSTORE v14ec, v14f1
    0x14f8: MSTORE v14d4(0x0), v14d3
    0x14fa: v14fa = SLOAD v14e2
    0x14fc: v14fc = ADD v13a8arg0, v14fa
    0x14fe: SSTORE v14e2, v14fc
    0x14ff: v14ff = ADD v14ee, v14e4
    0x1500: v1500(0x1508) = CONST 
    0x1504: v1504(0x1313) = CONST 
    0x1507: CALLPRIVATE v1504(0x1313), v13a8arg2, v1500(0x1508)

    Begin block 0x1508
    prev=[0x14c7], succ=[0x1511]
    =================================
    0x1509: v1509(0x1511) = CONST 
    0x150d: v150d(0x1313) = CONST 
    0x1510: CALLPRIVATE v150d(0x1313), v13a8arg1, v1509(0x1511)

    Begin block 0x1511
    prev=[0x1508], succ=[0x1583, 0x1584]
    =================================
    0x1513: v1513(0x1) = CONST 
    0x1515: v1515(0xa0) = CONST 
    0x1517: v1517(0x2) = CONST 
    0x1519: v1519(0x10000000000000000000000000000000000000000) = EXP v1517(0x2), v1515(0xa0)
    0x151a: v151a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1519(0x10000000000000000000000000000000000000000), v1513(0x1)
    0x151b: v151b = AND v151a(0xffffffffffffffffffffffffffffffffffffffff), v13a8arg1
    0x151d: v151d(0x1) = CONST 
    0x151f: v151f(0xa0) = CONST 
    0x1521: v1521(0x2) = CONST 
    0x1523: v1523(0x10000000000000000000000000000000000000000) = EXP v1521(0x2), v151f(0xa0)
    0x1524: v1524(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1523(0x10000000000000000000000000000000000000000), v151d(0x1)
    0x1525: v1525 = AND v1524(0xffffffffffffffffffffffffffffffffffffffff), v13a8arg2
    0x1526: v1526(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1548: v1548(0x40) = CONST 
    0x154a: v154a = MLOAD v1548(0x40)
    0x154d: MSTORE v154a, v13a8arg0
    0x154e: v154e(0x20) = CONST 
    0x1550: v1550 = ADD v154e(0x20), v154a
    0x1551: v1551(0x40) = CONST 
    0x1553: v1553 = MLOAD v1551(0x40)
    0x1556: v1556 = SUB v1550, v1553
    0x1558: LOG3 v1553, v1556, v1526(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1525, v151b
    0x1559: v1559(0x1) = CONST 
    0x155b: v155b(0xa0) = CONST 
    0x155d: v155d(0x2) = CONST 
    0x155f: v155f(0x10000000000000000000000000000000000000000) = EXP v155d(0x2), v155b(0xa0)
    0x1560: v1560(0xffffffffffffffffffffffffffffffffffffffff) = SUB v155f(0x10000000000000000000000000000000000000000), v1559(0x1)
    0x1563: v1563 = AND v13a8arg1, v1560(0xffffffffffffffffffffffffffffffffffffffff)
    0x1564: v1564(0x0) = CONST 
    0x1568: MSTORE v1564(0x0), v1563
    0x1569: v1569(0x5) = CONST 
    0x156b: v156b(0x20) = CONST 
    0x156d: MSTORE v156b(0x20), v1569(0x5)
    0x156e: v156e(0x40) = CONST 
    0x1572: v1572 = SHA3 v1564(0x0), v156e(0x40)
    0x1573: v1573 = SLOAD v1572
    0x1576: v1576 = AND v13a8arg2, v1560(0xffffffffffffffffffffffffffffffffffffffff)
    0x1578: MSTORE v1564(0x0), v1576
    0x157a: v157a = SHA3 v1564(0x0), v156e(0x40)
    0x157b: v157b = SLOAD v157a
    0x157c: v157c = ADD v157b, v1573
    0x157e: v157e = EQ v14ff, v157c
    0x157f: v157f(0x1584) = CONST 
    0x1582: JUMPI v157f(0x1584), v157e

    Begin block 0x1583
    prev=[0x1511], succ=[]
    =================================
    0x1583: THROW 

    Begin block 0x1584
    prev=[0x1511], succ=[]
    =================================
    0x1589: RETURNPRIVATE v13a8arg3

}

function 0x159c(v159carg0, v159carg1, v159carg2, v159carg3) private {
    Begin block 0x159c
    prev=[], succ=[0x15cd, 0x15dd]
    =================================
    0x159f: v159f = SLOAD v159carg2
    0x15a0: v15a0(0x1) = CONST 
    0x15a3: v15a3(0x1) = CONST 
    0x15a5: v15a5 = AND v15a3(0x1), v159f
    0x15a6: v15a6 = ISZERO v15a5
    0x15a7: v15a7(0x100) = CONST 
    0x15aa: v15aa = MUL v15a7(0x100), v15a6
    0x15ab: v15ab = SUB v15aa, v15a0(0x1)
    0x15ac: v15ac = AND v15ab, v159f
    0x15ad: v15ad(0x2) = CONST 
    0x15b0: v15b0 = DIV v15ac, v15ad(0x2)
    0x15b2: v15b2(0x0) = CONST 
    0x15b4: MSTORE v15b2(0x0), v159carg2
    0x15b5: v15b5(0x20) = CONST 
    0x15b7: v15b7(0x0) = CONST 
    0x15b9: v15b9 = SHA3 v15b7(0x0), v15b5(0x20)
    0x15bb: v15bb(0x1f) = CONST 
    0x15bd: v15bd = ADD v15bb(0x1f), v15b0
    0x15be: v15be(0x20) = CONST 
    0x15c1: v15c1 = DIV v15bd, v15be(0x20)
    0x15c3: v15c3 = ADD v15b9, v15c1
    0x15c6: v15c6(0x1f) = CONST 
    0x15c8: v15c8 = LT v15c6(0x1f), v159carg0
    0x15c9: v15c9(0x15dd) = CONST 
    0x15cc: JUMPI v15c9(0x15dd), v15c8

    Begin block 0x15cd
    prev=[0x159c], succ=[0x160a]
    =================================
    0x15ce: v15ce = MLOAD v159carg1
    0x15cf: v15cf(0xff) = CONST 
    0x15d1: v15d1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v15cf(0xff)
    0x15d2: v15d2 = AND v15d1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v15ce
    0x15d5: v15d5 = ADD v159carg0, v159carg0
    0x15d6: v15d6 = OR v15d5, v15d2
    0x15d8: SSTORE v159carg2, v15d6
    0x15d9: v15d9(0x160a) = CONST 
    0x15dc: JUMP v15d9(0x160a)

    Begin block 0x160a
    prev=[0x15dd, 0x15ef, 0x15cd], succ=[0x3c395]
    =================================
    0x160a_0x1: v160a_1 = PHI v15b9, v1604
    0x160c: v160c(0x3c395) = CONST 
    0x1612: v1612(0x1643) = CONST 
    0x1615: v1615_0 = CALLPRIVATE v1612(0x1643), v160a_1, v15c3, v160c(0x3c395)

    Begin block 0x3c395
    prev=[0x160a], succ=[]
    =================================
    0x3c398: RETURNPRIVATE v159carg3, v159carg2

    Begin block 0x15dd
    prev=[0x159c], succ=[0x15ec, 0x160a]
    =================================
    0x15e0: v15e0 = ADD v159carg0, v159carg0
    0x15e1: v15e1(0x1) = CONST 
    0x15e3: v15e3 = ADD v15e1(0x1), v15e0
    0x15e5: SSTORE v159carg2, v15e3
    0x15e7: v15e7 = ISZERO v159carg0
    0x15e8: v15e8(0x160a) = CONST 
    0x15eb: JUMPI v15e8(0x160a), v15e7

    Begin block 0x15ec
    prev=[0x15dd], succ=[0x15ef]
    =================================
    0x15ee: v15ee = ADD v159carg1, v159carg0
    0x1a922: v1a922(0x15ef) = CONST 
    0x1a942: JUMP v1a922(0x15ef)

    Begin block 0x15ef
    prev=[0x15ec, 0x15f8], succ=[0x15f8, 0x160a]
    =================================
    0x15ef_0x2: v15ef_2 = PHI v15ff, v159carg1
    0x15f2: v15f2 = GT v15ee, v15ef_2
    0x15f3: v15f3 = ISZERO v15f2
    0x15f4: v15f4(0x160a) = CONST 
    0x15f7: JUMPI v15f4(0x160a), v15f3

    Begin block 0x15f8
    prev=[0x15ef], succ=[0x15ef]
    =================================
    0x15f8_0x1: v15f8_1 = PHI v15b9, v1604
    0x15f8_0x2: v15f8_2 = PHI v15ff, v159carg1
    0x15f9: v15f9 = MLOAD v15f8_2
    0x15fb: SSTORE v15f8_1, v15f9
    0x15fd: v15fd(0x20) = CONST 
    0x15ff: v15ff = ADD v15fd(0x20), v15f8_2
    0x1602: v1602(0x1) = CONST 
    0x1604: v1604 = ADD v1602(0x1), v15f8_1
    0x1606: v1606(0x15ef) = CONST 
    0x1609: JUMP v1606(0x15ef)

}

function 0x161a(v161aarg0, v161aarg1, v161aarg2) private {
    Begin block 0x161a
    prev=[], succ=[0x1628, 0x3c3b8]
    =================================
    0x161c: v161c = SLOAD v161aarg1
    0x161f: SSTORE v161aarg1, v161aarg0
    0x1622: v1622 = ISZERO v161c
    0x1623: v1623 = GT v1622, v161aarg0
    0x1624: v1624(0x3c3b8) = CONST 
    0x1627: JUMPI v1624(0x3c3b8), v1623

    Begin block 0x1628
    prev=[0x161a], succ=[0x3c3dc]
    =================================
    0x1628: v1628(0x0) = CONST 
    0x162c: MSTORE v1628(0x0), v161aarg1
    0x162d: v162d(0x20) = CONST 
    0x1630: v1630 = SHA3 v1628(0x0), v162d(0x20)
    0x1631: v1631(0x3c3dc) = CONST 
    0x1636: v1636 = ADD v1630, v161c
    0x1639: v1639 = ADD v161aarg0, v1630
    0x163a: v163a(0x1643) = CONST 
    0x163d: v163d_0 = CALLPRIVATE v163a(0x1643), v1639, v1636, v1631(0x3c3dc)

    Begin block 0x3c3dc
    prev=[0x1628], succ=[]
    =================================
    0x3c3e0: RETURNPRIVATE v161aarg2

    Begin block 0x3c3b8
    prev=[0x161a], succ=[]
    =================================
    0x3c3bc: RETURNPRIVATE v161aarg2

}

function 0x1643(v1643arg0, v1643arg1, v1643arg2) private {
    Begin block 0x1643
    prev=[], succ=[0x3c400]
    =================================
    0x1644: v1644(0x3c400) = CONST 
    0x1b322: v1b322(0x1649) = CONST 
    0x1b342: v1b342_0 = CALLPRIVATE v1b322(0x1649), v1643arg0, v1643arg1, v1644(0x3c400)

    Begin block 0x3c400
    prev=[0x1643], succ=[]
    =================================
    0x3c402: RETURNPRIVATE v1643arg2, v1b342_0

}

function 0x1649(v1649arg0, v1649arg1, v1649arg2) private {
    Begin block 0x1649
    prev=[0x1652], succ=[0x1652, 0x3c422]
    =================================
    0x1649_0x0: v1649_0 = PHI v1658, v1649arg0
    0x164c: v164c = GT v1649arg1, v1649_0
    0x164d: v164d = ISZERO v164c
    0x164e: v164e(0x3c422) = CONST 
    0x1651: JUMPI v164e(0x3c422), v164d

    Begin block 0x1652
    prev=[0x1649], succ=[0x1649]
    =================================
    0x1652: v1652(0x0) = CONST 
    0x1652_0x0: v1652_0 = PHI v1658, v1649arg0
    0x1655: SSTORE v1652_0, v1652(0x0)
    0x1656: v1656(0x1) = CONST 
    0x1658: v1658 = ADD v1656(0x1), v1652_0
    0x1659: v1659(0x1649) = CONST 
    0x165c: JUMP v1659(0x1649)

    Begin block 0x1649
    prev=[0x1652], succ=[0x1652, 0x3c422]
    =================================
    0x1649_0x0: v1649_0 = PHI v1658, v1649arg0
    0x164c: v164c = GT v1649arg1, v1649_0
    0x164d: v164d = ISZERO v164c
    0x164e: v164e(0x3c422) = CONST 
    0x1651: JUMPI v164e(0x3c422), v164d

    Begin block 0x3c422
    prev=[0x1649], succ=[]
    =================================
    0x3c425: RETURNPRIVATE v1649arg2, v1649arg1

}

function fallback()() public {
    Begin block 0x169
    prev=[], succ=[]
    =================================
    0x16a: v16a(0x0) = CONST 
    0x16d: REVERT v16a(0x0), v16a(0x0)

}

function name()() public {
    Begin block 0x16e
    prev=[], succ=[0x175, 0x179]
    =================================
    0x16f: v16f = CALLVALUE 
    0x170: v170 = ISZERO v16f
    0x171: v171(0x179) = CONST 
    0x174: JUMPI v171(0x179), v170

    Begin block 0x175
    prev=[0x16e], succ=[]
    =================================
    0x175: v175(0x0) = CONST 
    0x178: REVERT v175(0x0), v175(0x0)

    Begin block 0x179
    prev=[0x16e], succ=[0x366a4]
    =================================
    0x17a: v17a(0x366a4) = CONST 
    0x17d: v17d(0x5d8) = CONST 
    0x180: v180_0, v180_1 = CALLPRIVATE v17d(0x5d8), v17a(0x366a4)

    Begin block 0x366a4
    prev=[0x179], succ=[0x1a50x16e]
    =================================
    0x366a5: v366a5(0x40) = CONST 
    0x366a7: v366a7 = MLOAD v366a5(0x40)
    0x366a8: v366a8(0x20) = CONST 
    0x366ac: MSTORE v366a7, v366a8(0x20)
    0x366b0: v366b0 = ADD v366a7, v366a8(0x20)
    0x366b4: v366b4 = MLOAD v180_0
    0x366b6: MSTORE v366b0, v366b4
    0x366b7: v366b7(0x20) = CONST 
    0x366b9: v366b9 = ADD v366b7(0x20), v366b0
    0x366bd: v366bd = MLOAD v180_0
    0x366bf: v366bf(0x20) = CONST 
    0x366c1: v366c1 = ADD v366bf(0x20), v180_0
    0x366c6: v366c6(0x0) = CONST 
    0x39245: v39245(0x1a5) = CONST 
    0x39265: JUMP v39245(0x1a5)

    Begin block 0x1a50x16e
    prev=[0x366a4, 0x1ae0x16e], succ=[0x1bd0x16e, 0x1ae0x16e]
    =================================
    0x1a50x16e_0x0: v1a516e_0 = PHI v366c6(0x0), v16e1b8
    0x1a80x16e: v16e1a8 = LT v1a516e_0, v366bd
    0x1a90x16e: v16e1a9 = ISZERO v16e1a8
    0x1aa0x16e: v16e1aa(0x1bd) = CONST 
    0x1ad0x16e: JUMPI v16e1aa(0x1bd), v16e1a9

    Begin block 0x1bd0x16e
    prev=[0x1a50x16e], succ=[0x1ea0x16e, 0x1d10x16e]
    =================================
    0x1c60x16e: v16e1c6 = ADD v366bd, v366b9
    0x1c80x16e: v16e1c8(0x1f) = CONST 
    0x1ca0x16e: v16e1ca = AND v16e1c8(0x1f), v366bd
    0x1cc0x16e: v16e1cc = ISZERO v16e1ca
    0x1cd0x16e: v16e1cd(0x1ea) = CONST 
    0x1d00x16e: JUMPI v16e1cd(0x1ea), v16e1cc

    Begin block 0x1ea0x16e
    prev=[0x1bd0x16e, 0x1d10x16e], succ=[]
    =================================
    0x1ea0x16e_0x1: v1ea16e_1 = PHI v16e1e7, v16e1c6
    0x1f00x16e: v16e1f0(0x40) = CONST 
    0x1f20x16e: v16e1f2 = MLOAD v16e1f0(0x40)
    0x1f50x16e: v16e1f5 = SUB v1ea16e_1, v16e1f2
    0x1f70x16e: RETURN v16e1f2, v16e1f5

    Begin block 0x1d10x16e
    prev=[0x1bd0x16e], succ=[0x1ea0x16e]
    =================================
    0x1d30x16e: v16e1d3 = SUB v16e1c6, v16e1ca
    0x1d50x16e: v16e1d5 = MLOAD v16e1d3
    0x1d60x16e: v16e1d6(0x1) = CONST 
    0x1d90x16e: v16e1d9(0x20) = CONST 
    0x1db0x16e: v16e1db = SUB v16e1d9(0x20), v16e1ca
    0x1dc0x16e: v16e1dc(0x100) = CONST 
    0x1df0x16e: v16e1df = EXP v16e1dc(0x100), v16e1db
    0x1e00x16e: v16e1e0 = SUB v16e1df, v16e1d6(0x1)
    0x1e10x16e: v16e1e1 = NOT v16e1e0
    0x1e20x16e: v16e1e2 = AND v16e1e1, v16e1d5
    0x1e40x16e: MSTORE v16e1d3, v16e1e2
    0x1e50x16e: v16e1e5(0x20) = CONST 
    0x1e70x16e: v16e1e7 = ADD v16e1e5(0x20), v16e1d3
    0x37220x16e: v16e3722(0x1ea) = CONST 
    0x37420x16e: JUMP v16e3722(0x1ea)

    Begin block 0x1ae0x16e
    prev=[0x1a50x16e], succ=[0x1a50x16e]
    =================================
    0x1ae0x16e_0x0: v1ae16e_0 = PHI v366c6(0x0), v16e1b8
    0x1b00x16e: v16e1b0 = ADD v366c1, v1ae16e_0
    0x1b10x16e: v16e1b1 = MLOAD v16e1b0
    0x1b40x16e: v16e1b4 = ADD v1ae16e_0, v366b9
    0x1b50x16e: MSTORE v16e1b4, v16e1b1
    0x1b60x16e: v16e1b6(0x20) = CONST 
    0x1b80x16e: v16e1b8 = ADD v16e1b6(0x20), v1ae16e_0
    0x1b90x16e: v16e1b9(0x1a5) = CONST 
    0x1bc0x16e: JUMP v16e1b9(0x1a5)

}

function approve(address,uint256)() public {
    Begin block 0x1f8
    prev=[], succ=[0x1ff, 0x203]
    =================================
    0x1f9: v1f9 = CALLVALUE 
    0x1fa: v1fa = ISZERO v1f9
    0x1fb: v1fb(0x203) = CONST 
    0x1fe: JUMPI v1fb(0x203), v1fa

    Begin block 0x1ff
    prev=[0x1f8], succ=[]
    =================================
    0x1ff: v1ff(0x0) = CONST 
    0x202: REVERT v1ff(0x0), v1ff(0x0)

    Begin block 0x203
    prev=[0x1f8], succ=[0x676]
    =================================
    0x204: v204(0x39285) = CONST 
    0x207: v207(0x1) = CONST 
    0x209: v209(0xa0) = CONST 
    0x20b: v20b(0x2) = CONST 
    0x20d: v20d(0x10000000000000000000000000000000000000000) = EXP v20b(0x2), v209(0xa0)
    0x20e: v20e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v20d(0x10000000000000000000000000000000000000000), v207(0x1)
    0x20f: v20f(0x4) = CONST 
    0x211: v211 = CALLDATALOAD v20f(0x4)
    0x212: v212 = AND v211, v20e(0xffffffffffffffffffffffffffffffffffffffff)
    0x213: v213(0x24) = CONST 
    0x215: v215 = CALLDATALOAD v213(0x24)
    0x216: v216(0x676) = CONST 
    0x219: JUMP v216(0x676)

    Begin block 0x676
    prev=[0x203], succ=[0x69f, 0x6bb]
    =================================
    0x677: v677(0x1) = CONST 
    0x679: v679(0xa0) = CONST 
    0x67b: v67b(0x2) = CONST 
    0x67d: v67d(0x10000000000000000000000000000000000000000) = EXP v67b(0x2), v679(0xa0)
    0x67e: v67e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v67d(0x10000000000000000000000000000000000000000), v677(0x1)
    0x67f: v67f = CALLER 
    0x680: v680 = AND v67f, v67e(0xffffffffffffffffffffffffffffffffffffffff)
    0x681: v681(0x0) = CONST 
    0x685: MSTORE v681(0x0), v680
    0x686: v686(0xa) = CONST 
    0x688: v688(0x20) = CONST 
    0x68a: MSTORE v688(0x20), v686(0xa)
    0x68b: v68b(0x40) = CONST 
    0x68e: v68e = SHA3 v681(0x0), v68b(0x40)
    0x68f: v68f = SLOAD v68e
    0x690: v690(0xff) = CONST 
    0x692: v692 = AND v690(0xff), v68f
    0x693: v693 = ISZERO v692
    0x694: v694 = ISZERO v693
    0x695: v695(0x1) = CONST 
    0x697: v697 = EQ v695(0x1), v694
    0x699: v699 = ISZERO v697
    0x69b: v69b(0x6bb) = CONST 
    0x69e: JUMPI v69b(0x6bb), v697

    Begin block 0x69f
    prev=[0x676], succ=[0x6bb]
    =================================
    0x6a0: v6a0(0x1) = CONST 
    0x6a2: v6a2(0xa0) = CONST 
    0x6a4: v6a4(0x2) = CONST 
    0x6a6: v6a6(0x10000000000000000000000000000000000000000) = EXP v6a4(0x2), v6a2(0xa0)
    0x6a7: v6a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a6(0x10000000000000000000000000000000000000000), v6a0(0x1)
    0x6a8: v6a8 = CALLER 
    0x6a9: v6a9 = AND v6a8, v6a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x6aa: v6aa(0x0) = CONST 
    0x6ae: MSTORE v6aa(0x0), v6a9
    0x6af: v6af(0x9) = CONST 
    0x6b1: v6b1(0x20) = CONST 
    0x6b3: MSTORE v6b1(0x20), v6af(0x9)
    0x6b4: v6b4(0x40) = CONST 
    0x6b7: v6b7 = SHA3 v6aa(0x0), v6b4(0x40)
    0x6b8: v6b8 = SLOAD v6b7
    0x6b9: v6b9 = TIMESTAMP 
    0x6ba: v6ba = GT v6b9, v6b8
    0x5f22: v5f22(0x6bb) = CONST 
    0x5f42: JUMP v5f22(0x6bb)

    Begin block 0x6bb
    prev=[0x676, 0x69f], succ=[0x6c2, 0x6c6]
    =================================
    0x6bb_0x0: v6bb_0 = PHI v699, v6ba
    0x6bc: v6bc = ISZERO v6bb_0
    0x6bd: v6bd = ISZERO v6bc
    0x6be: v6be(0x6c6) = CONST 
    0x6c1: JUMPI v6be(0x6c6), v6bd

    Begin block 0x6c2
    prev=[0x6bb], succ=[]
    =================================
    0x6c2: v6c2(0x0) = CONST 
    0x6c5: REVERT v6c2(0x0), v6c2(0x0)

    Begin block 0x6c6
    prev=[0x6bb], succ=[0x6df, 0x6eb]
    =================================
    0x6c7: v6c7(0x6) = CONST 
    0x6c9: v6c9 = SLOAD v6c7(0x6)
    0x6ca: v6ca = CALLER 
    0x6cb: v6cb(0x1) = CONST 
    0x6cd: v6cd(0xa0) = CONST 
    0x6cf: v6cf(0x2) = CONST 
    0x6d1: v6d1(0x10000000000000000000000000000000000000000) = EXP v6cf(0x2), v6cd(0xa0)
    0x6d2: v6d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d1(0x10000000000000000000000000000000000000000), v6cb(0x1)
    0x6d5: v6d5 = AND v6d2(0xffffffffffffffffffffffffffffffffffffffff), v6ca
    0x6d7: v6d7 = AND v6c9, v6d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x6d8: v6d8 = EQ v6d7, v6d5
    0x6da: v6da = ISZERO v6d8
    0x6db: v6db(0x6eb) = CONST 
    0x6de: JUMPI v6db(0x6eb), v6da

    Begin block 0x6df
    prev=[0x6c6], succ=[0x6eb]
    =================================
    0x6e0: v6e0(0xd) = CONST 
    0x6e2: v6e2 = SLOAD v6e0(0xd)
    0x6e3: v6e3(0x100) = CONST 
    0x6e7: v6e7 = DIV v6e2, v6e3(0x100)
    0x6e8: v6e8(0xff) = CONST 
    0x6ea: v6ea = AND v6e8(0xff), v6e7
    0x6922: v6922(0x6eb) = CONST 
    0x6942: JUMP v6922(0x6eb)

    Begin block 0x6eb
    prev=[0x6c6, 0x6df], succ=[0x6f1, 0x716]
    =================================
    0x6eb_0x0: v6eb_0 = PHI v6d8, v6ea
    0x6ed: v6ed(0x716) = CONST 
    0x6f0: JUMPI v6ed(0x716), v6eb_0

    Begin block 0x6f1
    prev=[0x6eb], succ=[0x70a, 0x716]
    =================================
    0x6f2: v6f2(0x7) = CONST 
    0x6f4: v6f4 = SLOAD v6f2(0x7)
    0x6f5: v6f5 = CALLER 
    0x6f6: v6f6(0x1) = CONST 
    0x6f8: v6f8(0xa0) = CONST 
    0x6fa: v6fa(0x2) = CONST 
    0x6fc: v6fc(0x10000000000000000000000000000000000000000) = EXP v6fa(0x2), v6f8(0xa0)
    0x6fd: v6fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6fc(0x10000000000000000000000000000000000000000), v6f6(0x1)
    0x700: v700 = AND v6fd(0xffffffffffffffffffffffffffffffffffffffff), v6f5
    0x702: v702 = AND v6f4, v6fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x703: v703 = EQ v702, v700
    0x705: v705 = ISZERO v703
    0x706: v706(0x716) = CONST 
    0x709: JUMPI v706(0x716), v705

    Begin block 0x70a
    prev=[0x6f1], succ=[0x716]
    =================================
    0x70b: v70b(0xd) = CONST 
    0x70d: v70d = SLOAD v70b(0xd)
    0x70e: v70e(0x100) = CONST 
    0x712: v712 = DIV v70d, v70e(0x100)
    0x713: v713(0xff) = CONST 
    0x715: v715 = AND v713(0xff), v712
    0x7322: v7322(0x716) = CONST 
    0x7342: JUMP v7322(0x716)

    Begin block 0x716
    prev=[0x6eb, 0x6f1, 0x70a], succ=[0x71c, 0x729]
    =================================
    0x716_0x0: v716_0 = PHI v6d8, v6ea, v703, v715
    0x718: v718(0x729) = CONST 
    0x71b: JUMPI v718(0x729), v716_0

    Begin block 0x71c
    prev=[0x716], succ=[0x729]
    =================================
    0x71d: v71d(0xd) = CONST 
    0x71f: v71f = SLOAD v71d(0xd)
    0x720: v720(0x100) = CONST 
    0x724: v724 = DIV v71f, v720(0x100)
    0x725: v725(0xff) = CONST 
    0x727: v727 = AND v725(0xff), v724
    0x728: v728 = ISZERO v727
    0x7d22: v7d22(0x729) = CONST 
    0x7d42: JUMP v7d22(0x729)

    Begin block 0x729
    prev=[0x716, 0x71c], succ=[0x730, 0x734]
    =================================
    0x729_0x0: v729_0 = PHI v6d8, v6ea, v703, v715, v728
    0x72a: v72a = ISZERO v729_0
    0x72b: v72b = ISZERO v72a
    0x72c: v72c(0x734) = CONST 
    0x72f: JUMPI v72c(0x734), v72b

    Begin block 0x730
    prev=[0x729], succ=[]
    =================================
    0x730: v730(0x0) = CONST 
    0x733: REVERT v730(0x0), v730(0x0)

    Begin block 0x734
    prev=[0x729], succ=[0x39285]
    =================================
    0x735: v735(0x1) = CONST 
    0x737: v737(0xa0) = CONST 
    0x739: v739(0x2) = CONST 
    0x73b: v73b(0x10000000000000000000000000000000000000000) = EXP v739(0x2), v737(0xa0)
    0x73c: v73c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v73b(0x10000000000000000000000000000000000000000), v735(0x1)
    0x73d: v73d = CALLER 
    0x73f: v73f = AND v73c(0xffffffffffffffffffffffffffffffffffffffff), v73d
    0x740: v740(0x0) = CONST 
    0x744: MSTORE v740(0x0), v73f
    0x745: v745(0x4) = CONST 
    0x747: v747(0x20) = CONST 
    0x74b: MSTORE v747(0x20), v745(0x4)
    0x74c: v74c(0x40) = CONST 
    0x750: v750 = SHA3 v740(0x0), v74c(0x40)
    0x753: v753 = AND v212, v73c(0xffffffffffffffffffffffffffffffffffffffff)
    0x756: MSTORE v740(0x0), v753
    0x75a: MSTORE v747(0x20), v750
    0x75e: v75e = SHA3 v740(0x0), v74c(0x40)
    0x761: SSTORE v75e, v215
    0x762: v762(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x786: v786 = MLOAD v74c(0x40)
    0x789: MSTORE v786, v215
    0x78a: v78a(0x20) = CONST 
    0x78c: v78c = ADD v78a(0x20), v786
    0x78d: v78d(0x40) = CONST 
    0x78f: v78f = MLOAD v78d(0x40)
    0x792: v792 = SUB v78c, v78f
    0x794: LOG3 v78f, v792, v762(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v73f, v753
    0x796: v796(0x1) = CONST 
    0x79c: JUMP v204(0x39285)

    Begin block 0x39285
    prev=[0x734], succ=[]
    =================================
    0x39286: v39286(0x40) = CONST 
    0x39288: v39288 = MLOAD v39286(0x40)
    0x3928a: v3928a = ISZERO v796(0x1)
    0x3928b: v3928b = ISZERO v3928a
    0x3928d: MSTORE v39288, v3928b
    0x3928e: v3928e(0x20) = CONST 
    0x39290: v39290 = ADD v3928e(0x20), v39288
    0x39291: v39291(0x40) = CONST 
    0x39293: v39293 = MLOAD v39291(0x40)
    0x39296: v39296 = SUB v39290, v39293
    0x39298: RETURN v39293, v39296

}

function issueFirstRoundToken()() public {
    Begin block 0x22e
    prev=[], succ=[0x235, 0x239]
    =================================
    0x22f: v22f = CALLVALUE 
    0x230: v230 = ISZERO v22f
    0x231: v231(0x239) = CONST 
    0x234: JUMPI v231(0x239), v230

    Begin block 0x235
    prev=[0x22e], succ=[]
    =================================
    0x235: v235(0x0) = CONST 
    0x238: REVERT v235(0x0), v235(0x0)

    Begin block 0x239
    prev=[0x22e], succ=[0x79d]
    =================================
    0x23a: v23a(0x392b8) = CONST 
    0x23d: v23d(0x79d) = CONST 
    0x240: JUMP v23d(0x79d)

    Begin block 0x79d
    prev=[0x239], succ=[0x7b4, 0x7b8]
    =================================
    0x79e: v79e(0x6) = CONST 
    0x7a0: v7a0 = SLOAD v79e(0x6)
    0x7a1: v7a1 = CALLER 
    0x7a2: v7a2(0x1) = CONST 
    0x7a4: v7a4(0xa0) = CONST 
    0x7a6: v7a6(0x2) = CONST 
    0x7a8: v7a8(0x10000000000000000000000000000000000000000) = EXP v7a6(0x2), v7a4(0xa0)
    0x7a9: v7a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7a8(0x10000000000000000000000000000000000000000), v7a2(0x1)
    0x7ac: v7ac = AND v7a9(0xffffffffffffffffffffffffffffffffffffffff), v7a1
    0x7ae: v7ae = AND v7a0, v7a9(0xffffffffffffffffffffffffffffffffffffffff)
    0x7af: v7af = EQ v7ae, v7ac
    0x7b0: v7b0(0x7b8) = CONST 
    0x7b3: JUMPI v7b0(0x7b8), v7af

    Begin block 0x7b4
    prev=[0x79d], succ=[]
    =================================
    0x7b4: v7b4(0x0) = CONST 
    0x7b7: REVERT v7b4(0x0), v7b4(0x0)

    Begin block 0x7b8
    prev=[0x79d], succ=[0x7c4, 0x7c8]
    =================================
    0x7b9: v7b9(0xd) = CONST 
    0x7bb: v7bb = SLOAD v7b9(0xd)
    0x7bc: v7bc(0xff) = CONST 
    0x7be: v7be = AND v7bc(0xff), v7bb
    0x7bf: v7bf = ISZERO v7be
    0x7c0: v7c0(0x7c8) = CONST 
    0x7c3: JUMPI v7c0(0x7c8), v7bf

    Begin block 0x7c4
    prev=[0x7b8], succ=[]
    =================================
    0x7c4: v7c4(0x0) = CONST 
    0x7c7: REVERT v7c4(0x0), v7c4(0x0)

    Begin block 0x7c8
    prev=[0x7b8], succ=[0x7f5]
    =================================
    0x7c9: v7c9(0x3) = CONST 
    0x7cb: v7cb = SLOAD v7c9(0x3)
    0x7cc: v7cc(0x6) = CONST 
    0x7ce: v7ce = SLOAD v7cc(0x6)
    0x7cf: v7cf(0x1) = CONST 
    0x7d1: v7d1(0xa0) = CONST 
    0x7d3: v7d3(0x2) = CONST 
    0x7d5: v7d5(0x10000000000000000000000000000000000000000) = EXP v7d3(0x2), v7d1(0xa0)
    0x7d6: v7d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d5(0x10000000000000000000000000000000000000000), v7cf(0x1)
    0x7d7: v7d7 = AND v7d6(0xffffffffffffffffffffffffffffffffffffffff), v7ce
    0x7d8: v7d8(0x0) = CONST 
    0x7dc: MSTORE v7d8(0x0), v7d7
    0x7dd: v7dd(0x5) = CONST 
    0x7df: v7df(0x20) = CONST 
    0x7e1: MSTORE v7df(0x20), v7dd(0x5)
    0x7e2: v7e2(0x40) = CONST 
    0x7e5: v7e5 = SHA3 v7d8(0x0), v7e2(0x40)
    0x7e6: v7e6 = SLOAD v7e5
    0x7e7: v7e7(0x7f5) = CONST 
    0x7eb: v7eb(0xffffffff) = CONST 
    0x7f0: v7f0(0x12fd) = CONST 
    0x7f3: v7f3(0x12fd) = AND v7f0(0x12fd), v7eb(0xffffffff)
    0x7f4: v7f4_0 = CALLPRIVATE v7f3(0x12fd), v7cb, v7e6, v7e7(0x7f5)

    Begin block 0x7f5
    prev=[0x7c8], succ=[0x895]
    =================================
    0x7f6: v7f6(0x6) = CONST 
    0x7f9: v7f9 = SLOAD v7f6(0x6)
    0x7fa: v7fa(0x1) = CONST 
    0x7fc: v7fc(0xa0) = CONST 
    0x7fe: v7fe(0x2) = CONST 
    0x800: v800(0x10000000000000000000000000000000000000000) = EXP v7fe(0x2), v7fc(0xa0)
    0x801: v801(0xffffffffffffffffffffffffffffffffffffffff) = SUB v800(0x10000000000000000000000000000000000000000), v7fa(0x1)
    0x804: v804 = AND v801(0xffffffffffffffffffffffffffffffffffffffff), v7f9
    0x805: v805(0x0) = CONST 
    0x809: MSTORE v805(0x0), v804
    0x80a: v80a(0x5) = CONST 
    0x80c: v80c(0x20) = CONST 
    0x80e: MSTORE v80c(0x20), v80a(0x5)
    0x80f: v80f(0x40) = CONST 
    0x813: v813 = SHA3 v805(0x0), v80f(0x40)
    0x817: SSTORE v813, v7f4_0
    0x818: v818(0xe) = CONST 
    0x81b: v81b = SLOAD v818(0xe)
    0x81c: v81c(0x1) = CONST 
    0x81f: v81f = ADD v81b, v81c(0x1)
    0x822: SSTORE v818(0xe), v81f
    0x824: v824 = SLOAD v7f6(0x6)
    0x825: v825(0x3) = CONST 
    0x827: v827 = SLOAD v825(0x3)
    0x828: v828(0xe316e9c07bf6ee91102f762d73f95b6cab9dcc157278814c7408906855c6a3a6) = CONST 
    0x84d: v84d = AND v801(0xffffffffffffffffffffffffffffffffffffffff), v824
    0x850: v850 = MLOAD v80f(0x40)
    0x853: MSTORE v850, v81b
    0x854: v854(0x1) = CONST 
    0x856: v856(0xa0) = CONST 
    0x858: v858(0x2) = CONST 
    0x85a: v85a(0x10000000000000000000000000000000000000000) = EXP v858(0x2), v856(0xa0)
    0x85b: v85b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v85a(0x10000000000000000000000000000000000000000), v854(0x1)
    0x85e: v85e = AND v84d, v85b(0xffffffffffffffffffffffffffffffffffffffff)
    0x85f: v85f(0x20) = CONST 
    0x862: v862 = ADD v850, v85f(0x20)
    0x863: MSTORE v862, v85e
    0x864: v864(0x40) = CONST 
    0x868: v868 = ADD v850, v864(0x40)
    0x86c: MSTORE v868, v805(0x0)
    0x86d: v86d(0x60) = CONST 
    0x870: v870 = ADD v850, v86d(0x60)
    0x874: MSTORE v870, v827
    0x875: v875(0x80) = CONST 
    0x879: v879 = ADD v850, v875(0x80)
    0x87b: v87b = MLOAD v864(0x40)
    0x87e: v87e = SUB v879, v87b
    0x880: LOG1 v87b, v87e, v828(0xe316e9c07bf6ee91102f762d73f95b6cab9dcc157278814c7408906855c6a3a6)
    0x881: v881(0x6) = CONST 
    0x883: v883 = SLOAD v881(0x6)
    0x884: v884(0x895) = CONST 
    0x888: v888(0x1) = CONST 
    0x88a: v88a(0xa0) = CONST 
    0x88c: v88c(0x2) = CONST 
    0x88e: v88e(0x10000000000000000000000000000000000000000) = EXP v88c(0x2), v88a(0xa0)
    0x88f: v88f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v88e(0x10000000000000000000000000000000000000000), v888(0x1)
    0x890: v890 = AND v88f(0xffffffffffffffffffffffffffffffffffffffff), v883
    0x891: v891(0x1313) = CONST 
    0x894: CALLPRIVATE v891(0x1313), v890, v884(0x895)

    Begin block 0x895
    prev=[0x7f5], succ=[0x392b8]
    =================================
    0x896: v896(0xd) = CONST 
    0x899: v899 = SLOAD v896(0xd)
    0x89a: v89a(0xff) = CONST 
    0x89c: v89c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v89a(0xff)
    0x89d: v89d = AND v89c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v899
    0x89e: v89e(0x1) = CONST 
    0x8a0: v8a0 = OR v89e(0x1), v89d
    0x8a2: SSTORE v896(0xd), v8a0
    0x8a3: JUMP v23a(0x392b8)

    Begin block 0x392b8
    prev=[0x895], succ=[]
    =================================
    0x392b9: STOP 

}

function accountLockupTime(address)() public {
    Begin block 0x243
    prev=[], succ=[0x24a, 0x24e]
    =================================
    0x244: v244 = CALLVALUE 
    0x245: v245 = ISZERO v244
    0x246: v246(0x24e) = CONST 
    0x249: JUMPI v246(0x24e), v245

    Begin block 0x24a
    prev=[0x243], succ=[]
    =================================
    0x24a: v24a(0x0) = CONST 
    0x24d: REVERT v24a(0x0), v24a(0x0)

    Begin block 0x24e
    prev=[0x243], succ=[0x8a4]
    =================================
    0x24f: v24f(0x392d9) = CONST 
    0x252: v252(0x1) = CONST 
    0x254: v254(0xa0) = CONST 
    0x256: v256(0x2) = CONST 
    0x258: v258(0x10000000000000000000000000000000000000000) = EXP v256(0x2), v254(0xa0)
    0x259: v259(0xffffffffffffffffffffffffffffffffffffffff) = SUB v258(0x10000000000000000000000000000000000000000), v252(0x1)
    0x25a: v25a(0x4) = CONST 
    0x25c: v25c = CALLDATALOAD v25a(0x4)
    0x25d: v25d = AND v25c, v259(0xffffffffffffffffffffffffffffffffffffffff)
    0x25e: v25e(0x8a4) = CONST 
    0x261: JUMP v25e(0x8a4)

    Begin block 0x8a4
    prev=[0x24e], succ=[0x392d9]
    =================================
    0x8a5: v8a5(0x9) = CONST 
    0x8a7: v8a7(0x20) = CONST 
    0x8a9: MSTORE v8a7(0x20), v8a5(0x9)
    0x8aa: v8aa(0x0) = CONST 
    0x8ae: MSTORE v8aa(0x0), v25d
    0x8af: v8af(0x40) = CONST 
    0x8b2: v8b2 = SHA3 v8aa(0x0), v8af(0x40)
    0x8b3: v8b3 = SLOAD v8b2
    0x8b5: JUMP v24f(0x392d9)

    Begin block 0x392d9
    prev=[0x8a4], succ=[]
    =================================
    0x392da: v392da(0x40) = CONST 
    0x392dc: v392dc = MLOAD v392da(0x40)
    0x392df: MSTORE v392dc, v8b3
    0x392e0: v392e0(0x20) = CONST 
    0x392e2: v392e2 = ADD v392e0(0x20), v392dc
    0x392e3: v392e3(0x40) = CONST 
    0x392e5: v392e5 = MLOAD v392e3(0x40)
    0x392e8: v392e8 = SUB v392e2, v392e5
    0x392ea: RETURN v392e5, v392e8

}

function totalSupply()() public {
    Begin block 0x274
    prev=[], succ=[0x27b, 0x27f]
    =================================
    0x275: v275 = CALLVALUE 
    0x276: v276 = ISZERO v275
    0x277: v277(0x27f) = CONST 
    0x27a: JUMPI v277(0x27f), v276

    Begin block 0x27b
    prev=[0x274], succ=[]
    =================================
    0x27b: v27b(0x0) = CONST 
    0x27e: REVERT v27b(0x0), v27b(0x0)

    Begin block 0x27f
    prev=[0x274], succ=[0x8b6]
    =================================
    0x280: v280(0x3930a) = CONST 
    0x283: v283(0x8b6) = CONST 
    0x286: JUMP v283(0x8b6)

    Begin block 0x8b6
    prev=[0x27f], succ=[0x3930a]
    =================================
    0x8b7: v8b7(0x3) = CONST 
    0x8b9: v8b9 = SLOAD v8b7(0x3)
    0x8bb: JUMP v280(0x3930a)

    Begin block 0x3930a
    prev=[0x8b6], succ=[]
    =================================
    0x3930b: v3930b(0x40) = CONST 
    0x3930d: v3930d = MLOAD v3930b(0x40)
    0x39310: MSTORE v3930d, v8b9
    0x39311: v39311(0x20) = CONST 
    0x39313: v39313 = ADD v39311(0x20), v3930d
    0x39314: v39314(0x40) = CONST 
    0x39316: v39316 = MLOAD v39314(0x40)
    0x39319: v39319 = SUB v39313, v39316
    0x3931b: RETURN v39316, v39319

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x287
    prev=[], succ=[0x28e, 0x292]
    =================================
    0x288: v288 = CALLVALUE 
    0x289: v289 = ISZERO v288
    0x28a: v28a(0x292) = CONST 
    0x28d: JUMPI v28a(0x292), v289

    Begin block 0x28e
    prev=[0x287], succ=[]
    =================================
    0x28e: v28e(0x0) = CONST 
    0x291: REVERT v28e(0x0), v28e(0x0)

    Begin block 0x292
    prev=[0x287], succ=[0x8bc]
    =================================
    0x293: v293(0x3933b) = CONST 
    0x296: v296(0x1) = CONST 
    0x298: v298(0xa0) = CONST 
    0x29a: v29a(0x2) = CONST 
    0x29c: v29c(0x10000000000000000000000000000000000000000) = EXP v29a(0x2), v298(0xa0)
    0x29d: v29d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v29c(0x10000000000000000000000000000000000000000), v296(0x1)
    0x29e: v29e(0x4) = CONST 
    0x2a0: v2a0 = CALLDATALOAD v29e(0x4)
    0x2a2: v2a2 = AND v29d(0xffffffffffffffffffffffffffffffffffffffff), v2a0
    0x2a4: v2a4(0x24) = CONST 
    0x2a6: v2a6 = CALLDATALOAD v2a4(0x24)
    0x2a7: v2a7 = AND v2a6, v29d(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a8: v2a8(0x44) = CONST 
    0x2aa: v2aa = CALLDATALOAD v2a8(0x44)
    0x2ab: v2ab(0x8bc) = CONST 
    0x2ae: JUMP v2ab(0x8bc)

    Begin block 0x8bc
    prev=[0x292], succ=[0x8e5, 0x901]
    =================================
    0x8bd: v8bd(0x1) = CONST 
    0x8bf: v8bf(0xa0) = CONST 
    0x8c1: v8c1(0x2) = CONST 
    0x8c3: v8c3(0x10000000000000000000000000000000000000000) = EXP v8c1(0x2), v8bf(0xa0)
    0x8c4: v8c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c3(0x10000000000000000000000000000000000000000), v8bd(0x1)
    0x8c5: v8c5 = CALLER 
    0x8c6: v8c6 = AND v8c5, v8c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c7: v8c7(0x0) = CONST 
    0x8cb: MSTORE v8c7(0x0), v8c6
    0x8cc: v8cc(0xa) = CONST 
    0x8ce: v8ce(0x20) = CONST 
    0x8d0: MSTORE v8ce(0x20), v8cc(0xa)
    0x8d1: v8d1(0x40) = CONST 
    0x8d4: v8d4 = SHA3 v8c7(0x0), v8d1(0x40)
    0x8d5: v8d5 = SLOAD v8d4
    0x8d6: v8d6(0xff) = CONST 
    0x8d8: v8d8 = AND v8d6(0xff), v8d5
    0x8d9: v8d9 = ISZERO v8d8
    0x8da: v8da = ISZERO v8d9
    0x8db: v8db(0x1) = CONST 
    0x8dd: v8dd = EQ v8db(0x1), v8da
    0x8df: v8df = ISZERO v8dd
    0x8e1: v8e1(0x901) = CONST 
    0x8e4: JUMPI v8e1(0x901), v8dd

    Begin block 0x8e5
    prev=[0x8bc], succ=[0x901]
    =================================
    0x8e6: v8e6(0x1) = CONST 
    0x8e8: v8e8(0xa0) = CONST 
    0x8ea: v8ea(0x2) = CONST 
    0x8ec: v8ec(0x10000000000000000000000000000000000000000) = EXP v8ea(0x2), v8e8(0xa0)
    0x8ed: v8ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8ec(0x10000000000000000000000000000000000000000), v8e6(0x1)
    0x8ee: v8ee = CALLER 
    0x8ef: v8ef = AND v8ee, v8ed(0xffffffffffffffffffffffffffffffffffffffff)
    0x8f0: v8f0(0x0) = CONST 
    0x8f4: MSTORE v8f0(0x0), v8ef
    0x8f5: v8f5(0x9) = CONST 
    0x8f7: v8f7(0x20) = CONST 
    0x8f9: MSTORE v8f7(0x20), v8f5(0x9)
    0x8fa: v8fa(0x40) = CONST 
    0x8fd: v8fd = SHA3 v8f0(0x0), v8fa(0x40)
    0x8fe: v8fe = SLOAD v8fd
    0x8ff: v8ff = TIMESTAMP 
    0x900: v900 = GT v8ff, v8fe
    0x8722: v8722(0x901) = CONST 
    0x8742: JUMP v8722(0x901)

    Begin block 0x901
    prev=[0x8bc, 0x8e5], succ=[0x908, 0x90c]
    =================================
    0x901_0x0: v901_0 = PHI v8df, v900
    0x902: v902 = ISZERO v901_0
    0x903: v903 = ISZERO v902
    0x904: v904(0x90c) = CONST 
    0x907: JUMPI v904(0x90c), v903

    Begin block 0x908
    prev=[0x901], succ=[]
    =================================
    0x908: v908(0x0) = CONST 
    0x90b: REVERT v908(0x0), v908(0x0)

    Begin block 0x90c
    prev=[0x901], succ=[0x925, 0x931]
    =================================
    0x90d: v90d(0x6) = CONST 
    0x90f: v90f = SLOAD v90d(0x6)
    0x910: v910 = CALLER 
    0x911: v911(0x1) = CONST 
    0x913: v913(0xa0) = CONST 
    0x915: v915(0x2) = CONST 
    0x917: v917(0x10000000000000000000000000000000000000000) = EXP v915(0x2), v913(0xa0)
    0x918: v918(0xffffffffffffffffffffffffffffffffffffffff) = SUB v917(0x10000000000000000000000000000000000000000), v911(0x1)
    0x91b: v91b = AND v918(0xffffffffffffffffffffffffffffffffffffffff), v910
    0x91d: v91d = AND v90f, v918(0xffffffffffffffffffffffffffffffffffffffff)
    0x91e: v91e = EQ v91d, v91b
    0x920: v920 = ISZERO v91e
    0x921: v921(0x931) = CONST 
    0x924: JUMPI v921(0x931), v920

    Begin block 0x925
    prev=[0x90c], succ=[0x931]
    =================================
    0x926: v926(0xd) = CONST 
    0x928: v928 = SLOAD v926(0xd)
    0x929: v929(0x100) = CONST 
    0x92d: v92d = DIV v928, v929(0x100)
    0x92e: v92e(0xff) = CONST 
    0x930: v930 = AND v92e(0xff), v92d
    0x9122: v9122(0x931) = CONST 
    0x9142: JUMP v9122(0x931)

    Begin block 0x931
    prev=[0x90c, 0x925], succ=[0x937, 0x95c]
    =================================
    0x931_0x0: v931_0 = PHI v91e, v930
    0x933: v933(0x95c) = CONST 
    0x936: JUMPI v933(0x95c), v931_0

    Begin block 0x937
    prev=[0x931], succ=[0x950, 0x95c]
    =================================
    0x938: v938(0x7) = CONST 
    0x93a: v93a = SLOAD v938(0x7)
    0x93b: v93b = CALLER 
    0x93c: v93c(0x1) = CONST 
    0x93e: v93e(0xa0) = CONST 
    0x940: v940(0x2) = CONST 
    0x942: v942(0x10000000000000000000000000000000000000000) = EXP v940(0x2), v93e(0xa0)
    0x943: v943(0xffffffffffffffffffffffffffffffffffffffff) = SUB v942(0x10000000000000000000000000000000000000000), v93c(0x1)
    0x946: v946 = AND v943(0xffffffffffffffffffffffffffffffffffffffff), v93b
    0x948: v948 = AND v93a, v943(0xffffffffffffffffffffffffffffffffffffffff)
    0x949: v949 = EQ v948, v946
    0x94b: v94b = ISZERO v949
    0x94c: v94c(0x95c) = CONST 
    0x94f: JUMPI v94c(0x95c), v94b

    Begin block 0x950
    prev=[0x937], succ=[0x95c]
    =================================
    0x951: v951(0xd) = CONST 
    0x953: v953 = SLOAD v951(0xd)
    0x954: v954(0x100) = CONST 
    0x958: v958 = DIV v953, v954(0x100)
    0x959: v959(0xff) = CONST 
    0x95b: v95b = AND v959(0xff), v958
    0x9b22: v9b22(0x95c) = CONST 
    0x9b42: JUMP v9b22(0x95c)

    Begin block 0x95c
    prev=[0x931, 0x937, 0x950], succ=[0x962, 0x96f]
    =================================
    0x95c_0x0: v95c_0 = PHI v91e, v930, v949, v95b
    0x95e: v95e(0x96f) = CONST 
    0x961: JUMPI v95e(0x96f), v95c_0

    Begin block 0x962
    prev=[0x95c], succ=[0x96f]
    =================================
    0x963: v963(0xd) = CONST 
    0x965: v965 = SLOAD v963(0xd)
    0x966: v966(0x100) = CONST 
    0x96a: v96a = DIV v965, v966(0x100)
    0x96b: v96b(0xff) = CONST 
    0x96d: v96d = AND v96b(0xff), v96a
    0x96e: v96e = ISZERO v96d
    0xa522: va522(0x96f) = CONST 
    0xa542: JUMP va522(0x96f)

    Begin block 0x96f
    prev=[0x95c, 0x962], succ=[0x976, 0x97a]
    =================================
    0x96f_0x0: v96f_0 = PHI v91e, v930, v949, v95b, v96e
    0x970: v970 = ISZERO v96f_0
    0x971: v971 = ISZERO v970
    0x972: v972(0x97a) = CONST 
    0x975: JUMPI v972(0x97a), v971

    Begin block 0x976
    prev=[0x96f], succ=[]
    =================================
    0x976: v976(0x0) = CONST 
    0x979: REVERT v976(0x0), v976(0x0)

    Begin block 0x97a
    prev=[0x96f], succ=[0x9a9, 0x9ad]
    =================================
    0x97b: v97b(0x1) = CONST 
    0x97d: v97d(0xa0) = CONST 
    0x97f: v97f(0x2) = CONST 
    0x981: v981(0x10000000000000000000000000000000000000000) = EXP v97f(0x2), v97d(0xa0)
    0x982: v982(0xffffffffffffffffffffffffffffffffffffffff) = SUB v981(0x10000000000000000000000000000000000000000), v97b(0x1)
    0x985: v985 = AND v2a2, v982(0xffffffffffffffffffffffffffffffffffffffff)
    0x986: v986(0x0) = CONST 
    0x98a: MSTORE v986(0x0), v985
    0x98b: v98b(0x4) = CONST 
    0x98d: v98d(0x20) = CONST 
    0x991: MSTORE v98d(0x20), v98b(0x4)
    0x992: v992(0x40) = CONST 
    0x996: v996 = SHA3 v986(0x0), v992(0x40)
    0x997: v997 = CALLER 
    0x99a: v99a = AND v982(0xffffffffffffffffffffffffffffffffffffffff), v997
    0x99c: MSTORE v986(0x0), v99a
    0x99f: MSTORE v98d(0x20), v996
    0x9a0: v9a0 = SHA3 v986(0x0), v992(0x40)
    0x9a1: v9a1 = SLOAD v9a0
    0x9a3: v9a3 = GT v2aa, v9a1
    0x9a4: v9a4 = ISZERO v9a3
    0x9a5: v9a5(0x9ad) = CONST 
    0x9a8: JUMPI v9a5(0x9ad), v9a4

    Begin block 0x9a9
    prev=[0x97a], succ=[]
    =================================
    0x9a9: v9a9(0x0) = CONST 
    0x9ac: REVERT v9a9(0x0), v9a9(0x0)

    Begin block 0x9ad
    prev=[0x97a], succ=[0x9e5]
    =================================
    0x9ae: v9ae(0x1) = CONST 
    0x9b0: v9b0(0xa0) = CONST 
    0x9b2: v9b2(0x2) = CONST 
    0x9b4: v9b4(0x10000000000000000000000000000000000000000) = EXP v9b2(0x2), v9b0(0xa0)
    0x9b5: v9b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b4(0x10000000000000000000000000000000000000000), v9ae(0x1)
    0x9b8: v9b8 = AND v2a2, v9b5(0xffffffffffffffffffffffffffffffffffffffff)
    0x9b9: v9b9(0x0) = CONST 
    0x9bd: MSTORE v9b9(0x0), v9b8
    0x9be: v9be(0x4) = CONST 
    0x9c0: v9c0(0x20) = CONST 
    0x9c4: MSTORE v9c0(0x20), v9be(0x4)
    0x9c5: v9c5(0x40) = CONST 
    0x9c9: v9c9 = SHA3 v9b9(0x0), v9c5(0x40)
    0x9ca: v9ca = CALLER 
    0x9cd: v9cd = AND v9b5(0xffffffffffffffffffffffffffffffffffffffff), v9ca
    0x9cf: MSTORE v9b9(0x0), v9cd
    0x9d2: MSTORE v9c0(0x20), v9c9
    0x9d3: v9d3 = SHA3 v9b9(0x0), v9c5(0x40)
    0x9d5: v9d5 = SLOAD v9d3
    0x9d8: v9d8 = SUB v9d5, v2aa
    0x9da: SSTORE v9d3, v9d8
    0x9db: v9db(0x9e5) = CONST 
    0x9e1: v9e1(0x13a8) = CONST 
    0x9e4: CALLPRIVATE v9e1(0x13a8), v2aa, v2a7, v2a2, v9db(0x9e5)

    Begin block 0x9e5
    prev=[0x9ad], succ=[0x3933b]
    =================================
    0x9e7: v9e7(0x1) = CONST 
    0x9ee: JUMP v293(0x3933b)

    Begin block 0x3933b
    prev=[0x9e5], succ=[]
    =================================
    0x3933c: v3933c(0x40) = CONST 
    0x3933e: v3933e = MLOAD v3933c(0x40)
    0x39340: v39340 = ISZERO v9e7(0x1)
    0x39341: v39341 = ISZERO v39340
    0x39343: MSTORE v3933e, v39341
    0x39344: v39344(0x20) = CONST 
    0x39346: v39346 = ADD v39344(0x20), v3933e
    0x39347: v39347(0x40) = CONST 
    0x39349: v39349 = MLOAD v39347(0x40)
    0x3934c: v3934c = SUB v39346, v39349
    0x3934e: RETURN v39349, v3934c

}

function decimals()() public {
    Begin block 0x2af
    prev=[], succ=[0x2b6, 0x2ba]
    =================================
    0x2b0: v2b0 = CALLVALUE 
    0x2b1: v2b1 = ISZERO v2b0
    0x2b2: v2b2(0x2ba) = CONST 
    0x2b5: JUMPI v2b2(0x2ba), v2b1

    Begin block 0x2b6
    prev=[0x2af], succ=[]
    =================================
    0x2b6: v2b6(0x0) = CONST 
    0x2b9: REVERT v2b6(0x0), v2b6(0x0)

    Begin block 0x2ba
    prev=[0x2af], succ=[0x9ef]
    =================================
    0x2bb: v2bb(0x2c2) = CONST 
    0x2be: v2be(0x9ef) = CONST 
    0x2c1: JUMP v2be(0x9ef)

    Begin block 0x9ef
    prev=[0x2ba], succ=[0x2c2]
    =================================
    0x9f0: v9f0(0x2) = CONST 
    0x9f2: v9f2 = SLOAD v9f0(0x2)
    0x9f3: v9f3(0xff) = CONST 
    0x9f5: v9f5 = AND v9f3(0xff), v9f2
    0x9f7: JUMP v2bb(0x2c2)

    Begin block 0x2c2
    prev=[0x9ef], succ=[]
    =================================
    0x2c3: v2c3(0x40) = CONST 
    0x2c5: v2c5 = MLOAD v2c3(0x40)
    0x2c6: v2c6(0xff) = CONST 
    0x2ca: v2ca = AND v9f5, v2c6(0xff)
    0x2cc: MSTORE v2c5, v2ca
    0x2cd: v2cd(0x20) = CONST 
    0x2cf: v2cf = ADD v2cd(0x20), v2c5
    0x2d0: v2d0(0x40) = CONST 
    0x2d2: v2d2 = MLOAD v2d0(0x40)
    0x2d5: v2d5 = SUB v2cf, v2d2
    0x2d7: RETURN v2d2, v2d5

}

function issueReserveToken(uint256)() public {
    Begin block 0x2d8
    prev=[], succ=[0x2df, 0x2e3]
    =================================
    0x2d9: v2d9 = CALLVALUE 
    0x2da: v2da = ISZERO v2d9
    0x2db: v2db(0x2e3) = CONST 
    0x2de: JUMPI v2db(0x2e3), v2da

    Begin block 0x2df
    prev=[0x2d8], succ=[]
    =================================
    0x2df: v2df(0x0) = CONST 
    0x2e2: REVERT v2df(0x0), v2df(0x0)

    Begin block 0x2e3
    prev=[0x2d8], succ=[0x9f8]
    =================================
    0x2e4: v2e4(0x3936e) = CONST 
    0x2e7: v2e7(0x4) = CONST 
    0x2e9: v2e9 = CALLDATALOAD v2e7(0x4)
    0x2ea: v2ea(0x9f8) = CONST 
    0x2ed: JUMP v2ea(0x9f8)

    Begin block 0x9f8
    prev=[0x2e3], succ=[0xa0f, 0xa13]
    =================================
    0x9f9: v9f9(0x6) = CONST 
    0x9fb: v9fb = SLOAD v9f9(0x6)
    0x9fc: v9fc = CALLER 
    0x9fd: v9fd(0x1) = CONST 
    0x9ff: v9ff(0xa0) = CONST 
    0xa01: va01(0x2) = CONST 
    0xa03: va03(0x10000000000000000000000000000000000000000) = EXP va01(0x2), v9ff(0xa0)
    0xa04: va04(0xffffffffffffffffffffffffffffffffffffffff) = SUB va03(0x10000000000000000000000000000000000000000), v9fd(0x1)
    0xa07: va07 = AND va04(0xffffffffffffffffffffffffffffffffffffffff), v9fc
    0xa09: va09 = AND v9fb, va04(0xffffffffffffffffffffffffffffffffffffffff)
    0xa0a: va0a = EQ va09, va07
    0xa0b: va0b(0xa13) = CONST 
    0xa0e: JUMPI va0b(0xa13), va0a

    Begin block 0xa0f
    prev=[0x9f8], succ=[]
    =================================
    0xa0f: va0f(0x0) = CONST 
    0xa12: REVERT va0f(0x0), va0f(0x0)

    Begin block 0xa13
    prev=[0x9f8], succ=[0xa3e]
    =================================
    0xa14: va14(0x6) = CONST 
    0xa16: va16 = SLOAD va14(0x6)
    0xa17: va17(0x1) = CONST 
    0xa19: va19(0xa0) = CONST 
    0xa1b: va1b(0x2) = CONST 
    0xa1d: va1d(0x10000000000000000000000000000000000000000) = EXP va1b(0x2), va19(0xa0)
    0xa1e: va1e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va1d(0x10000000000000000000000000000000000000000), va17(0x1)
    0xa1f: va1f = AND va1e(0xffffffffffffffffffffffffffffffffffffffff), va16
    0xa20: va20(0x0) = CONST 
    0xa24: MSTORE va20(0x0), va1f
    0xa25: va25(0x5) = CONST 
    0xa27: va27(0x20) = CONST 
    0xa29: MSTORE va27(0x20), va25(0x5)
    0xa2a: va2a(0x40) = CONST 
    0xa2d: va2d = SHA3 va20(0x0), va2a(0x40)
    0xa2e: va2e = SLOAD va2d
    0xa2f: va2f(0xa3e) = CONST 
    0xa34: va34(0xffffffff) = CONST 
    0xa39: va39(0x12fd) = CONST 
    0xa3c: va3c(0x12fd) = AND va39(0x12fd), va34(0xffffffff)
    0xa3d: va3d_0 = CALLPRIVATE va3c(0x12fd), v2e9, va2e, va2f(0xa3e)

    Begin block 0xa3e
    prev=[0xa13], succ=[0xa6c]
    =================================
    0xa3f: va3f(0x6) = CONST 
    0xa41: va41 = SLOAD va3f(0x6)
    0xa42: va42(0x1) = CONST 
    0xa44: va44(0xa0) = CONST 
    0xa46: va46(0x2) = CONST 
    0xa48: va48(0x10000000000000000000000000000000000000000) = EXP va46(0x2), va44(0xa0)
    0xa49: va49(0xffffffffffffffffffffffffffffffffffffffff) = SUB va48(0x10000000000000000000000000000000000000000), va42(0x1)
    0xa4a: va4a = AND va49(0xffffffffffffffffffffffffffffffffffffffff), va41
    0xa4b: va4b(0x0) = CONST 
    0xa4f: MSTORE va4b(0x0), va4a
    0xa50: va50(0x5) = CONST 
    0xa52: va52(0x20) = CONST 
    0xa54: MSTORE va52(0x20), va50(0x5)
    0xa55: va55(0x40) = CONST 
    0xa58: va58 = SHA3 va4b(0x0), va55(0x40)
    0xa59: SSTORE va58, va3d_0
    0xa5a: va5a(0x3) = CONST 
    0xa5c: va5c = SLOAD va5a(0x3)
    0xa5d: va5d(0xa6c) = CONST 
    0xa62: va62(0xffffffff) = CONST 
    0xa67: va67(0x12fd) = CONST 
    0xa6a: va6a(0x12fd) = AND va67(0x12fd), va62(0xffffffff)
    0xa6b: va6b_0 = CALLPRIVATE va6a(0x12fd), v2e9, va5c, va5d(0xa6c)

    Begin block 0xa6c
    prev=[0xa3e], succ=[0x3936e]
    =================================
    0xa6d: va6d(0x3) = CONST 
    0xa6f: SSTORE va6d(0x3), va6b_0
    0xa70: va70(0xe) = CONST 
    0xa73: va73 = SLOAD va70(0xe)
    0xa74: va74(0x1) = CONST 
    0xa77: va77 = ADD va73, va74(0x1)
    0xa7a: SSTORE va70(0xe), va77
    0xa7b: va7b(0x6) = CONST 
    0xa7d: va7d = SLOAD va7b(0x6)
    0xa7e: va7e(0xe316e9c07bf6ee91102f762d73f95b6cab9dcc157278814c7408906855c6a3a6) = CONST 
    0xaa1: vaa1(0x1) = CONST 
    0xaa3: vaa3(0xa0) = CONST 
    0xaa5: vaa5(0x2) = CONST 
    0xaa7: vaa7(0x10000000000000000000000000000000000000000) = EXP vaa5(0x2), vaa3(0xa0)
    0xaa8: vaa8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaa7(0x10000000000000000000000000000000000000000), vaa1(0x1)
    0xaa9: vaa9 = AND vaa8(0xffffffffffffffffffffffffffffffffffffffff), va7d
    0xaaa: vaaa(0x0) = CONST 
    0xaad: vaad(0x40) = CONST 
    0xaaf: vaaf = MLOAD vaad(0x40)
    0xab2: MSTORE vaaf, va73
    0xab3: vab3(0x1) = CONST 
    0xab5: vab5(0xa0) = CONST 
    0xab7: vab7(0x2) = CONST 
    0xab9: vab9(0x10000000000000000000000000000000000000000) = EXP vab7(0x2), vab5(0xa0)
    0xaba: vaba(0xffffffffffffffffffffffffffffffffffffffff) = SUB vab9(0x10000000000000000000000000000000000000000), vab3(0x1)
    0xabd: vabd = AND vaa9, vaba(0xffffffffffffffffffffffffffffffffffffffff)
    0xabe: vabe(0x20) = CONST 
    0xac1: vac1 = ADD vaaf, vabe(0x20)
    0xac2: MSTORE vac1, vabd
    0xac3: vac3(0x40) = CONST 
    0xac7: vac7 = ADD vaaf, vac3(0x40)
    0xacb: MSTORE vac7, vaaa(0x0)
    0xacc: vacc(0x60) = CONST 
    0xacf: vacf = ADD vaaf, vacc(0x60)
    0xad3: MSTORE vacf, v2e9
    0xad4: vad4(0x80) = CONST 
    0xad8: vad8 = ADD vaaf, vad4(0x80)
    0xada: vada = MLOAD vac3(0x40)
    0xadd: vadd = SUB vad8, vada
    0xadf: LOG1 vada, vadd, va7e(0xe316e9c07bf6ee91102f762d73f95b6cab9dcc157278814c7408906855c6a3a6)
    0xae1: JUMP v2e4(0x3936e)

    Begin block 0x3936e
    prev=[0xa6c], succ=[]
    =================================
    0x3936f: STOP 

}

function unpause()() public {
    Begin block 0x2ee
    prev=[], succ=[0x2f5, 0x2f9]
    =================================
    0x2ef: v2ef = CALLVALUE 
    0x2f0: v2f0 = ISZERO v2ef
    0x2f1: v2f1(0x2f9) = CONST 
    0x2f4: JUMPI v2f1(0x2f9), v2f0

    Begin block 0x2f5
    prev=[0x2ee], succ=[]
    =================================
    0x2f5: v2f5(0x0) = CONST 
    0x2f8: REVERT v2f5(0x0), v2f5(0x0)

    Begin block 0x2f9
    prev=[0x2ee], succ=[0xae2]
    =================================
    0x2fa: v2fa(0x3938f) = CONST 
    0x2fd: v2fd(0xae2) = CONST 
    0x300: JUMP v2fd(0xae2)

    Begin block 0xae2
    prev=[0x2f9], succ=[0xafa, 0xb0d]
    =================================
    0xae3: vae3(0x6) = CONST 
    0xae5: vae5 = SLOAD vae3(0x6)
    0xae6: vae6 = CALLER 
    0xae7: vae7(0x1) = CONST 
    0xae9: vae9(0xa0) = CONST 
    0xaeb: vaeb(0x2) = CONST 
    0xaed: vaed(0x10000000000000000000000000000000000000000) = EXP vaeb(0x2), vae9(0xa0)
    0xaee: vaee(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaed(0x10000000000000000000000000000000000000000), vae7(0x1)
    0xaf1: vaf1 = AND vaee(0xffffffffffffffffffffffffffffffffffffffff), vae6
    0xaf3: vaf3 = AND vae5, vaee(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf4: vaf4 = EQ vaf3, vaf1
    0xaf6: vaf6(0xb0d) = CONST 
    0xaf9: JUMPI vaf6(0xb0d), vaf4

    Begin block 0xafa
    prev=[0xae2], succ=[0xb0d]
    =================================
    0xafb: vafb(0x7) = CONST 
    0xafd: vafd = SLOAD vafb(0x7)
    0xafe: vafe = CALLER 
    0xaff: vaff(0x1) = CONST 
    0xb01: vb01(0xa0) = CONST 
    0xb03: vb03(0x2) = CONST 
    0xb05: vb05(0x10000000000000000000000000000000000000000) = EXP vb03(0x2), vb01(0xa0)
    0xb06: vb06(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb05(0x10000000000000000000000000000000000000000), vaff(0x1)
    0xb09: vb09 = AND vb06(0xffffffffffffffffffffffffffffffffffffffff), vafe
    0xb0b: vb0b = AND vafd, vb06(0xffffffffffffffffffffffffffffffffffffffff)
    0xb0c: vb0c = EQ vb0b, vb09
    0xaf22: vaf22(0xb0d) = CONST 
    0xaf42: JUMP vaf22(0xb0d)

    Begin block 0xb0d
    prev=[0xae2, 0xafa], succ=[0xb14, 0xb18]
    =================================
    0xb0d_0x0: vb0d_0 = PHI vaf4, vb0c
    0xb0e: vb0e = ISZERO vb0d_0
    0xb0f: vb0f = ISZERO vb0e
    0xb10: vb10(0xb18) = CONST 
    0xb13: JUMPI vb10(0xb18), vb0f

    Begin block 0xb14
    prev=[0xb0d], succ=[]
    =================================
    0xb14: vb14(0x0) = CONST 
    0xb17: REVERT vb14(0x0), vb14(0x0)

    Begin block 0xb18
    prev=[0xb0d], succ=[0xb2a, 0xb2e]
    =================================
    0xb19: vb19(0xd) = CONST 
    0xb1b: vb1b = SLOAD vb19(0xd)
    0xb1c: vb1c(0x100) = CONST 
    0xb20: vb20 = DIV vb1b, vb1c(0x100)
    0xb21: vb21(0xff) = CONST 
    0xb23: vb23 = AND vb21(0xff), vb20
    0xb24: vb24 = ISZERO vb23
    0xb25: vb25 = ISZERO vb24
    0xb26: vb26(0xb2e) = CONST 
    0xb29: JUMPI vb26(0xb2e), vb25

    Begin block 0xb2a
    prev=[0xb18], succ=[]
    =================================
    0xb2a: vb2a(0x0) = CONST 
    0xb2d: REVERT vb2a(0x0), vb2a(0x0)

    Begin block 0xb2e
    prev=[0xb18], succ=[0x3938f]
    =================================
    0xb2f: vb2f(0xd) = CONST 
    0xb32: vb32 = SLOAD vb2f(0xd)
    0xb33: vb33(0xff00) = CONST 
    0xb36: vb36(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT vb33(0xff00)
    0xb37: vb37 = AND vb36(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), vb32
    0xb39: SSTORE vb2f(0xd), vb37
    0xb3a: vb3a(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33) = CONST 
    0xb5b: vb5b(0x40) = CONST 
    0xb5d: vb5d = MLOAD vb5b(0x40)
    0xb5e: vb5e(0x40) = CONST 
    0xb60: vb60 = MLOAD vb5e(0x40)
    0xb63: vb63 = SUB vb5d, vb60
    0xb65: LOG1 vb60, vb63, vb3a(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33)
    0xb66: JUMP v2fa(0x3938f)

    Begin block 0x3938f
    prev=[0xb2e], succ=[]
    =================================
    0x39390: STOP 

}

function burn(uint256)() public {
    Begin block 0x301
    prev=[], succ=[0x308, 0x30c]
    =================================
    0x302: v302 = CALLVALUE 
    0x303: v303 = ISZERO v302
    0x304: v304(0x30c) = CONST 
    0x307: JUMPI v304(0x30c), v303

    Begin block 0x308
    prev=[0x301], succ=[]
    =================================
    0x308: v308(0x0) = CONST 
    0x30b: REVERT v308(0x0), v308(0x0)

    Begin block 0x30c
    prev=[0x301], succ=[0xb67]
    =================================
    0x30d: v30d(0x393b0) = CONST 
    0x310: v310(0x4) = CONST 
    0x312: v312 = CALLDATALOAD v310(0x4)
    0x313: v313(0xb67) = CONST 
    0x316: JUMP v313(0xb67)

    Begin block 0xb67
    prev=[0x30c], succ=[0xb90, 0xbac]
    =================================
    0xb68: vb68(0x1) = CONST 
    0xb6a: vb6a(0xa0) = CONST 
    0xb6c: vb6c(0x2) = CONST 
    0xb6e: vb6e(0x10000000000000000000000000000000000000000) = EXP vb6c(0x2), vb6a(0xa0)
    0xb6f: vb6f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb6e(0x10000000000000000000000000000000000000000), vb68(0x1)
    0xb70: vb70 = CALLER 
    0xb71: vb71 = AND vb70, vb6f(0xffffffffffffffffffffffffffffffffffffffff)
    0xb72: vb72(0x0) = CONST 
    0xb76: MSTORE vb72(0x0), vb71
    0xb77: vb77(0xa) = CONST 
    0xb79: vb79(0x20) = CONST 
    0xb7b: MSTORE vb79(0x20), vb77(0xa)
    0xb7c: vb7c(0x40) = CONST 
    0xb7f: vb7f = SHA3 vb72(0x0), vb7c(0x40)
    0xb80: vb80 = SLOAD vb7f
    0xb81: vb81(0xff) = CONST 
    0xb83: vb83 = AND vb81(0xff), vb80
    0xb84: vb84 = ISZERO vb83
    0xb85: vb85 = ISZERO vb84
    0xb86: vb86(0x1) = CONST 
    0xb88: vb88 = EQ vb86(0x1), vb85
    0xb8a: vb8a = ISZERO vb88
    0xb8c: vb8c(0xbac) = CONST 
    0xb8f: JUMPI vb8c(0xbac), vb88

    Begin block 0xb90
    prev=[0xb67], succ=[0xbac]
    =================================
    0xb91: vb91(0x1) = CONST 
    0xb93: vb93(0xa0) = CONST 
    0xb95: vb95(0x2) = CONST 
    0xb97: vb97(0x10000000000000000000000000000000000000000) = EXP vb95(0x2), vb93(0xa0)
    0xb98: vb98(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb97(0x10000000000000000000000000000000000000000), vb91(0x1)
    0xb99: vb99 = CALLER 
    0xb9a: vb9a = AND vb99, vb98(0xffffffffffffffffffffffffffffffffffffffff)
    0xb9b: vb9b(0x0) = CONST 
    0xb9f: MSTORE vb9b(0x0), vb9a
    0xba0: vba0(0x9) = CONST 
    0xba2: vba2(0x20) = CONST 
    0xba4: MSTORE vba2(0x20), vba0(0x9)
    0xba5: vba5(0x40) = CONST 
    0xba8: vba8 = SHA3 vb9b(0x0), vba5(0x40)
    0xba9: vba9 = SLOAD vba8
    0xbaa: vbaa = TIMESTAMP 
    0xbab: vbab = GT vbaa, vba9
    0xb922: vb922(0xbac) = CONST 
    0xb942: JUMP vb922(0xbac)

    Begin block 0xbac
    prev=[0xb67, 0xb90], succ=[0xbb3, 0xbb7]
    =================================
    0xbac_0x0: vbac_0 = PHI vb8a, vbab
    0xbad: vbad = ISZERO vbac_0
    0xbae: vbae = ISZERO vbad
    0xbaf: vbaf(0xbb7) = CONST 
    0xbb2: JUMPI vbaf(0xbb7), vbae

    Begin block 0xbb3
    prev=[0xbac], succ=[]
    =================================
    0xbb3: vbb3(0x0) = CONST 
    0xbb6: REVERT vbb3(0x0), vbb3(0x0)

    Begin block 0xbb7
    prev=[0xbac], succ=[0xbd0, 0xbdc]
    =================================
    0xbb8: vbb8(0x6) = CONST 
    0xbba: vbba = SLOAD vbb8(0x6)
    0xbbb: vbbb = CALLER 
    0xbbc: vbbc(0x1) = CONST 
    0xbbe: vbbe(0xa0) = CONST 
    0xbc0: vbc0(0x2) = CONST 
    0xbc2: vbc2(0x10000000000000000000000000000000000000000) = EXP vbc0(0x2), vbbe(0xa0)
    0xbc3: vbc3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbc2(0x10000000000000000000000000000000000000000), vbbc(0x1)
    0xbc6: vbc6 = AND vbc3(0xffffffffffffffffffffffffffffffffffffffff), vbbb
    0xbc8: vbc8 = AND vbba, vbc3(0xffffffffffffffffffffffffffffffffffffffff)
    0xbc9: vbc9 = EQ vbc8, vbc6
    0xbcb: vbcb = ISZERO vbc9
    0xbcc: vbcc(0xbdc) = CONST 
    0xbcf: JUMPI vbcc(0xbdc), vbcb

    Begin block 0xbd0
    prev=[0xbb7], succ=[0xbdc]
    =================================
    0xbd1: vbd1(0xd) = CONST 
    0xbd3: vbd3 = SLOAD vbd1(0xd)
    0xbd4: vbd4(0x100) = CONST 
    0xbd8: vbd8 = DIV vbd3, vbd4(0x100)
    0xbd9: vbd9(0xff) = CONST 
    0xbdb: vbdb = AND vbd9(0xff), vbd8
    0xc322: vc322(0xbdc) = CONST 
    0xc342: JUMP vc322(0xbdc)

    Begin block 0xbdc
    prev=[0xbb7, 0xbd0], succ=[0xbe2, 0xc07]
    =================================
    0xbdc_0x0: vbdc_0 = PHI vbc9, vbdb
    0xbde: vbde(0xc07) = CONST 
    0xbe1: JUMPI vbde(0xc07), vbdc_0

    Begin block 0xbe2
    prev=[0xbdc], succ=[0xbfb, 0xc07]
    =================================
    0xbe3: vbe3(0x7) = CONST 
    0xbe5: vbe5 = SLOAD vbe3(0x7)
    0xbe6: vbe6 = CALLER 
    0xbe7: vbe7(0x1) = CONST 
    0xbe9: vbe9(0xa0) = CONST 
    0xbeb: vbeb(0x2) = CONST 
    0xbed: vbed(0x10000000000000000000000000000000000000000) = EXP vbeb(0x2), vbe9(0xa0)
    0xbee: vbee(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbed(0x10000000000000000000000000000000000000000), vbe7(0x1)
    0xbf1: vbf1 = AND vbee(0xffffffffffffffffffffffffffffffffffffffff), vbe6
    0xbf3: vbf3 = AND vbe5, vbee(0xffffffffffffffffffffffffffffffffffffffff)
    0xbf4: vbf4 = EQ vbf3, vbf1
    0xbf6: vbf6 = ISZERO vbf4
    0xbf7: vbf7(0xc07) = CONST 
    0xbfa: JUMPI vbf7(0xc07), vbf6

    Begin block 0xbfb
    prev=[0xbe2], succ=[0xc07]
    =================================
    0xbfc: vbfc(0xd) = CONST 
    0xbfe: vbfe = SLOAD vbfc(0xd)
    0xbff: vbff(0x100) = CONST 
    0xc03: vc03 = DIV vbfe, vbff(0x100)
    0xc04: vc04(0xff) = CONST 
    0xc06: vc06 = AND vc04(0xff), vc03
    0xcd22: vcd22(0xc07) = CONST 
    0xcd42: JUMP vcd22(0xc07)

    Begin block 0xc07
    prev=[0xbdc, 0xbe2, 0xbfb], succ=[0xc0d, 0xc1a]
    =================================
    0xc07_0x0: vc07_0 = PHI vbc9, vbdb, vbf4, vc06
    0xc09: vc09(0xc1a) = CONST 
    0xc0c: JUMPI vc09(0xc1a), vc07_0

    Begin block 0xc0d
    prev=[0xc07], succ=[0xc1a]
    =================================
    0xc0e: vc0e(0xd) = CONST 
    0xc10: vc10 = SLOAD vc0e(0xd)
    0xc11: vc11(0x100) = CONST 
    0xc15: vc15 = DIV vc10, vc11(0x100)
    0xc16: vc16(0xff) = CONST 
    0xc18: vc18 = AND vc16(0xff), vc15
    0xc19: vc19 = ISZERO vc18
    0xd722: vd722(0xc1a) = CONST 
    0xd742: JUMP vd722(0xc1a)

    Begin block 0xc1a
    prev=[0xc07, 0xc0d], succ=[0xc21, 0xc25]
    =================================
    0xc1a_0x0: vc1a_0 = PHI vbc9, vbdb, vbf4, vc06, vc19
    0xc1b: vc1b = ISZERO vc1a_0
    0xc1c: vc1c = ISZERO vc1b
    0xc1d: vc1d(0xc25) = CONST 
    0xc20: JUMPI vc1d(0xc25), vc1c

    Begin block 0xc21
    prev=[0xc1a], succ=[]
    =================================
    0xc21: vc21(0x0) = CONST 
    0xc24: REVERT vc21(0x0), vc21(0x0)

    Begin block 0xc25
    prev=[0xc1a], succ=[0xc47, 0xc4b]
    =================================
    0xc26: vc26(0x1) = CONST 
    0xc28: vc28(0xa0) = CONST 
    0xc2a: vc2a(0x2) = CONST 
    0xc2c: vc2c(0x10000000000000000000000000000000000000000) = EXP vc2a(0x2), vc28(0xa0)
    0xc2d: vc2d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc2c(0x10000000000000000000000000000000000000000), vc26(0x1)
    0xc2e: vc2e = CALLER 
    0xc2f: vc2f = AND vc2e, vc2d(0xffffffffffffffffffffffffffffffffffffffff)
    0xc30: vc30(0x0) = CONST 
    0xc34: MSTORE vc30(0x0), vc2f
    0xc35: vc35(0x5) = CONST 
    0xc37: vc37(0x20) = CONST 
    0xc39: MSTORE vc37(0x20), vc35(0x5)
    0xc3a: vc3a(0x40) = CONST 
    0xc3d: vc3d = SHA3 vc30(0x0), vc3a(0x40)
    0xc3e: vc3e = SLOAD vc3d
    0xc41: vc41 = LT vc3e, v312
    0xc42: vc42 = ISZERO vc41
    0xc43: vc43(0xc4b) = CONST 
    0xc46: JUMPI vc43(0xc4b), vc42

    Begin block 0xc47
    prev=[0xc25], succ=[]
    =================================
    0xc47: vc47(0x0) = CONST 
    0xc4a: REVERT vc47(0x0), vc47(0x0)

    Begin block 0xc4b
    prev=[0xc25], succ=[0x393b0]
    =================================
    0xc4c: vc4c(0x1) = CONST 
    0xc4e: vc4e(0xa0) = CONST 
    0xc50: vc50(0x2) = CONST 
    0xc52: vc52(0x10000000000000000000000000000000000000000) = EXP vc50(0x2), vc4e(0xa0)
    0xc53: vc53(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc52(0x10000000000000000000000000000000000000000), vc4c(0x1)
    0xc54: vc54 = CALLER 
    0xc55: vc55 = AND vc54, vc53(0xffffffffffffffffffffffffffffffffffffffff)
    0xc56: vc56(0x0) = CONST 
    0xc5a: MSTORE vc56(0x0), vc55
    0xc5b: vc5b(0x5) = CONST 
    0xc5d: vc5d(0x20) = CONST 
    0xc5f: MSTORE vc5d(0x20), vc5b(0x5)
    0xc60: vc60(0x40) = CONST 
    0xc65: vc65 = SHA3 vc56(0x0), vc60(0x40)
    0xc67: vc67 = SLOAD vc65
    0xc6a: vc6a = SUB vc67, v312
    0xc6c: SSTORE vc65, vc6a
    0xc6d: vc6d(0x3) = CONST 
    0xc70: vc70 = SLOAD vc6d(0x3)
    0xc73: vc73 = SUB vc70, v312
    0xc75: SSTORE vc6d(0x3), vc73
    0xc76: vc76(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xc9a: vc9a = MLOAD vc60(0x40)
    0xc9d: MSTORE vc9a, v312
    0xc9e: vc9e(0x20) = CONST 
    0xca0: vca0 = ADD vc9e(0x20), vc9a
    0xca1: vca1(0x40) = CONST 
    0xca3: vca3 = MLOAD vca1(0x40)
    0xca6: vca6 = SUB vca0, vca3
    0xca8: LOG2 vca3, vca6, vc76(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vc55
    0xcaa: vcaa(0x1) = CONST 
    0xcaf: JUMP v30d(0x393b0)

    Begin block 0x393b0
    prev=[0xc4b], succ=[]
    =================================
    0x393b1: v393b1(0x40) = CONST 
    0x393b3: v393b3 = MLOAD v393b1(0x40)
    0x393b5: v393b5 = ISZERO vcaa(0x1)
    0x393b6: v393b6 = ISZERO v393b5
    0x393b8: MSTORE v393b3, v393b6
    0x393b9: v393b9(0x20) = CONST 
    0x393bb: v393bb = ADD v393b9(0x20), v393b3
    0x393bc: v393bc(0x40) = CONST 
    0x393be: v393be = MLOAD v393bc(0x40)
    0x393c1: v393c1 = SUB v393bb, v393be
    0x393c3: RETURN v393be, v393c1

}

function paused()() public {
    Begin block 0x317
    prev=[], succ=[0x31e, 0x322]
    =================================
    0x318: v318 = CALLVALUE 
    0x319: v319 = ISZERO v318
    0x31a: v31a(0x322) = CONST 
    0x31d: JUMPI v31a(0x322), v319

    Begin block 0x31e
    prev=[0x317], succ=[]
    =================================
    0x31e: v31e(0x0) = CONST 
    0x321: REVERT v31e(0x0), v31e(0x0)

    Begin block 0x322
    prev=[0x317], succ=[0xcb0]
    =================================
    0x323: v323(0x393e3) = CONST 
    0x326: v326(0xcb0) = CONST 
    0x329: JUMP v326(0xcb0)

    Begin block 0xcb0
    prev=[0x322], succ=[0x393e3]
    =================================
    0xcb1: vcb1(0xd) = CONST 
    0xcb3: vcb3 = SLOAD vcb1(0xd)
    0xcb4: vcb4(0x100) = CONST 
    0xcb8: vcb8 = DIV vcb3, vcb4(0x100)
    0xcb9: vcb9(0xff) = CONST 
    0xcbb: vcbb = AND vcb9(0xff), vcb8
    0xcbd: JUMP v323(0x393e3)

    Begin block 0x393e3
    prev=[0xcb0], succ=[]
    =================================
    0x393e4: v393e4(0x40) = CONST 
    0x393e6: v393e6 = MLOAD v393e4(0x40)
    0x393e8: v393e8 = ISZERO vcbb
    0x393e9: v393e9 = ISZERO v393e8
    0x393eb: MSTORE v393e6, v393e9
    0x393ec: v393ec(0x20) = CONST 
    0x393ee: v393ee = ADD v393ec(0x20), v393e6
    0x393ef: v393ef(0x40) = CONST 
    0x393f1: v393f1 = MLOAD v393ef(0x40)
    0x393f4: v393f4 = SUB v393ee, v393f1
    0x393f6: RETURN v393f1, v393f4

}

function getHolders()() public {
    Begin block 0x32a
    prev=[], succ=[0x331, 0x335]
    =================================
    0x32b: v32b = CALLVALUE 
    0x32c: v32c = ISZERO v32b
    0x32d: v32d(0x335) = CONST 
    0x330: JUMPI v32d(0x335), v32c

    Begin block 0x331
    prev=[0x32a], succ=[]
    =================================
    0x331: v331(0x0) = CONST 
    0x334: REVERT v331(0x0), v331(0x0)

    Begin block 0x335
    prev=[0x32a], succ=[0x33d]
    =================================
    0x336: v336(0x33d) = CONST 
    0x339: v339(0xcbe) = CONST 
    0x33c: v33c_0 = CALLPRIVATE v339(0xcbe), v336(0x33d)

    Begin block 0x33d
    prev=[0x335], succ=[0x364]
    =================================
    0x33e: v33e(0x40) = CONST 
    0x340: v340 = MLOAD v33e(0x40)
    0x341: v341(0x20) = CONST 
    0x345: MSTORE v340, v341(0x20)
    0x349: v349 = ADD v340, v341(0x20)
    0x34d: v34d = MLOAD v33c_0
    0x34f: MSTORE v349, v34d
    0x350: v350(0x20) = CONST 
    0x352: v352 = ADD v350(0x20), v349
    0x356: v356 = MLOAD v33c_0
    0x358: v358(0x20) = CONST 
    0x35a: v35a = ADD v358(0x20), v33c_0
    0x35c: v35c(0x20) = CONST 
    0x35e: v35e = MUL v35c(0x20), v356
    0x362: v362(0x0) = CONST 
    0x4122: v4122(0x364) = CONST 
    0x4142: JUMP v4122(0x364)

    Begin block 0x364
    prev=[0x33d, 0x36d], succ=[0x36d, 0x37c]
    =================================
    0x364_0x0: v364_0 = PHI v362(0x0), v377
    0x367: v367 = LT v364_0, v35e
    0x368: v368 = ISZERO v367
    0x369: v369(0x37c) = CONST 
    0x36c: JUMPI v369(0x37c), v368

    Begin block 0x36d
    prev=[0x364], succ=[0x364]
    =================================
    0x36d_0x0: v36d_0 = PHI v362(0x0), v377
    0x36f: v36f = ADD v35a, v36d_0
    0x370: v370 = MLOAD v36f
    0x373: v373 = ADD v36d_0, v352
    0x374: MSTORE v373, v370
    0x375: v375(0x20) = CONST 
    0x377: v377 = ADD v375(0x20), v36d_0
    0x378: v378(0x364) = CONST 
    0x37b: JUMP v378(0x364)

    Begin block 0x37c
    prev=[0x364], succ=[]
    =================================
    0x383: v383 = ADD v35e, v352
    0x388: v388(0x40) = CONST 
    0x38a: v38a = MLOAD v388(0x40)
    0x38d: v38d = SUB v383, v38a
    0x38f: RETURN v38a, v38d

}

function setAdmin(address)() public {
    Begin block 0x390
    prev=[], succ=[0x397, 0x39b]
    =================================
    0x391: v391 = CALLVALUE 
    0x392: v392 = ISZERO v391
    0x393: v393(0x39b) = CONST 
    0x396: JUMPI v393(0x39b), v392

    Begin block 0x397
    prev=[0x390], succ=[]
    =================================
    0x397: v397(0x0) = CONST 
    0x39a: REVERT v397(0x0), v397(0x0)

    Begin block 0x39b
    prev=[0x390], succ=[0xd5d]
    =================================
    0x39c: v39c(0x39416) = CONST 
    0x39f: v39f(0x1) = CONST 
    0x3a1: v3a1(0xa0) = CONST 
    0x3a3: v3a3(0x2) = CONST 
    0x3a5: v3a5(0x10000000000000000000000000000000000000000) = EXP v3a3(0x2), v3a1(0xa0)
    0x3a6: v3a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a5(0x10000000000000000000000000000000000000000), v39f(0x1)
    0x3a7: v3a7(0x4) = CONST 
    0x3a9: v3a9 = CALLDATALOAD v3a7(0x4)
    0x3aa: v3aa = AND v3a9, v3a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ab: v3ab(0xd5d) = CONST 
    0x3ae: JUMP v3ab(0xd5d)

    Begin block 0xd5d
    prev=[0x39b], succ=[0xd74, 0xd78]
    =================================
    0xd5e: vd5e(0x6) = CONST 
    0xd60: vd60 = SLOAD vd5e(0x6)
    0xd61: vd61 = CALLER 
    0xd62: vd62(0x1) = CONST 
    0xd64: vd64(0xa0) = CONST 
    0xd66: vd66(0x2) = CONST 
    0xd68: vd68(0x10000000000000000000000000000000000000000) = EXP vd66(0x2), vd64(0xa0)
    0xd69: vd69(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd68(0x10000000000000000000000000000000000000000), vd62(0x1)
    0xd6c: vd6c = AND vd69(0xffffffffffffffffffffffffffffffffffffffff), vd61
    0xd6e: vd6e = AND vd60, vd69(0xffffffffffffffffffffffffffffffffffffffff)
    0xd6f: vd6f = EQ vd6e, vd6c
    0xd70: vd70(0xd78) = CONST 
    0xd73: JUMPI vd70(0xd78), vd6f

    Begin block 0xd74
    prev=[0xd5d], succ=[]
    =================================
    0xd74: vd74(0x0) = CONST 
    0xd77: REVERT vd74(0x0), vd74(0x0)

    Begin block 0xd78
    prev=[0xd5d], succ=[0x39416]
    =================================
    0xd79: vd79(0x7) = CONST 
    0xd7c: vd7c = SLOAD vd79(0x7)
    0xd7d: vd7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd92: vd92(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vd7d(0xffffffffffffffffffffffffffffffffffffffff)
    0xd93: vd93 = AND vd92(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vd7c
    0xd94: vd94(0x1) = CONST 
    0xd96: vd96(0xa0) = CONST 
    0xd98: vd98(0x2) = CONST 
    0xd9a: vd9a(0x10000000000000000000000000000000000000000) = EXP vd98(0x2), vd96(0xa0)
    0xd9b: vd9b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd9a(0x10000000000000000000000000000000000000000), vd94(0x1)
    0xd9f: vd9f = AND vd9b(0xffffffffffffffffffffffffffffffffffffffff), v3aa
    0xda3: vda3 = OR vd9f, vd93
    0xda5: SSTORE vd79(0x7), vda3
    0xda6: JUMP v39c(0x39416)

    Begin block 0x39416
    prev=[0xd78], succ=[]
    =================================
    0x39417: STOP 

}

function balanceOf(address)() public {
    Begin block 0x3af
    prev=[], succ=[0x3b6, 0x3ba]
    =================================
    0x3b0: v3b0 = CALLVALUE 
    0x3b1: v3b1 = ISZERO v3b0
    0x3b2: v3b2(0x3ba) = CONST 
    0x3b5: JUMPI v3b2(0x3ba), v3b1

    Begin block 0x3b6
    prev=[0x3af], succ=[]
    =================================
    0x3b6: v3b6(0x0) = CONST 
    0x3b9: REVERT v3b6(0x0), v3b6(0x0)

    Begin block 0x3ba
    prev=[0x3af], succ=[0xda7]
    =================================
    0x3bb: v3bb(0x39437) = CONST 
    0x3be: v3be(0x1) = CONST 
    0x3c0: v3c0(0xa0) = CONST 
    0x3c2: v3c2(0x2) = CONST 
    0x3c4: v3c4(0x10000000000000000000000000000000000000000) = EXP v3c2(0x2), v3c0(0xa0)
    0x3c5: v3c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c4(0x10000000000000000000000000000000000000000), v3be(0x1)
    0x3c6: v3c6(0x4) = CONST 
    0x3c8: v3c8 = CALLDATALOAD v3c6(0x4)
    0x3c9: v3c9 = AND v3c8, v3c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ca: v3ca(0xda7) = CONST 
    0x3cd: JUMP v3ca(0xda7)

    Begin block 0xda7
    prev=[0x3ba], succ=[0x39437]
    =================================
    0xda8: vda8(0x5) = CONST 
    0xdaa: vdaa(0x20) = CONST 
    0xdac: MSTORE vdaa(0x20), vda8(0x5)
    0xdad: vdad(0x0) = CONST 
    0xdb1: MSTORE vdad(0x0), v3c9
    0xdb2: vdb2(0x40) = CONST 
    0xdb5: vdb5 = SHA3 vdad(0x0), vdb2(0x40)
    0xdb6: vdb6 = SLOAD vdb5
    0xdb8: JUMP v3bb(0x39437)

    Begin block 0x39437
    prev=[0xda7], succ=[]
    =================================
    0x39438: v39438(0x40) = CONST 
    0x3943a: v3943a = MLOAD v39438(0x40)
    0x3943d: MSTORE v3943a, vdb6
    0x3943e: v3943e(0x20) = CONST 
    0x39440: v39440 = ADD v3943e(0x20), v3943a
    0x39441: v39441(0x40) = CONST 
    0x39443: v39443 = MLOAD v39441(0x40)
    0x39446: v39446 = SUB v39440, v39443
    0x39448: RETURN v39443, v39446

}

function getHolderCount()() public {
    Begin block 0x3ce
    prev=[], succ=[0x3d5, 0x3d9]
    =================================
    0x3cf: v3cf = CALLVALUE 
    0x3d0: v3d0 = ISZERO v3cf
    0x3d1: v3d1(0x3d9) = CONST 
    0x3d4: JUMPI v3d1(0x3d9), v3d0

    Begin block 0x3d5
    prev=[0x3ce], succ=[]
    =================================
    0x3d5: v3d5(0x0) = CONST 
    0x3d8: REVERT v3d5(0x0), v3d5(0x0)

    Begin block 0x3d9
    prev=[0x3ce], succ=[0xdb9]
    =================================
    0x3da: v3da(0x39468) = CONST 
    0x3dd: v3dd(0xdb9) = CONST 
    0x3e0: JUMP v3dd(0xdb9)

    Begin block 0xdb9
    prev=[0x3d9], succ=[0x39468]
    =================================
    0xdba: vdba(0xc) = CONST 
    0xdbc: vdbc = SLOAD vdba(0xc)
    0xdbd: vdbd(0x0) = CONST 
    0xdbf: vdbf(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vdbd(0x0)
    0xdc0: vdc0 = ADD vdbf(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vdbc
    0xdc2: JUMP v3da(0x39468)

    Begin block 0x39468
    prev=[0xdb9], succ=[]
    =================================
    0x39469: v39469(0x40) = CONST 
    0x3946b: v3946b = MLOAD v39469(0x40)
    0x3946e: MSTORE v3946b, vdc0
    0x3946f: v3946f(0x20) = CONST 
    0x39471: v39471 = ADD v3946f(0x20), v3946b
    0x39472: v39472(0x40) = CONST 
    0x39474: v39474 = MLOAD v39472(0x40)
    0x39477: v39477 = SUB v39471, v39474
    0x39479: RETURN v39474, v39477

}

function burnFrom(address,uint256)() public {
    Begin block 0x3e1
    prev=[], succ=[0x3e8, 0x3ec]
    =================================
    0x3e2: v3e2 = CALLVALUE 
    0x3e3: v3e3 = ISZERO v3e2
    0x3e4: v3e4(0x3ec) = CONST 
    0x3e7: JUMPI v3e4(0x3ec), v3e3

    Begin block 0x3e8
    prev=[0x3e1], succ=[]
    =================================
    0x3e8: v3e8(0x0) = CONST 
    0x3eb: REVERT v3e8(0x0), v3e8(0x0)

    Begin block 0x3ec
    prev=[0x3e1], succ=[0xdc3]
    =================================
    0x3ed: v3ed(0x39499) = CONST 
    0x3f0: v3f0(0x1) = CONST 
    0x3f2: v3f2(0xa0) = CONST 
    0x3f4: v3f4(0x2) = CONST 
    0x3f6: v3f6(0x10000000000000000000000000000000000000000) = EXP v3f4(0x2), v3f2(0xa0)
    0x3f7: v3f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3f6(0x10000000000000000000000000000000000000000), v3f0(0x1)
    0x3f8: v3f8(0x4) = CONST 
    0x3fa: v3fa = CALLDATALOAD v3f8(0x4)
    0x3fb: v3fb = AND v3fa, v3f7(0xffffffffffffffffffffffffffffffffffffffff)
    0x3fc: v3fc(0x24) = CONST 
    0x3fe: v3fe = CALLDATALOAD v3fc(0x24)
    0x3ff: v3ff(0xdc3) = CONST 
    0x402: JUMP v3ff(0xdc3)

    Begin block 0xdc3
    prev=[0x3ec], succ=[0xdec, 0xe08]
    =================================
    0xdc4: vdc4(0x1) = CONST 
    0xdc6: vdc6(0xa0) = CONST 
    0xdc8: vdc8(0x2) = CONST 
    0xdca: vdca(0x10000000000000000000000000000000000000000) = EXP vdc8(0x2), vdc6(0xa0)
    0xdcb: vdcb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdca(0x10000000000000000000000000000000000000000), vdc4(0x1)
    0xdcc: vdcc = CALLER 
    0xdcd: vdcd = AND vdcc, vdcb(0xffffffffffffffffffffffffffffffffffffffff)
    0xdce: vdce(0x0) = CONST 
    0xdd2: MSTORE vdce(0x0), vdcd
    0xdd3: vdd3(0xa) = CONST 
    0xdd5: vdd5(0x20) = CONST 
    0xdd7: MSTORE vdd5(0x20), vdd3(0xa)
    0xdd8: vdd8(0x40) = CONST 
    0xddb: vddb = SHA3 vdce(0x0), vdd8(0x40)
    0xddc: vddc = SLOAD vddb
    0xddd: vddd(0xff) = CONST 
    0xddf: vddf = AND vddd(0xff), vddc
    0xde0: vde0 = ISZERO vddf
    0xde1: vde1 = ISZERO vde0
    0xde2: vde2(0x1) = CONST 
    0xde4: vde4 = EQ vde2(0x1), vde1
    0xde6: vde6 = ISZERO vde4
    0xde8: vde8(0xe08) = CONST 
    0xdeb: JUMPI vde8(0xe08), vde4

    Begin block 0xdec
    prev=[0xdc3], succ=[0xe08]
    =================================
    0xded: vded(0x1) = CONST 
    0xdef: vdef(0xa0) = CONST 
    0xdf1: vdf1(0x2) = CONST 
    0xdf3: vdf3(0x10000000000000000000000000000000000000000) = EXP vdf1(0x2), vdef(0xa0)
    0xdf4: vdf4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdf3(0x10000000000000000000000000000000000000000), vded(0x1)
    0xdf5: vdf5 = CALLER 
    0xdf6: vdf6 = AND vdf5, vdf4(0xffffffffffffffffffffffffffffffffffffffff)
    0xdf7: vdf7(0x0) = CONST 
    0xdfb: MSTORE vdf7(0x0), vdf6
    0xdfc: vdfc(0x9) = CONST 
    0xdfe: vdfe(0x20) = CONST 
    0xe00: MSTORE vdfe(0x20), vdfc(0x9)
    0xe01: ve01(0x40) = CONST 
    0xe04: ve04 = SHA3 vdf7(0x0), ve01(0x40)
    0xe05: ve05 = SLOAD ve04
    0xe06: ve06 = TIMESTAMP 
    0xe07: ve07 = GT ve06, ve05
    0xff22: vff22(0xe08) = CONST 
    0xff42: JUMP vff22(0xe08)

    Begin block 0xe08
    prev=[0xdc3, 0xdec], succ=[0xe0f, 0xe13]
    =================================
    0xe08_0x0: ve08_0 = PHI vde6, ve07
    0xe09: ve09 = ISZERO ve08_0
    0xe0a: ve0a = ISZERO ve09
    0xe0b: ve0b(0xe13) = CONST 
    0xe0e: JUMPI ve0b(0xe13), ve0a

    Begin block 0xe0f
    prev=[0xe08], succ=[]
    =================================
    0xe0f: ve0f(0x0) = CONST 
    0xe12: REVERT ve0f(0x0), ve0f(0x0)

    Begin block 0xe13
    prev=[0xe08], succ=[0xe2c, 0xe38]
    =================================
    0xe14: ve14(0x6) = CONST 
    0xe16: ve16 = SLOAD ve14(0x6)
    0xe17: ve17 = CALLER 
    0xe18: ve18(0x1) = CONST 
    0xe1a: ve1a(0xa0) = CONST 
    0xe1c: ve1c(0x2) = CONST 
    0xe1e: ve1e(0x10000000000000000000000000000000000000000) = EXP ve1c(0x2), ve1a(0xa0)
    0xe1f: ve1f(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve1e(0x10000000000000000000000000000000000000000), ve18(0x1)
    0xe22: ve22 = AND ve1f(0xffffffffffffffffffffffffffffffffffffffff), ve17
    0xe24: ve24 = AND ve16, ve1f(0xffffffffffffffffffffffffffffffffffffffff)
    0xe25: ve25 = EQ ve24, ve22
    0xe27: ve27 = ISZERO ve25
    0xe28: ve28(0xe38) = CONST 
    0xe2b: JUMPI ve28(0xe38), ve27

    Begin block 0xe2c
    prev=[0xe13], succ=[0xe38]
    =================================
    0xe2d: ve2d(0xd) = CONST 
    0xe2f: ve2f = SLOAD ve2d(0xd)
    0xe30: ve30(0x100) = CONST 
    0xe34: ve34 = DIV ve2f, ve30(0x100)
    0xe35: ve35(0xff) = CONST 
    0xe37: ve37 = AND ve35(0xff), ve34
    0x10922: v10922(0xe38) = CONST 
    0x10942: JUMP v10922(0xe38)

    Begin block 0xe38
    prev=[0xe13, 0xe2c], succ=[0xe3e, 0xe63]
    =================================
    0xe38_0x0: ve38_0 = PHI ve25, ve37
    0xe3a: ve3a(0xe63) = CONST 
    0xe3d: JUMPI ve3a(0xe63), ve38_0

    Begin block 0xe3e
    prev=[0xe38], succ=[0xe57, 0xe63]
    =================================
    0xe3f: ve3f(0x7) = CONST 
    0xe41: ve41 = SLOAD ve3f(0x7)
    0xe42: ve42 = CALLER 
    0xe43: ve43(0x1) = CONST 
    0xe45: ve45(0xa0) = CONST 
    0xe47: ve47(0x2) = CONST 
    0xe49: ve49(0x10000000000000000000000000000000000000000) = EXP ve47(0x2), ve45(0xa0)
    0xe4a: ve4a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve49(0x10000000000000000000000000000000000000000), ve43(0x1)
    0xe4d: ve4d = AND ve4a(0xffffffffffffffffffffffffffffffffffffffff), ve42
    0xe4f: ve4f = AND ve41, ve4a(0xffffffffffffffffffffffffffffffffffffffff)
    0xe50: ve50 = EQ ve4f, ve4d
    0xe52: ve52 = ISZERO ve50
    0xe53: ve53(0xe63) = CONST 
    0xe56: JUMPI ve53(0xe63), ve52

    Begin block 0xe57
    prev=[0xe3e], succ=[0xe63]
    =================================
    0xe58: ve58(0xd) = CONST 
    0xe5a: ve5a = SLOAD ve58(0xd)
    0xe5b: ve5b(0x100) = CONST 
    0xe5f: ve5f = DIV ve5a, ve5b(0x100)
    0xe60: ve60(0xff) = CONST 
    0xe62: ve62 = AND ve60(0xff), ve5f
    0x11322: v11322(0xe63) = CONST 
    0x11342: JUMP v11322(0xe63)

    Begin block 0xe63
    prev=[0xe38, 0xe3e, 0xe57], succ=[0xe69, 0xe76]
    =================================
    0xe63_0x0: ve63_0 = PHI ve25, ve37, ve50, ve62
    0xe65: ve65(0xe76) = CONST 
    0xe68: JUMPI ve65(0xe76), ve63_0

    Begin block 0xe69
    prev=[0xe63], succ=[0xe76]
    =================================
    0xe6a: ve6a(0xd) = CONST 
    0xe6c: ve6c = SLOAD ve6a(0xd)
    0xe6d: ve6d(0x100) = CONST 
    0xe71: ve71 = DIV ve6c, ve6d(0x100)
    0xe72: ve72(0xff) = CONST 
    0xe74: ve74 = AND ve72(0xff), ve71
    0xe75: ve75 = ISZERO ve74
    0x11d22: v11d22(0xe76) = CONST 
    0x11d42: JUMP v11d22(0xe76)

    Begin block 0xe76
    prev=[0xe63, 0xe69], succ=[0xe7d, 0xe81]
    =================================
    0xe76_0x0: ve76_0 = PHI ve25, ve37, ve50, ve62, ve75
    0xe77: ve77 = ISZERO ve76_0
    0xe78: ve78 = ISZERO ve77
    0xe79: ve79(0xe81) = CONST 
    0xe7c: JUMPI ve79(0xe81), ve78

    Begin block 0xe7d
    prev=[0xe76], succ=[]
    =================================
    0xe7d: ve7d(0x0) = CONST 
    0xe80: REVERT ve7d(0x0), ve7d(0x0)

    Begin block 0xe81
    prev=[0xe76], succ=[0xea3, 0xea7]
    =================================
    0xe82: ve82(0x1) = CONST 
    0xe84: ve84(0xa0) = CONST 
    0xe86: ve86(0x2) = CONST 
    0xe88: ve88(0x10000000000000000000000000000000000000000) = EXP ve86(0x2), ve84(0xa0)
    0xe89: ve89(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve88(0x10000000000000000000000000000000000000000), ve82(0x1)
    0xe8b: ve8b = AND v3fb, ve89(0xffffffffffffffffffffffffffffffffffffffff)
    0xe8c: ve8c(0x0) = CONST 
    0xe90: MSTORE ve8c(0x0), ve8b
    0xe91: ve91(0x5) = CONST 
    0xe93: ve93(0x20) = CONST 
    0xe95: MSTORE ve93(0x20), ve91(0x5)
    0xe96: ve96(0x40) = CONST 
    0xe99: ve99 = SHA3 ve8c(0x0), ve96(0x40)
    0xe9a: ve9a = SLOAD ve99
    0xe9d: ve9d = LT ve9a, v3fe
    0xe9e: ve9e = ISZERO ve9d
    0xe9f: ve9f(0xea7) = CONST 
    0xea2: JUMPI ve9f(0xea7), ve9e

    Begin block 0xea3
    prev=[0xe81], succ=[]
    =================================
    0xea3: vea3(0x0) = CONST 
    0xea6: REVERT vea3(0x0), vea3(0x0)

    Begin block 0xea7
    prev=[0xe81], succ=[0xed6, 0xeda]
    =================================
    0xea8: vea8(0x1) = CONST 
    0xeaa: veaa(0xa0) = CONST 
    0xeac: veac(0x2) = CONST 
    0xeae: veae(0x10000000000000000000000000000000000000000) = EXP veac(0x2), veaa(0xa0)
    0xeaf: veaf(0xffffffffffffffffffffffffffffffffffffffff) = SUB veae(0x10000000000000000000000000000000000000000), vea8(0x1)
    0xeb2: veb2 = AND v3fb, veaf(0xffffffffffffffffffffffffffffffffffffffff)
    0xeb3: veb3(0x0) = CONST 
    0xeb7: MSTORE veb3(0x0), veb2
    0xeb8: veb8(0x4) = CONST 
    0xeba: veba(0x20) = CONST 
    0xebe: MSTORE veba(0x20), veb8(0x4)
    0xebf: vebf(0x40) = CONST 
    0xec3: vec3 = SHA3 veb3(0x0), vebf(0x40)
    0xec4: vec4 = CALLER 
    0xec7: vec7 = AND veaf(0xffffffffffffffffffffffffffffffffffffffff), vec4
    0xec9: MSTORE veb3(0x0), vec7
    0xecc: MSTORE veba(0x20), vec3
    0xecd: vecd = SHA3 veb3(0x0), vebf(0x40)
    0xece: vece = SLOAD vecd
    0xed0: ved0 = GT v3fe, vece
    0xed1: ved1 = ISZERO ved0
    0xed2: ved2(0xeda) = CONST 
    0xed5: JUMPI ved2(0xeda), ved1

    Begin block 0xed6
    prev=[0xea7], succ=[]
    =================================
    0xed6: ved6(0x0) = CONST 
    0xed9: REVERT ved6(0x0), ved6(0x0)

    Begin block 0xeda
    prev=[0xea7], succ=[0x39499]
    =================================
    0xedb: vedb(0x1) = CONST 
    0xedd: vedd(0xa0) = CONST 
    0xedf: vedf(0x2) = CONST 
    0xee1: vee1(0x10000000000000000000000000000000000000000) = EXP vedf(0x2), vedd(0xa0)
    0xee2: vee2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vee1(0x10000000000000000000000000000000000000000), vedb(0x1)
    0xee5: vee5 = AND v3fb, vee2(0xffffffffffffffffffffffffffffffffffffffff)
    0xee6: vee6(0x0) = CONST 
    0xeea: MSTORE vee6(0x0), vee5
    0xeeb: veeb(0x5) = CONST 
    0xeed: veed(0x20) = CONST 
    0xef1: MSTORE veed(0x20), veeb(0x5)
    0xef2: vef2(0x40) = CONST 
    0xef6: vef6 = SHA3 vee6(0x0), vef2(0x40)
    0xef8: vef8 = SLOAD vef6
    0xefb: vefb = SUB vef8, v3fe
    0xefd: SSTORE vef6, vefb
    0xefe: vefe(0x4) = CONST 
    0xf01: MSTORE veed(0x20), vefe(0x4)
    0xf04: vf04 = SHA3 vee6(0x0), vef2(0x40)
    0xf05: vf05 = CALLER 
    0xf08: vf08 = AND vee2(0xffffffffffffffffffffffffffffffffffffffff), vf05
    0xf0a: MSTORE vee6(0x0), vf08
    0xf0d: MSTORE veed(0x20), vf04
    0xf10: vf10 = SHA3 vee6(0x0), vef2(0x40)
    0xf12: vf12 = SLOAD vf10
    0xf15: vf15 = SUB vf12, v3fe
    0xf17: SSTORE vf10, vf15
    0xf18: vf18(0x3) = CONST 
    0xf1b: vf1b = SLOAD vf18(0x3)
    0xf1e: vf1e = SUB vf1b, v3fe
    0xf20: SSTORE vf18(0x3), vf1e
    0xf22: vf22(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xf46: vf46 = MLOAD vef2(0x40)
    0xf49: MSTORE vf46, v3fe
    0xf4a: vf4a(0x20) = CONST 
    0xf4c: vf4c = ADD vf4a(0x20), vf46
    0xf4d: vf4d(0x40) = CONST 
    0xf4f: vf4f = MLOAD vf4d(0x40)
    0xf52: vf52 = SUB vf4c, vf4f
    0xf54: LOG2 vf4f, vf52, vf22(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vee5
    0xf56: vf56(0x1) = CONST 
    0xf5c: JUMP v3ed(0x39499)

    Begin block 0x39499
    prev=[0xeda], succ=[]
    =================================
    0x3949a: v3949a(0x40) = CONST 
    0x3949c: v3949c = MLOAD v3949a(0x40)
    0x3949e: v3949e = ISZERO vf56(0x1)
    0x3949f: v3949f = ISZERO v3949e
    0x394a1: MSTORE v3949c, v3949f
    0x394a2: v394a2(0x20) = CONST 
    0x394a4: v394a4 = ADD v394a2(0x20), v3949c
    0x394a5: v394a5(0x40) = CONST 
    0x394a7: v394a7 = MLOAD v394a5(0x40)
    0x394aa: v394aa = SUB v394a4, v394a7
    0x394ac: RETURN v394a7, v394aa

}

function changeFrozenStatus(address,bool)() public {
    Begin block 0x403
    prev=[], succ=[0x40a, 0x40e]
    =================================
    0x404: v404 = CALLVALUE 
    0x405: v405 = ISZERO v404
    0x406: v406(0x40e) = CONST 
    0x409: JUMPI v406(0x40e), v405

    Begin block 0x40a
    prev=[0x403], succ=[]
    =================================
    0x40a: v40a(0x0) = CONST 
    0x40d: REVERT v40a(0x0), v40a(0x0)

    Begin block 0x40e
    prev=[0x403], succ=[0xf5d]
    =================================
    0x40f: v40f(0x394cc) = CONST 
    0x412: v412(0x1) = CONST 
    0x414: v414(0xa0) = CONST 
    0x416: v416(0x2) = CONST 
    0x418: v418(0x10000000000000000000000000000000000000000) = EXP v416(0x2), v414(0xa0)
    0x419: v419(0xffffffffffffffffffffffffffffffffffffffff) = SUB v418(0x10000000000000000000000000000000000000000), v412(0x1)
    0x41a: v41a(0x4) = CONST 
    0x41c: v41c = CALLDATALOAD v41a(0x4)
    0x41d: v41d = AND v41c, v419(0xffffffffffffffffffffffffffffffffffffffff)
    0x41e: v41e(0x24) = CONST 
    0x420: v420 = CALLDATALOAD v41e(0x24)
    0x421: v421 = ISZERO v420
    0x422: v422 = ISZERO v421
    0x423: v423(0xf5d) = CONST 
    0x426: JUMP v423(0xf5d)

    Begin block 0xf5d
    prev=[0x40e], succ=[0xf75, 0xf88]
    =================================
    0xf5e: vf5e(0x6) = CONST 
    0xf60: vf60 = SLOAD vf5e(0x6)
    0xf61: vf61 = CALLER 
    0xf62: vf62(0x1) = CONST 
    0xf64: vf64(0xa0) = CONST 
    0xf66: vf66(0x2) = CONST 
    0xf68: vf68(0x10000000000000000000000000000000000000000) = EXP vf66(0x2), vf64(0xa0)
    0xf69: vf69(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf68(0x10000000000000000000000000000000000000000), vf62(0x1)
    0xf6c: vf6c = AND vf69(0xffffffffffffffffffffffffffffffffffffffff), vf61
    0xf6e: vf6e = AND vf60, vf69(0xffffffffffffffffffffffffffffffffffffffff)
    0xf6f: vf6f = EQ vf6e, vf6c
    0xf71: vf71(0xf88) = CONST 
    0xf74: JUMPI vf71(0xf88), vf6f

    Begin block 0xf75
    prev=[0xf5d], succ=[0xf88]
    =================================
    0xf76: vf76(0x7) = CONST 
    0xf78: vf78 = SLOAD vf76(0x7)
    0xf79: vf79 = CALLER 
    0xf7a: vf7a(0x1) = CONST 
    0xf7c: vf7c(0xa0) = CONST 
    0xf7e: vf7e(0x2) = CONST 
    0xf80: vf80(0x10000000000000000000000000000000000000000) = EXP vf7e(0x2), vf7c(0xa0)
    0xf81: vf81(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf80(0x10000000000000000000000000000000000000000), vf7a(0x1)
    0xf84: vf84 = AND vf81(0xffffffffffffffffffffffffffffffffffffffff), vf79
    0xf86: vf86 = AND vf78, vf81(0xffffffffffffffffffffffffffffffffffffffff)
    0xf87: vf87 = EQ vf86, vf84
    0x12722: v12722(0xf88) = CONST 
    0x12742: JUMP v12722(0xf88)

    Begin block 0xf88
    prev=[0xf5d, 0xf75], succ=[0xf8f, 0xf93]
    =================================
    0xf88_0x0: vf88_0 = PHI vf6f, vf87
    0xf89: vf89 = ISZERO vf88_0
    0xf8a: vf8a = ISZERO vf89
    0xf8b: vf8b(0xf93) = CONST 
    0xf8e: JUMPI vf8b(0xf93), vf8a

    Begin block 0xf8f
    prev=[0xf88], succ=[]
    =================================
    0xf8f: vf8f(0x0) = CONST 
    0xf92: REVERT vf8f(0x0), vf8f(0x0)

    Begin block 0xf93
    prev=[0xf88], succ=[0x394cc]
    =================================
    0xf94: vf94(0x1) = CONST 
    0xf96: vf96(0xa0) = CONST 
    0xf98: vf98(0x2) = CONST 
    0xf9a: vf9a(0x10000000000000000000000000000000000000000) = EXP vf98(0x2), vf96(0xa0)
    0xf9b: vf9b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf9a(0x10000000000000000000000000000000000000000), vf94(0x1)
    0xf9f: vf9f = AND vf9b(0xffffffffffffffffffffffffffffffffffffffff), v41d
    0xfa0: vfa0(0x0) = CONST 
    0xfa4: MSTORE vfa0(0x0), vf9f
    0xfa5: vfa5(0xa) = CONST 
    0xfa7: vfa7(0x20) = CONST 
    0xfa9: MSTORE vfa7(0x20), vfa5(0xa)
    0xfaa: vfaa(0x40) = CONST 
    0xfad: vfad = SHA3 vfa0(0x0), vfaa(0x40)
    0xfaf: vfaf = SLOAD vfad
    0xfb0: vfb0(0xff) = CONST 
    0xfb2: vfb2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vfb0(0xff)
    0xfb3: vfb3 = AND vfb2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vfaf
    0xfb5: vfb5 = ISZERO v422
    0xfb6: vfb6 = ISZERO vfb5
    0xfba: vfba = OR vfb6, vfb3
    0xfbc: SSTORE vfad, vfba
    0xfbd: JUMP v40f(0x394cc)

    Begin block 0x394cc
    prev=[0xf93], succ=[]
    =================================
    0x394cd: STOP 

}

function pause()() public {
    Begin block 0x427
    prev=[], succ=[0x42e, 0x432]
    =================================
    0x428: v428 = CALLVALUE 
    0x429: v429 = ISZERO v428
    0x42a: v42a(0x432) = CONST 
    0x42d: JUMPI v42a(0x432), v429

    Begin block 0x42e
    prev=[0x427], succ=[]
    =================================
    0x42e: v42e(0x0) = CONST 
    0x431: REVERT v42e(0x0), v42e(0x0)

    Begin block 0x432
    prev=[0x427], succ=[0xfbe]
    =================================
    0x433: v433(0x394ed) = CONST 
    0x436: v436(0xfbe) = CONST 
    0x439: JUMP v436(0xfbe)

    Begin block 0xfbe
    prev=[0x432], succ=[0xfd6, 0xfe9]
    =================================
    0xfbf: vfbf(0x6) = CONST 
    0xfc1: vfc1 = SLOAD vfbf(0x6)
    0xfc2: vfc2 = CALLER 
    0xfc3: vfc3(0x1) = CONST 
    0xfc5: vfc5(0xa0) = CONST 
    0xfc7: vfc7(0x2) = CONST 
    0xfc9: vfc9(0x10000000000000000000000000000000000000000) = EXP vfc7(0x2), vfc5(0xa0)
    0xfca: vfca(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfc9(0x10000000000000000000000000000000000000000), vfc3(0x1)
    0xfcd: vfcd = AND vfca(0xffffffffffffffffffffffffffffffffffffffff), vfc2
    0xfcf: vfcf = AND vfc1, vfca(0xffffffffffffffffffffffffffffffffffffffff)
    0xfd0: vfd0 = EQ vfcf, vfcd
    0xfd2: vfd2(0xfe9) = CONST 
    0xfd5: JUMPI vfd2(0xfe9), vfd0

    Begin block 0xfd6
    prev=[0xfbe], succ=[0xfe9]
    =================================
    0xfd7: vfd7(0x7) = CONST 
    0xfd9: vfd9 = SLOAD vfd7(0x7)
    0xfda: vfda = CALLER 
    0xfdb: vfdb(0x1) = CONST 
    0xfdd: vfdd(0xa0) = CONST 
    0xfdf: vfdf(0x2) = CONST 
    0xfe1: vfe1(0x10000000000000000000000000000000000000000) = EXP vfdf(0x2), vfdd(0xa0)
    0xfe2: vfe2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfe1(0x10000000000000000000000000000000000000000), vfdb(0x1)
    0xfe5: vfe5 = AND vfe2(0xffffffffffffffffffffffffffffffffffffffff), vfda
    0xfe7: vfe7 = AND vfd9, vfe2(0xffffffffffffffffffffffffffffffffffffffff)
    0xfe8: vfe8 = EQ vfe7, vfe5
    0x13122: v13122(0xfe9) = CONST 
    0x13142: JUMP v13122(0xfe9)

    Begin block 0xfe9
    prev=[0xfbe, 0xfd6], succ=[0xff0, 0xff4]
    =================================
    0xfe9_0x0: vfe9_0 = PHI vfd0, vfe8
    0xfea: vfea = ISZERO vfe9_0
    0xfeb: vfeb = ISZERO vfea
    0xfec: vfec(0xff4) = CONST 
    0xfef: JUMPI vfec(0xff4), vfeb

    Begin block 0xff0
    prev=[0xfe9], succ=[]
    =================================
    0xff0: vff0(0x0) = CONST 
    0xff3: REVERT vff0(0x0), vff0(0x0)

    Begin block 0xff4
    prev=[0xfe9], succ=[0x100d, 0x1019]
    =================================
    0xff5: vff5(0x6) = CONST 
    0xff7: vff7 = SLOAD vff5(0x6)
    0xff8: vff8 = CALLER 
    0xff9: vff9(0x1) = CONST 
    0xffb: vffb(0xa0) = CONST 
    0xffd: vffd(0x2) = CONST 
    0xfff: vfff(0x10000000000000000000000000000000000000000) = EXP vffd(0x2), vffb(0xa0)
    0x1000: v1000(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfff(0x10000000000000000000000000000000000000000), vff9(0x1)
    0x1003: v1003 = AND v1000(0xffffffffffffffffffffffffffffffffffffffff), vff8
    0x1005: v1005 = AND vff7, v1000(0xffffffffffffffffffffffffffffffffffffffff)
    0x1006: v1006 = EQ v1005, v1003
    0x1008: v1008 = ISZERO v1006
    0x1009: v1009(0x1019) = CONST 
    0x100c: JUMPI v1009(0x1019), v1008

    Begin block 0x100d
    prev=[0xff4], succ=[0x1019]
    =================================
    0x100e: v100e(0xd) = CONST 
    0x1010: v1010 = SLOAD v100e(0xd)
    0x1011: v1011(0x100) = CONST 
    0x1015: v1015 = DIV v1010, v1011(0x100)
    0x1016: v1016(0xff) = CONST 
    0x1018: v1018 = AND v1016(0xff), v1015
    0x13b22: v13b22(0x1019) = CONST 
    0x13b42: JUMP v13b22(0x1019)

    Begin block 0x1019
    prev=[0xff4, 0x100d], succ=[0x101f, 0x1044]
    =================================
    0x1019_0x0: v1019_0 = PHI v1006, v1018
    0x101b: v101b(0x1044) = CONST 
    0x101e: JUMPI v101b(0x1044), v1019_0

    Begin block 0x101f
    prev=[0x1019], succ=[0x1038, 0x1044]
    =================================
    0x1020: v1020(0x7) = CONST 
    0x1022: v1022 = SLOAD v1020(0x7)
    0x1023: v1023 = CALLER 
    0x1024: v1024(0x1) = CONST 
    0x1026: v1026(0xa0) = CONST 
    0x1028: v1028(0x2) = CONST 
    0x102a: v102a(0x10000000000000000000000000000000000000000) = EXP v1028(0x2), v1026(0xa0)
    0x102b: v102b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v102a(0x10000000000000000000000000000000000000000), v1024(0x1)
    0x102e: v102e = AND v102b(0xffffffffffffffffffffffffffffffffffffffff), v1023
    0x1030: v1030 = AND v1022, v102b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1031: v1031 = EQ v1030, v102e
    0x1033: v1033 = ISZERO v1031
    0x1034: v1034(0x1044) = CONST 
    0x1037: JUMPI v1034(0x1044), v1033

    Begin block 0x1038
    prev=[0x101f], succ=[0x1044]
    =================================
    0x1039: v1039(0xd) = CONST 
    0x103b: v103b = SLOAD v1039(0xd)
    0x103c: v103c(0x100) = CONST 
    0x1040: v1040 = DIV v103b, v103c(0x100)
    0x1041: v1041(0xff) = CONST 
    0x1043: v1043 = AND v1041(0xff), v1040
    0x14522: v14522(0x1044) = CONST 
    0x14542: JUMP v14522(0x1044)

    Begin block 0x1044
    prev=[0x1019, 0x101f, 0x1038], succ=[0x104a, 0x1057]
    =================================
    0x1044_0x0: v1044_0 = PHI v1006, v1018, v1031, v1043
    0x1046: v1046(0x1057) = CONST 
    0x1049: JUMPI v1046(0x1057), v1044_0

    Begin block 0x104a
    prev=[0x1044], succ=[0x1057]
    =================================
    0x104b: v104b(0xd) = CONST 
    0x104d: v104d = SLOAD v104b(0xd)
    0x104e: v104e(0x100) = CONST 
    0x1052: v1052 = DIV v104d, v104e(0x100)
    0x1053: v1053(0xff) = CONST 
    0x1055: v1055 = AND v1053(0xff), v1052
    0x1056: v1056 = ISZERO v1055
    0x14f22: v14f22(0x1057) = CONST 
    0x14f42: JUMP v14f22(0x1057)

    Begin block 0x1057
    prev=[0x1044, 0x104a], succ=[0x105e, 0x1062]
    =================================
    0x1057_0x0: v1057_0 = PHI v1006, v1018, v1031, v1043, v1056
    0x1058: v1058 = ISZERO v1057_0
    0x1059: v1059 = ISZERO v1058
    0x105a: v105a(0x1062) = CONST 
    0x105d: JUMPI v105a(0x1062), v1059

    Begin block 0x105e
    prev=[0x1057], succ=[]
    =================================
    0x105e: v105e(0x0) = CONST 
    0x1061: REVERT v105e(0x0), v105e(0x0)

    Begin block 0x1062
    prev=[0x1057], succ=[0x394ed]
    =================================
    0x1063: v1063(0xd) = CONST 
    0x1066: v1066 = SLOAD v1063(0xd)
    0x1067: v1067(0xff00) = CONST 
    0x106a: v106a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v1067(0xff00)
    0x106b: v106b = AND v106a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v1066
    0x106c: v106c(0x100) = CONST 
    0x106f: v106f = OR v106c(0x100), v106b
    0x1071: SSTORE v1063(0xd), v106f
    0x1072: v1072(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625) = CONST 
    0x1093: v1093(0x40) = CONST 
    0x1095: v1095 = MLOAD v1093(0x40)
    0x1096: v1096(0x40) = CONST 
    0x1098: v1098 = MLOAD v1096(0x40)
    0x109b: v109b = SUB v1095, v1098
    0x109d: LOG1 v1098, v109b, v1072(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625)
    0x109e: JUMP v433(0x394ed)

    Begin block 0x394ed
    prev=[0x1062], succ=[]
    =================================
    0x394ee: STOP 

}

function frozenAccounts(address)() public {
    Begin block 0x43a
    prev=[], succ=[0x441, 0x445]
    =================================
    0x43b: v43b = CALLVALUE 
    0x43c: v43c = ISZERO v43b
    0x43d: v43d(0x445) = CONST 
    0x440: JUMPI v43d(0x445), v43c

    Begin block 0x441
    prev=[0x43a], succ=[]
    =================================
    0x441: v441(0x0) = CONST 
    0x444: REVERT v441(0x0), v441(0x0)

    Begin block 0x445
    prev=[0x43a], succ=[0x109f]
    =================================
    0x446: v446(0x3950e) = CONST 
    0x449: v449(0x1) = CONST 
    0x44b: v44b(0xa0) = CONST 
    0x44d: v44d(0x2) = CONST 
    0x44f: v44f(0x10000000000000000000000000000000000000000) = EXP v44d(0x2), v44b(0xa0)
    0x450: v450(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44f(0x10000000000000000000000000000000000000000), v449(0x1)
    0x451: v451(0x4) = CONST 
    0x453: v453 = CALLDATALOAD v451(0x4)
    0x454: v454 = AND v453, v450(0xffffffffffffffffffffffffffffffffffffffff)
    0x455: v455(0x109f) = CONST 
    0x458: JUMP v455(0x109f)

    Begin block 0x109f
    prev=[0x445], succ=[0x3950e]
    =================================
    0x10a0: v10a0(0xa) = CONST 
    0x10a2: v10a2(0x20) = CONST 
    0x10a4: MSTORE v10a2(0x20), v10a0(0xa)
    0x10a5: v10a5(0x0) = CONST 
    0x10a9: MSTORE v10a5(0x0), v454
    0x10aa: v10aa(0x40) = CONST 
    0x10ad: v10ad = SHA3 v10a5(0x0), v10aa(0x40)
    0x10ae: v10ae = SLOAD v10ad
    0x10af: v10af(0xff) = CONST 
    0x10b1: v10b1 = AND v10af(0xff), v10ae
    0x10b3: JUMP v446(0x3950e)

    Begin block 0x3950e
    prev=[0x109f], succ=[]
    =================================
    0x3950f: v3950f(0x40) = CONST 
    0x39511: v39511 = MLOAD v3950f(0x40)
    0x39513: v39513 = ISZERO v10b1
    0x39514: v39514 = ISZERO v39513
    0x39516: MSTORE v39511, v39514
    0x39517: v39517(0x20) = CONST 
    0x39519: v39519 = ADD v39517(0x20), v39511
    0x3951a: v3951a(0x40) = CONST 
    0x3951c: v3951c = MLOAD v3951a(0x40)
    0x3951f: v3951f = SUB v39519, v3951c
    0x39521: RETURN v3951c, v3951f

}

function owner()() public {
    Begin block 0x459
    prev=[], succ=[0x460, 0x464]
    =================================
    0x45a: v45a = CALLVALUE 
    0x45b: v45b = ISZERO v45a
    0x45c: v45c(0x464) = CONST 
    0x45f: JUMPI v45c(0x464), v45b

    Begin block 0x460
    prev=[0x459], succ=[]
    =================================
    0x460: v460(0x0) = CONST 
    0x463: REVERT v460(0x0), v460(0x0)

    Begin block 0x464
    prev=[0x459], succ=[0x10b4]
    =================================
    0x465: v465(0x39541) = CONST 
    0x468: v468(0x10b4) = CONST 
    0x46b: JUMP v468(0x10b4)

    Begin block 0x10b4
    prev=[0x464], succ=[0x39541]
    =================================
    0x10b5: v10b5(0x6) = CONST 
    0x10b7: v10b7 = SLOAD v10b5(0x6)
    0x10b8: v10b8(0x1) = CONST 
    0x10ba: v10ba(0xa0) = CONST 
    0x10bc: v10bc(0x2) = CONST 
    0x10be: v10be(0x10000000000000000000000000000000000000000) = EXP v10bc(0x2), v10ba(0xa0)
    0x10bf: v10bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10be(0x10000000000000000000000000000000000000000), v10b8(0x1)
    0x10c0: v10c0 = AND v10bf(0xffffffffffffffffffffffffffffffffffffffff), v10b7
    0x10c2: JUMP v465(0x39541)

    Begin block 0x39541
    prev=[0x10b4], succ=[]
    =================================
    0x39542: v39542(0x40) = CONST 
    0x39544: v39544 = MLOAD v39542(0x40)
    0x39545: v39545(0x1) = CONST 
    0x39547: v39547(0xa0) = CONST 
    0x39549: v39549(0x2) = CONST 
    0x3954b: v3954b(0x10000000000000000000000000000000000000000) = EXP v39549(0x2), v39547(0xa0)
    0x3954c: v3954c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3954b(0x10000000000000000000000000000000000000000), v39545(0x1)
    0x3954f: v3954f = AND v10c0, v3954c(0xffffffffffffffffffffffffffffffffffffffff)
    0x39551: MSTORE v39544, v3954f
    0x39552: v39552(0x20) = CONST 
    0x39554: v39554 = ADD v39552(0x20), v39544
    0x39555: v39555(0x40) = CONST 
    0x39557: v39557 = MLOAD v39555(0x40)
    0x3955a: v3955a = SUB v39554, v39557
    0x3955c: RETURN v39557, v3955a

}

function symbol()() public {
    Begin block 0x488
    prev=[], succ=[0x48f, 0x493]
    =================================
    0x489: v489 = CALLVALUE 
    0x48a: v48a = ISZERO v489
    0x48b: v48b(0x493) = CONST 
    0x48e: JUMPI v48b(0x493), v48a

    Begin block 0x48f
    prev=[0x488], succ=[]
    =================================
    0x48f: v48f(0x0) = CONST 
    0x492: REVERT v48f(0x0), v48f(0x0)

    Begin block 0x493
    prev=[0x488], succ=[0x3957c]
    =================================
    0x494: v494(0x3957c) = CONST 
    0x497: v497(0x10c3) = CONST 
    0x49a: v49a_0, v49a_1 = CALLPRIVATE v497(0x10c3), v494(0x3957c)

    Begin block 0x3957c
    prev=[0x493], succ=[0x1a50x488]
    =================================
    0x3957d: v3957d(0x40) = CONST 
    0x3957f: v3957f = MLOAD v3957d(0x40)
    0x39580: v39580(0x20) = CONST 
    0x39584: MSTORE v3957f, v39580(0x20)
    0x39588: v39588 = ADD v3957f, v39580(0x20)
    0x3958c: v3958c = MLOAD v49a_0
    0x3958e: MSTORE v39588, v3958c
    0x3958f: v3958f(0x20) = CONST 
    0x39591: v39591 = ADD v3958f(0x20), v39588
    0x39595: v39595 = MLOAD v49a_0
    0x39597: v39597(0x20) = CONST 
    0x39599: v39599 = ADD v39597(0x20), v49a_0
    0x3959e: v3959e(0x0) = CONST 
    0x3c11d: v3c11d(0x1a5) = CONST 
    0x3c13d: JUMP v3c11d(0x1a5)

    Begin block 0x1a50x488
    prev=[0x3957c, 0x1ae0x488], succ=[0x1ae0x488, 0x1bd0x488]
    =================================
    0x1a50x488_0x0: v1a5488_0 = PHI v3959e(0x0), v4881b8
    0x1a80x488: v4881a8 = LT v1a5488_0, v39595
    0x1a90x488: v4881a9 = ISZERO v4881a8
    0x1aa0x488: v4881aa(0x1bd) = CONST 
    0x1ad0x488: JUMPI v4881aa(0x1bd), v4881a9

    Begin block 0x1ae0x488
    prev=[0x1a50x488], succ=[0x1a50x488]
    =================================
    0x1ae0x488_0x0: v1ae488_0 = PHI v3959e(0x0), v4881b8
    0x1b00x488: v4881b0 = ADD v39599, v1ae488_0
    0x1b10x488: v4881b1 = MLOAD v4881b0
    0x1b40x488: v4881b4 = ADD v1ae488_0, v39591
    0x1b50x488: MSTORE v4881b4, v4881b1
    0x1b60x488: v4881b6(0x20) = CONST 
    0x1b80x488: v4881b8 = ADD v4881b6(0x20), v1ae488_0
    0x1b90x488: v4881b9(0x1a5) = CONST 
    0x1bc0x488: JUMP v4881b9(0x1a5)

    Begin block 0x1bd0x488
    prev=[0x1a50x488], succ=[0x1d10x488, 0x1ea0x488]
    =================================
    0x1c60x488: v4881c6 = ADD v39595, v39591
    0x1c80x488: v4881c8(0x1f) = CONST 
    0x1ca0x488: v4881ca = AND v4881c8(0x1f), v39595
    0x1cc0x488: v4881cc = ISZERO v4881ca
    0x1cd0x488: v4881cd(0x1ea) = CONST 
    0x1d00x488: JUMPI v4881cd(0x1ea), v4881cc

    Begin block 0x1d10x488
    prev=[0x1bd0x488], succ=[0x1ea0x488]
    =================================
    0x1d30x488: v4881d3 = SUB v4881c6, v4881ca
    0x1d50x488: v4881d5 = MLOAD v4881d3
    0x1d60x488: v4881d6(0x1) = CONST 
    0x1d90x488: v4881d9(0x20) = CONST 
    0x1db0x488: v4881db = SUB v4881d9(0x20), v4881ca
    0x1dc0x488: v4881dc(0x100) = CONST 
    0x1df0x488: v4881df = EXP v4881dc(0x100), v4881db
    0x1e00x488: v4881e0 = SUB v4881df, v4881d6(0x1)
    0x1e10x488: v4881e1 = NOT v4881e0
    0x1e20x488: v4881e2 = AND v4881e1, v4881d5
    0x1e40x488: MSTORE v4881d3, v4881e2
    0x1e50x488: v4881e5(0x20) = CONST 
    0x1e70x488: v4881e7 = ADD v4881e5(0x20), v4881d3
    0x37220x488: v4883722(0x1ea) = CONST 
    0x37420x488: JUMP v4883722(0x1ea)

    Begin block 0x1ea0x488
    prev=[0x1bd0x488, 0x1d10x488], succ=[]
    =================================
    0x1ea0x488_0x1: v1ea488_1 = PHI v4881c6, v4881e7
    0x1f00x488: v4881f0(0x40) = CONST 
    0x1f20x488: v4881f2 = MLOAD v4881f0(0x40)
    0x1f50x488: v4881f5 = SUB v1ea488_1, v4881f2
    0x1f70x488: RETURN v4881f2, v4881f5

}

function transfer(address,uint256)() public {
    Begin block 0x49b
    prev=[], succ=[0x4a2, 0x4a6]
    =================================
    0x49c: v49c = CALLVALUE 
    0x49d: v49d = ISZERO v49c
    0x49e: v49e(0x4a6) = CONST 
    0x4a1: JUMPI v49e(0x4a6), v49d

    Begin block 0x4a2
    prev=[0x49b], succ=[]
    =================================
    0x4a2: v4a2(0x0) = CONST 
    0x4a5: REVERT v4a2(0x0), v4a2(0x0)

    Begin block 0x4a6
    prev=[0x49b], succ=[0x3c15d]
    =================================
    0x4a7: v4a7(0x3c15d) = CONST 
    0x4aa: v4aa(0x1) = CONST 
    0x4ac: v4ac(0xa0) = CONST 
    0x4ae: v4ae(0x2) = CONST 
    0x4b0: v4b0(0x10000000000000000000000000000000000000000) = EXP v4ae(0x2), v4ac(0xa0)
    0x4b1: v4b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b0(0x10000000000000000000000000000000000000000), v4aa(0x1)
    0x4b2: v4b2(0x4) = CONST 
    0x4b4: v4b4 = CALLDATALOAD v4b2(0x4)
    0x4b5: v4b5 = AND v4b4, v4b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b6: v4b6(0x24) = CONST 
    0x4b8: v4b8 = CALLDATALOAD v4b6(0x24)
    0x4b9: v4b9(0x112e) = CONST 
    0x4bc: CALLPRIVATE v4b9(0x112e), v4b8, v4b5, v4a7(0x3c15d)

    Begin block 0x3c15d
    prev=[0x4a6], succ=[]
    =================================
    0x3c15e: STOP 

}

function lockupAccount(address,uint256)() public {
    Begin block 0x4bd
    prev=[], succ=[0x4c4, 0x4c8]
    =================================
    0x4be: v4be = CALLVALUE 
    0x4bf: v4bf = ISZERO v4be
    0x4c0: v4c0(0x4c8) = CONST 
    0x4c3: JUMPI v4c0(0x4c8), v4bf

    Begin block 0x4c4
    prev=[0x4bd], succ=[]
    =================================
    0x4c4: v4c4(0x0) = CONST 
    0x4c7: REVERT v4c4(0x0), v4c4(0x0)

    Begin block 0x4c8
    prev=[0x4bd], succ=[0x113d]
    =================================
    0x4c9: v4c9(0x3c17e) = CONST 
    0x4cc: v4cc(0x1) = CONST 
    0x4ce: v4ce(0xa0) = CONST 
    0x4d0: v4d0(0x2) = CONST 
    0x4d2: v4d2(0x10000000000000000000000000000000000000000) = EXP v4d0(0x2), v4ce(0xa0)
    0x4d3: v4d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d2(0x10000000000000000000000000000000000000000), v4cc(0x1)
    0x4d4: v4d4(0x4) = CONST 
    0x4d6: v4d6 = CALLDATALOAD v4d4(0x4)
    0x4d7: v4d7 = AND v4d6, v4d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d8: v4d8(0x24) = CONST 
    0x4da: v4da = CALLDATALOAD v4d8(0x24)
    0x4db: v4db(0x113d) = CONST 
    0x4de: JUMP v4db(0x113d)

    Begin block 0x113d
    prev=[0x4c8], succ=[0x1155, 0x1168]
    =================================
    0x113e: v113e(0x6) = CONST 
    0x1140: v1140 = SLOAD v113e(0x6)
    0x1141: v1141 = CALLER 
    0x1142: v1142(0x1) = CONST 
    0x1144: v1144(0xa0) = CONST 
    0x1146: v1146(0x2) = CONST 
    0x1148: v1148(0x10000000000000000000000000000000000000000) = EXP v1146(0x2), v1144(0xa0)
    0x1149: v1149(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1148(0x10000000000000000000000000000000000000000), v1142(0x1)
    0x114c: v114c = AND v1149(0xffffffffffffffffffffffffffffffffffffffff), v1141
    0x114e: v114e = AND v1140, v1149(0xffffffffffffffffffffffffffffffffffffffff)
    0x114f: v114f = EQ v114e, v114c
    0x1151: v1151(0x1168) = CONST 
    0x1154: JUMPI v1151(0x1168), v114f

    Begin block 0x1155
    prev=[0x113d], succ=[0x1168]
    =================================
    0x1156: v1156(0x7) = CONST 
    0x1158: v1158 = SLOAD v1156(0x7)
    0x1159: v1159 = CALLER 
    0x115a: v115a(0x1) = CONST 
    0x115c: v115c(0xa0) = CONST 
    0x115e: v115e(0x2) = CONST 
    0x1160: v1160(0x10000000000000000000000000000000000000000) = EXP v115e(0x2), v115c(0xa0)
    0x1161: v1161(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1160(0x10000000000000000000000000000000000000000), v115a(0x1)
    0x1164: v1164 = AND v1161(0xffffffffffffffffffffffffffffffffffffffff), v1159
    0x1166: v1166 = AND v1158, v1161(0xffffffffffffffffffffffffffffffffffffffff)
    0x1167: v1167 = EQ v1166, v1164
    0x15922: v15922(0x1168) = CONST 
    0x15942: JUMP v15922(0x1168)

    Begin block 0x1168
    prev=[0x113d, 0x1155], succ=[0x116f, 0x1173]
    =================================
    0x1168_0x0: v1168_0 = PHI v114f, v1167
    0x1169: v1169 = ISZERO v1168_0
    0x116a: v116a = ISZERO v1169
    0x116b: v116b(0x1173) = CONST 
    0x116e: JUMPI v116b(0x1173), v116a

    Begin block 0x116f
    prev=[0x1168], succ=[]
    =================================
    0x116f: v116f(0x0) = CONST 
    0x1172: REVERT v116f(0x0), v116f(0x0)

    Begin block 0x1173
    prev=[0x1168], succ=[0x1196, 0x11b2]
    =================================
    0x1174: v1174(0x1) = CONST 
    0x1176: v1176(0xa0) = CONST 
    0x1178: v1178(0x2) = CONST 
    0x117a: v117a(0x10000000000000000000000000000000000000000) = EXP v1178(0x2), v1176(0xa0)
    0x117b: v117b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v117a(0x10000000000000000000000000000000000000000), v1174(0x1)
    0x117d: v117d = AND v4d7, v117b(0xffffffffffffffffffffffffffffffffffffffff)
    0x117e: v117e(0x0) = CONST 
    0x1182: MSTORE v117e(0x0), v117d
    0x1183: v1183(0x8) = CONST 
    0x1185: v1185(0x20) = CONST 
    0x1187: MSTORE v1185(0x20), v1183(0x8)
    0x1188: v1188(0x40) = CONST 
    0x118b: v118b = SHA3 v117e(0x0), v1188(0x40)
    0x118c: v118c = SLOAD v118b
    0x118d: v118d(0xff) = CONST 
    0x118f: v118f = AND v118d(0xff), v118c
    0x1191: v1191 = ISZERO v118f
    0x1192: v1192(0x11b2) = CONST 
    0x1195: JUMPI v1192(0x11b2), v1191

    Begin block 0x1196
    prev=[0x1173], succ=[0x11b2]
    =================================
    0x1197: v1197(0x1) = CONST 
    0x1199: v1199(0xa0) = CONST 
    0x119b: v119b(0x2) = CONST 
    0x119d: v119d(0x10000000000000000000000000000000000000000) = EXP v119b(0x2), v1199(0xa0)
    0x119e: v119e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v119d(0x10000000000000000000000000000000000000000), v1197(0x1)
    0x11a0: v11a0 = AND v4d7, v119e(0xffffffffffffffffffffffffffffffffffffffff)
    0x11a1: v11a1(0x0) = CONST 
    0x11a5: MSTORE v11a1(0x0), v11a0
    0x11a6: v11a6(0x9) = CONST 
    0x11a8: v11a8(0x20) = CONST 
    0x11aa: MSTORE v11a8(0x20), v11a6(0x9)
    0x11ab: v11ab(0x40) = CONST 
    0x11ae: v11ae = SHA3 v11a1(0x0), v11ab(0x40)
    0x11af: v11af = SLOAD v11ae
    0x11b0: v11b0 = TIMESTAMP 
    0x11b1: v11b1 = GT v11b0, v11af
    0x16322: v16322(0x11b2) = CONST 
    0x16342: JUMP v16322(0x11b2)

    Begin block 0x11b2
    prev=[0x1173, 0x1196], succ=[0x11b8, 0x11d6]
    =================================
    0x11b2_0x0: v11b2_0 = PHI v118f, v11b1
    0x11b4: v11b4(0x11d6) = CONST 
    0x11b7: JUMPI v11b4(0x11d6), v11b2_0

    Begin block 0x11b8
    prev=[0x11b2], succ=[0x11d6]
    =================================
    0x11b9: v11b9(0x1) = CONST 
    0x11bb: v11bb(0xa0) = CONST 
    0x11bd: v11bd(0x2) = CONST 
    0x11bf: v11bf(0x10000000000000000000000000000000000000000) = EXP v11bd(0x2), v11bb(0xa0)
    0x11c0: v11c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11bf(0x10000000000000000000000000000000000000000), v11b9(0x1)
    0x11c2: v11c2 = AND v4d7, v11c0(0xffffffffffffffffffffffffffffffffffffffff)
    0x11c3: v11c3(0x0) = CONST 
    0x11c7: MSTORE v11c3(0x0), v11c2
    0x11c8: v11c8(0x8) = CONST 
    0x11ca: v11ca(0x20) = CONST 
    0x11cc: MSTORE v11ca(0x20), v11c8(0x8)
    0x11cd: v11cd(0x40) = CONST 
    0x11d0: v11d0 = SHA3 v11c3(0x0), v11cd(0x40)
    0x11d1: v11d1 = SLOAD v11d0
    0x11d2: v11d2(0xff) = CONST 
    0x11d4: v11d4 = AND v11d2(0xff), v11d1
    0x11d5: v11d5 = ISZERO v11d4
    0x16d22: v16d22(0x11d6) = CONST 
    0x16d42: JUMP v16d22(0x11d6)

    Begin block 0x11d6
    prev=[0x11b2, 0x11b8], succ=[0x11dd, 0x11e1]
    =================================
    0x11d6_0x0: v11d6_0 = PHI v118f, v11b1, v11d5
    0x11d7: v11d7 = ISZERO v11d6_0
    0x11d8: v11d8 = ISZERO v11d7
    0x11d9: v11d9(0x11e1) = CONST 
    0x11dc: JUMPI v11d9(0x11e1), v11d8

    Begin block 0x11dd
    prev=[0x11d6], succ=[]
    =================================
    0x11dd: v11dd(0x0) = CONST 
    0x11e0: REVERT v11dd(0x0), v11dd(0x0)

    Begin block 0x11e1
    prev=[0x11d6], succ=[0x3c17e]
    =================================
    0x11e2: v11e2(0x1) = CONST 
    0x11e4: v11e4(0xa0) = CONST 
    0x11e6: v11e6(0x2) = CONST 
    0x11e8: v11e8(0x10000000000000000000000000000000000000000) = EXP v11e6(0x2), v11e4(0xa0)
    0x11e9: v11e9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11e8(0x10000000000000000000000000000000000000000), v11e2(0x1)
    0x11ec: v11ec = AND v4d7, v11e9(0xffffffffffffffffffffffffffffffffffffffff)
    0x11ed: v11ed(0x0) = CONST 
    0x11f1: MSTORE v11ed(0x0), v11ec
    0x11f2: v11f2(0x9) = CONST 
    0x11f4: v11f4(0x20) = CONST 
    0x11f8: MSTORE v11f4(0x20), v11f2(0x9)
    0x11f9: v11f9(0x40) = CONST 
    0x11fd: v11fd = SHA3 v11ed(0x0), v11f9(0x40)
    0x11fe: v11fe = TIMESTAMP 
    0x1201: v1201 = ADD v4da, v11fe
    0x1204: SSTORE v11fd, v1201
    0x1205: v1205(0x8) = CONST 
    0x1208: MSTORE v11f4(0x20), v1205(0x8)
    0x1209: v1209 = SHA3 v11ed(0x0), v11f9(0x40)
    0x120b: v120b = SLOAD v1209
    0x120c: v120c(0xff) = CONST 
    0x120e: v120e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v120c(0xff)
    0x120f: v120f = AND v120e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v120b
    0x1210: v1210(0x1) = CONST 
    0x1212: v1212 = OR v1210(0x1), v120f
    0x1214: SSTORE v1209, v1212
    0x1215: JUMP v4c9(0x3c17e)

    Begin block 0x3c17e
    prev=[0x11e1], succ=[]
    =================================
    0x3c17f: STOP 

}

function setSymbol(string)() public {
    Begin block 0x4df
    prev=[], succ=[0x4e6, 0x4ea]
    =================================
    0x4e0: v4e0 = CALLVALUE 
    0x4e1: v4e1 = ISZERO v4e0
    0x4e2: v4e2(0x4ea) = CONST 
    0x4e5: JUMPI v4e2(0x4ea), v4e1

    Begin block 0x4e6
    prev=[0x4df], succ=[]
    =================================
    0x4e6: v4e6(0x0) = CONST 
    0x4e9: REVERT v4e6(0x0), v4e6(0x0)

    Begin block 0x4ea
    prev=[0x4df], succ=[0x3c19f]
    =================================
    0x4eb: v4eb(0x3c19f) = CONST 
    0x4ee: v4ee(0x4) = CONST 
    0x4f0: v4f0(0x24) = CONST 
    0x4f3: v4f3 = CALLDATALOAD v4ee(0x4)
    0x4f6: v4f6 = ADD v4f3, v4f0(0x24)
    0x4f9: v4f9 = ADD v4ee(0x4), v4f3
    0x4fa: v4fa = CALLDATALOAD v4f9
    0x4fc: v4fc(0x20) = CONST 
    0x4fe: v4fe(0x1f) = CONST 
    0x501: v501 = ADD v4fa, v4fe(0x1f)
    0x504: v504 = DIV v501, v4fc(0x20)
    0x506: v506 = MUL v4fc(0x20), v504
    0x507: v507 = ADD v506, v4fc(0x20)
    0x508: v508(0x40) = CONST 
    0x50a: v50a = MLOAD v508(0x40)
    0x50d: v50d = ADD v50a, v507
    0x50e: v50e(0x40) = CONST 
    0x510: MSTORE v50e(0x40), v50d
    0x513: MSTORE v50a, v4fa
    0x517: v517(0x20) = CONST 
    0x51a: v51a = ADD v50a, v517(0x20)
    0x520: CALLDATACOPY v51a, v4f6, v4fa
    0x525: v525(0x1216) = CONST 
    0x52f: CALLPRIVATE v525(0x1216), v50a, v4eb(0x3c19f)

    Begin block 0x3c19f
    prev=[0x4ea], succ=[]
    =================================
    0x3c1a0: STOP 

}

function setName(string)() public {
    Begin block 0x530
    prev=[], succ=[0x537, 0x53b]
    =================================
    0x531: v531 = CALLVALUE 
    0x532: v532 = ISZERO v531
    0x533: v533(0x53b) = CONST 
    0x536: JUMPI v533(0x53b), v532

    Begin block 0x537
    prev=[0x530], succ=[]
    =================================
    0x537: v537(0x0) = CONST 
    0x53a: REVERT v537(0x0), v537(0x0)

    Begin block 0x53b
    prev=[0x530], succ=[0x3c1c0]
    =================================
    0x53c: v53c(0x3c1c0) = CONST 
    0x53f: v53f(0x4) = CONST 
    0x541: v541(0x24) = CONST 
    0x544: v544 = CALLDATALOAD v53f(0x4)
    0x547: v547 = ADD v544, v541(0x24)
    0x54a: v54a = ADD v53f(0x4), v544
    0x54b: v54b = CALLDATALOAD v54a
    0x54d: v54d(0x20) = CONST 
    0x54f: v54f(0x1f) = CONST 
    0x552: v552 = ADD v54b, v54f(0x1f)
    0x555: v555 = DIV v552, v54d(0x20)
    0x557: v557 = MUL v54d(0x20), v555
    0x558: v558 = ADD v557, v54d(0x20)
    0x559: v559(0x40) = CONST 
    0x55b: v55b = MLOAD v559(0x40)
    0x55e: v55e = ADD v55b, v558
    0x55f: v55f(0x40) = CONST 
    0x561: MSTORE v55f(0x40), v55e
    0x564: MSTORE v55b, v54b
    0x568: v568(0x20) = CONST 
    0x56b: v56b = ADD v55b, v568(0x20)
    0x571: CALLDATACOPY v56b, v547, v54b
    0x576: v576(0x1244) = CONST 
    0x580: CALLPRIVATE v576(0x1244), v55b, v53c(0x3c1c0)

    Begin block 0x3c1c0
    prev=[0x53b], succ=[]
    =================================
    0x3c1c1: STOP 

}

function allowance(address,address)() public {
    Begin block 0x581
    prev=[], succ=[0x588, 0x58c]
    =================================
    0x582: v582 = CALLVALUE 
    0x583: v583 = ISZERO v582
    0x584: v584(0x58c) = CONST 
    0x587: JUMPI v584(0x58c), v583

    Begin block 0x588
    prev=[0x581], succ=[]
    =================================
    0x588: v588(0x0) = CONST 
    0x58b: REVERT v588(0x0), v588(0x0)

    Begin block 0x58c
    prev=[0x581], succ=[0x1272]
    =================================
    0x58d: v58d(0x3c1e1) = CONST 
    0x590: v590(0x1) = CONST 
    0x592: v592(0xa0) = CONST 
    0x594: v594(0x2) = CONST 
    0x596: v596(0x10000000000000000000000000000000000000000) = EXP v594(0x2), v592(0xa0)
    0x597: v597(0xffffffffffffffffffffffffffffffffffffffff) = SUB v596(0x10000000000000000000000000000000000000000), v590(0x1)
    0x598: v598(0x4) = CONST 
    0x59a: v59a = CALLDATALOAD v598(0x4)
    0x59c: v59c = AND v597(0xffffffffffffffffffffffffffffffffffffffff), v59a
    0x59e: v59e(0x24) = CONST 
    0x5a0: v5a0 = CALLDATALOAD v59e(0x24)
    0x5a1: v5a1 = AND v5a0, v597(0xffffffffffffffffffffffffffffffffffffffff)
    0x5a2: v5a2(0x1272) = CONST 
    0x5a5: JUMP v5a2(0x1272)

    Begin block 0x1272
    prev=[0x58c], succ=[0x3c1e1]
    =================================
    0x1273: v1273(0x4) = CONST 
    0x1275: v1275(0x20) = CONST 
    0x1279: MSTORE v1275(0x20), v1273(0x4)
    0x127a: v127a(0x0) = CONST 
    0x127e: MSTORE v127a(0x0), v59c
    0x127f: v127f(0x40) = CONST 
    0x1283: v1283 = SHA3 v127a(0x0), v127f(0x40)
    0x1286: MSTORE v1275(0x20), v1283
    0x1289: MSTORE v127a(0x0), v5a1
    0x128b: v128b = SHA3 v127a(0x0), v127f(0x40)
    0x128c: v128c = SLOAD v128b
    0x128e: JUMP v58d(0x3c1e1)

    Begin block 0x3c1e1
    prev=[0x1272], succ=[]
    =================================
    0x3c1e2: v3c1e2(0x40) = CONST 
    0x3c1e4: v3c1e4 = MLOAD v3c1e2(0x40)
    0x3c1e7: MSTORE v3c1e4, v128c
    0x3c1e8: v3c1e8(0x20) = CONST 
    0x3c1ea: v3c1ea = ADD v3c1e8(0x20), v3c1e4
    0x3c1eb: v3c1eb(0x40) = CONST 
    0x3c1ed: v3c1ed = MLOAD v3c1eb(0x40)
    0x3c1f0: v3c1f0 = SUB v3c1ea, v3c1ed
    0x3c1f2: RETURN v3c1ed, v3c1f0

}

function transferOwnership(address)() public {
    Begin block 0x5a6
    prev=[], succ=[0x5ad, 0x5b1]
    =================================
    0x5a7: v5a7 = CALLVALUE 
    0x5a8: v5a8 = ISZERO v5a7
    0x5a9: v5a9(0x5b1) = CONST 
    0x5ac: JUMPI v5a9(0x5b1), v5a8

    Begin block 0x5ad
    prev=[0x5a6], succ=[]
    =================================
    0x5ad: v5ad(0x0) = CONST 
    0x5b0: REVERT v5ad(0x0), v5ad(0x0)

    Begin block 0x5b1
    prev=[0x5a6], succ=[0x128f]
    =================================
    0x5b2: v5b2(0x3c212) = CONST 
    0x5b5: v5b5(0x1) = CONST 
    0x5b7: v5b7(0xa0) = CONST 
    0x5b9: v5b9(0x2) = CONST 
    0x5bb: v5bb(0x10000000000000000000000000000000000000000) = EXP v5b9(0x2), v5b7(0xa0)
    0x5bc: v5bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5bb(0x10000000000000000000000000000000000000000), v5b5(0x1)
    0x5bd: v5bd(0x4) = CONST 
    0x5bf: v5bf = CALLDATALOAD v5bd(0x4)
    0x5c0: v5c0 = AND v5bf, v5bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x5c1: v5c1(0x128f) = CONST 
    0x5c4: JUMP v5c1(0x128f)

    Begin block 0x128f
    prev=[0x5b1], succ=[0x12a6, 0x12aa]
    =================================
    0x1290: v1290(0x6) = CONST 
    0x1292: v1292 = SLOAD v1290(0x6)
    0x1293: v1293 = CALLER 
    0x1294: v1294(0x1) = CONST 
    0x1296: v1296(0xa0) = CONST 
    0x1298: v1298(0x2) = CONST 
    0x129a: v129a(0x10000000000000000000000000000000000000000) = EXP v1298(0x2), v1296(0xa0)
    0x129b: v129b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v129a(0x10000000000000000000000000000000000000000), v1294(0x1)
    0x129e: v129e = AND v129b(0xffffffffffffffffffffffffffffffffffffffff), v1293
    0x12a0: v12a0 = AND v1292, v129b(0xffffffffffffffffffffffffffffffffffffffff)
    0x12a1: v12a1 = EQ v12a0, v129e
    0x12a2: v12a2(0x12aa) = CONST 
    0x12a5: JUMPI v12a2(0x12aa), v12a1

    Begin block 0x12a6
    prev=[0x128f], succ=[]
    =================================
    0x12a6: v12a6(0x0) = CONST 
    0x12a9: REVERT v12a6(0x0), v12a6(0x0)

    Begin block 0x12aa
    prev=[0x128f], succ=[0x12bb, 0x12bf]
    =================================
    0x12ab: v12ab(0x1) = CONST 
    0x12ad: v12ad(0xa0) = CONST 
    0x12af: v12af(0x2) = CONST 
    0x12b1: v12b1(0x10000000000000000000000000000000000000000) = EXP v12af(0x2), v12ad(0xa0)
    0x12b2: v12b2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12b1(0x10000000000000000000000000000000000000000), v12ab(0x1)
    0x12b4: v12b4 = AND v5c0, v12b2(0xffffffffffffffffffffffffffffffffffffffff)
    0x12b5: v12b5 = ISZERO v12b4
    0x12b6: v12b6 = ISZERO v12b5
    0x12b7: v12b7(0x12bf) = CONST 
    0x12ba: JUMPI v12b7(0x12bf), v12b6

    Begin block 0x12bb
    prev=[0x12aa], succ=[]
    =================================
    0x12bb: v12bb(0x0) = CONST 
    0x12be: REVERT v12bb(0x0), v12bb(0x0)

    Begin block 0x12bf
    prev=[0x12aa], succ=[0x3c212]
    =================================
    0x12c0: v12c0(0x6) = CONST 
    0x12c3: v12c3 = SLOAD v12c0(0x6)
    0x12c4: v12c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d9: v12d9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v12c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x12da: v12da = AND v12d9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v12c3
    0x12db: v12db(0x1) = CONST 
    0x12dd: v12dd(0xa0) = CONST 
    0x12df: v12df(0x2) = CONST 
    0x12e1: v12e1(0x10000000000000000000000000000000000000000) = EXP v12df(0x2), v12dd(0xa0)
    0x12e2: v12e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12e1(0x10000000000000000000000000000000000000000), v12db(0x1)
    0x12e6: v12e6 = AND v12e2(0xffffffffffffffffffffffffffffffffffffffff), v5c0
    0x12ea: v12ea = OR v12e6, v12da
    0x12ec: SSTORE v12c0(0x6), v12ea
    0x12ed: JUMP v5b2(0x3c212)

    Begin block 0x3c212
    prev=[0x12bf], succ=[]
    =================================
    0x3c213: STOP 

}

function admin()() public {
    Begin block 0x5c5
    prev=[], succ=[0x5cc, 0x5d0]
    =================================
    0x5c6: v5c6 = CALLVALUE 
    0x5c7: v5c7 = ISZERO v5c6
    0x5c8: v5c8(0x5d0) = CONST 
    0x5cb: JUMPI v5c8(0x5d0), v5c7

    Begin block 0x5cc
    prev=[0x5c5], succ=[]
    =================================
    0x5cc: v5cc(0x0) = CONST 
    0x5cf: REVERT v5cc(0x0), v5cc(0x0)

    Begin block 0x5d0
    prev=[0x5c5], succ=[0x12ee]
    =================================
    0x5d1: v5d1(0x3c233) = CONST 
    0x5d4: v5d4(0x12ee) = CONST 
    0x5d7: JUMP v5d4(0x12ee)

    Begin block 0x12ee
    prev=[0x5d0], succ=[0x3c233]
    =================================
    0x12ef: v12ef(0x7) = CONST 
    0x12f1: v12f1 = SLOAD v12ef(0x7)
    0x12f2: v12f2(0x1) = CONST 
    0x12f4: v12f4(0xa0) = CONST 
    0x12f6: v12f6(0x2) = CONST 
    0x12f8: v12f8(0x10000000000000000000000000000000000000000) = EXP v12f6(0x2), v12f4(0xa0)
    0x12f9: v12f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12f8(0x10000000000000000000000000000000000000000), v12f2(0x1)
    0x12fa: v12fa = AND v12f9(0xffffffffffffffffffffffffffffffffffffffff), v12f1
    0x12fc: JUMP v5d1(0x3c233)

    Begin block 0x3c233
    prev=[0x12ee], succ=[]
    =================================
    0x3c234: v3c234(0x40) = CONST 
    0x3c236: v3c236 = MLOAD v3c234(0x40)
    0x3c237: v3c237(0x1) = CONST 
    0x3c239: v3c239(0xa0) = CONST 
    0x3c23b: v3c23b(0x2) = CONST 
    0x3c23d: v3c23d(0x10000000000000000000000000000000000000000) = EXP v3c23b(0x2), v3c239(0xa0)
    0x3c23e: v3c23e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c23d(0x10000000000000000000000000000000000000000), v3c237(0x1)
    0x3c241: v3c241 = AND v12fa, v3c23e(0xffffffffffffffffffffffffffffffffffffffff)
    0x3c243: MSTORE v3c236, v3c241
    0x3c244: v3c244(0x20) = CONST 
    0x3c246: v3c246 = ADD v3c244(0x20), v3c236
    0x3c247: v3c247(0x40) = CONST 
    0x3c249: v3c249 = MLOAD v3c247(0x40)
    0x3c24c: v3c24c = SUB v3c246, v3c249
    0x3c24e: RETURN v3c249, v3c24c

}

function 0x5d8(v5d8arg0) private {
    Begin block 0x5d8
    prev=[], succ=[0x628, 0x3c26e]
    =================================
    0x5d9: v5d9(0x0) = CONST 
    0x5dc: v5dc = SLOAD v5d9(0x0)
    0x5dd: v5dd(0x1) = CONST 
    0x5e0: v5e0(0x1) = CONST 
    0x5e2: v5e2 = AND v5e0(0x1), v5dc
    0x5e3: v5e3 = ISZERO v5e2
    0x5e4: v5e4(0x100) = CONST 
    0x5e7: v5e7 = MUL v5e4(0x100), v5e3
    0x5e8: v5e8 = SUB v5e7, v5dd(0x1)
    0x5e9: v5e9 = AND v5e8, v5dc
    0x5ea: v5ea(0x2) = CONST 
    0x5ed: v5ed = DIV v5e9, v5ea(0x2)
    0x5ef: v5ef(0x1f) = CONST 
    0x5f1: v5f1 = ADD v5ef(0x1f), v5ed
    0x5f2: v5f2(0x20) = CONST 
    0x5f6: v5f6 = DIV v5f1, v5f2(0x20)
    0x5f7: v5f7 = MUL v5f6, v5f2(0x20)
    0x5f8: v5f8(0x20) = CONST 
    0x5fa: v5fa = ADD v5f8(0x20), v5f7
    0x5fb: v5fb(0x40) = CONST 
    0x5fd: v5fd = MLOAD v5fb(0x40)
    0x600: v600 = ADD v5fd, v5fa
    0x601: v601(0x40) = CONST 
    0x603: MSTORE v601(0x40), v600
    0x60a: MSTORE v5fd, v5ed
    0x60b: v60b(0x20) = CONST 
    0x60d: v60d = ADD v60b(0x20), v5fd
    0x610: v610 = SLOAD v5d9(0x0)
    0x611: v611(0x1) = CONST 
    0x614: v614(0x1) = CONST 
    0x616: v616 = AND v614(0x1), v610
    0x617: v617 = ISZERO v616
    0x618: v618(0x100) = CONST 
    0x61b: v61b = MUL v618(0x100), v617
    0x61c: v61c = SUB v61b, v611(0x1)
    0x61d: v61d = AND v61c, v610
    0x61e: v61e(0x2) = CONST 
    0x621: v621 = DIV v61d, v61e(0x2)
    0x623: v623 = ISZERO v621
    0x624: v624(0x3c26e) = CONST 
    0x627: JUMPI v624(0x3c26e), v623

    Begin block 0x628
    prev=[0x5d8], succ=[0x630, 0x6430x5d8]
    =================================
    0x629: v629(0x1f) = CONST 
    0x62b: v62b = LT v629(0x1f), v621
    0x62c: v62c(0x643) = CONST 
    0x62f: JUMPI v62c(0x643), v62b

    Begin block 0x630
    prev=[0x628], succ=[0x3c295]
    =================================
    0x630: v630(0x100) = CONST 
    0x635: v635 = SLOAD v5d9(0x0)
    0x636: v636 = DIV v635, v630(0x100)
    0x637: v637 = MUL v636, v630(0x100)
    0x639: MSTORE v60d, v637
    0x63b: v63b(0x20) = CONST 
    0x63d: v63d = ADD v63b(0x20), v60d
    0x63f: v63f(0x3c295) = CONST 
    0x642: JUMP v63f(0x3c295)

    Begin block 0x3c295
    prev=[0x630], succ=[]
    =================================
    0x3c29c: RETURNPRIVATE v5d8arg0, v5fd, v5d8arg0

    Begin block 0x6430x5d8
    prev=[0x628], succ=[0x6510x5d8]
    =================================
    0x6450x5d8: v5d8645 = ADD v60d, v621
    0x6480x5d8: v5d8648(0x0) = CONST 
    0x64a0x5d8: MSTORE v5d8648(0x0), v5d9(0x0)
    0x64b0x5d8: v5d864b(0x20) = CONST 
    0x64d0x5d8: v5d864d(0x0) = CONST 
    0x64f0x5d8: v5d864f = SHA3 v5d864d(0x0), v5d864b(0x20)
    0x4b220x5d8: v5d84b22(0x651) = CONST 
    0x4b420x5d8: JUMP v5d84b22(0x651)

    Begin block 0x6510x5d8
    prev=[0x6510x5d8, 0x6430x5d8], succ=[0x6510x5d8, 0x6650x5d8]
    =================================
    0x6510x5d8_0x0: v6515d8_0 = PHI v60d, v5d865d
    0x6510x5d8_0x1: v6515d8_1 = PHI v5d8659, v5d864f
    0x6530x5d8: v5d8653 = SLOAD v6515d8_1
    0x6550x5d8: MSTORE v6515d8_0, v5d8653
    0x6570x5d8: v5d8657(0x1) = CONST 
    0x6590x5d8: v5d8659 = ADD v5d8657(0x1), v6515d8_1
    0x65b0x5d8: v5d865b(0x20) = CONST 
    0x65d0x5d8: v5d865d = ADD v5d865b(0x20), v6515d8_0
    0x6600x5d8: v5d8660 = GT v5d8645, v5d865d
    0x6610x5d8: v5d8661(0x651) = CONST 
    0x6640x5d8: JUMPI v5d8661(0x651), v5d8660

    Begin block 0x6650x5d8
    prev=[0x6510x5d8], succ=[0x3c4450x5d8]
    =================================
    0x6670x5d8: v5d8667 = SUB v5d865d, v5d8645
    0x6680x5d8: v5d8668(0x1f) = CONST 
    0x66a0x5d8: v5d866a = AND v5d8668(0x1f), v5d8667
    0x66c0x5d8: v5d866c = ADD v5d8645, v5d866a
    0x55220x5d8: v5d85522(0x3c445) = CONST 
    0x55420x5d8: JUMP v5d85522(0x3c445)

    Begin block 0x3c4450x5d8
    prev=[0x6650x5d8], succ=[]
    =================================
    0x3c44c0x5d8: RETURNPRIVATE v5d8arg0, v5fd, v5d8arg0

    Begin block 0x3c26e
    prev=[0x5d8], succ=[]
    =================================
    0x3c275: RETURNPRIVATE v5d8arg0, v5fd, v5d8arg0

}

function 0xcbe(vcbearg0) private {
    Begin block 0xcbe
    prev=[], succ=[0x158a]
    =================================
    0xcbf: vcbf(0xcc6) = CONST 
    0xcc2: vcc2(0x158a) = CONST 
    0xcc5: JUMP vcc2(0x158a)

    Begin block 0x158a
    prev=[0xcbe], succ=[0xcc6]
    =================================
    0x158b: v158b(0x20) = CONST 
    0x158d: v158d(0x40) = CONST 
    0x158f: v158f = MLOAD v158d(0x40)
    0x1592: v1592 = ADD v158f, v158b(0x20)
    0x1593: v1593(0x40) = CONST 
    0x1595: MSTORE v1593(0x40), v1592
    0x1596: v1596(0x0) = CONST 
    0x1599: MSTORE v158f, v1596(0x0)
    0x159b: JUMP vcbf(0xcc6)

    Begin block 0xcc6
    prev=[0x158a], succ=[0xcde, 0xcf1]
    =================================
    0xcc7: vcc7(0x6) = CONST 
    0xcc9: vcc9 = SLOAD vcc7(0x6)
    0xcca: vcca = CALLER 
    0xccb: vccb(0x1) = CONST 
    0xccd: vccd(0xa0) = CONST 
    0xccf: vccf(0x2) = CONST 
    0xcd1: vcd1(0x10000000000000000000000000000000000000000) = EXP vccf(0x2), vccd(0xa0)
    0xcd2: vcd2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcd1(0x10000000000000000000000000000000000000000), vccb(0x1)
    0xcd5: vcd5 = AND vcd2(0xffffffffffffffffffffffffffffffffffffffff), vcca
    0xcd7: vcd7 = AND vcc9, vcd2(0xffffffffffffffffffffffffffffffffffffffff)
    0xcd8: vcd8 = EQ vcd7, vcd5
    0xcda: vcda(0xcf1) = CONST 
    0xcdd: JUMPI vcda(0xcf1), vcd8

    Begin block 0xcde
    prev=[0xcc6], succ=[0xcf1]
    =================================
    0xcdf: vcdf(0x7) = CONST 
    0xce1: vce1 = SLOAD vcdf(0x7)
    0xce2: vce2 = CALLER 
    0xce3: vce3(0x1) = CONST 
    0xce5: vce5(0xa0) = CONST 
    0xce7: vce7(0x2) = CONST 
    0xce9: vce9(0x10000000000000000000000000000000000000000) = EXP vce7(0x2), vce5(0xa0)
    0xcea: vcea(0xffffffffffffffffffffffffffffffffffffffff) = SUB vce9(0x10000000000000000000000000000000000000000), vce3(0x1)
    0xced: vced = AND vcea(0xffffffffffffffffffffffffffffffffffffffff), vce2
    0xcef: vcef = AND vce1, vcea(0xffffffffffffffffffffffffffffffffffffffff)
    0xcf0: vcf0 = EQ vcef, vced
    0xe122: ve122(0xcf1) = CONST 
    0xe142: JUMP ve122(0xcf1)

    Begin block 0xcf1
    prev=[0xcc6, 0xcde], succ=[0xcf8, 0xcfc]
    =================================
    0xcf1_0x0: vcf1_0 = PHI vcd8, vcf0
    0xcf2: vcf2 = ISZERO vcf1_0
    0xcf3: vcf3 = ISZERO vcf2
    0xcf4: vcf4(0xcfc) = CONST 
    0xcf7: JUMPI vcf4(0xcfc), vcf3

    Begin block 0xcf8
    prev=[0xcf1], succ=[]
    =================================
    0xcf8: vcf8(0x0) = CONST 
    0xcfb: REVERT vcf8(0x0), vcf8(0x0)

    Begin block 0xcfc
    prev=[0xcf1], succ=[0xd24, 0xd52]
    =================================
    0xcfd: vcfd(0xc) = CONST 
    0xd00: vd00 = SLOAD vcfd(0xc)
    0xd02: vd02(0x20) = CONST 
    0xd04: vd04 = MUL vd02(0x20), vd00
    0xd05: vd05(0x20) = CONST 
    0xd07: vd07 = ADD vd05(0x20), vd04
    0xd08: vd08(0x40) = CONST 
    0xd0a: vd0a = MLOAD vd08(0x40)
    0xd0d: vd0d = ADD vd0a, vd07
    0xd0e: vd0e(0x40) = CONST 
    0xd10: MSTORE vd0e(0x40), vd0d
    0xd17: MSTORE vd0a, vd00
    0xd18: vd18(0x20) = CONST 
    0xd1a: vd1a = ADD vd18(0x20), vd0a
    0xd1d: vd1d = SLOAD vcfd(0xc)
    0xd1f: vd1f = ISZERO vd1d
    0xd20: vd20(0xd52) = CONST 
    0xd23: JUMPI vd20(0xd52), vd1f

    Begin block 0xd24
    prev=[0xcfc], succ=[0xd34]
    =================================
    0xd24: vd24(0x20) = CONST 
    0xd26: vd26 = MUL vd24(0x20), vd1d
    0xd28: vd28 = ADD vd1a, vd26
    0xd2b: vd2b(0x0) = CONST 
    0xd2d: MSTORE vd2b(0x0), vcfd(0xc)
    0xd2e: vd2e(0x20) = CONST 
    0xd30: vd30(0x0) = CONST 
    0xd32: vd32 = SHA3 vd30(0x0), vd2e(0x20)
    0xeb22: veb22(0xd34) = CONST 
    0xeb42: JUMP veb22(0xd34)

    Begin block 0xd34
    prev=[0xd24, 0xd34], succ=[0xd34, 0xd52]
    =================================
    0xd34_0x0: vd34_0 = PHI vd1a, vd4a
    0xd34_0x1: vd34_1 = PHI vd32, vd46
    0xd36: vd36 = SLOAD vd34_1
    0xd37: vd37(0x1) = CONST 
    0xd39: vd39(0xa0) = CONST 
    0xd3b: vd3b(0x2) = CONST 
    0xd3d: vd3d(0x10000000000000000000000000000000000000000) = EXP vd3b(0x2), vd39(0xa0)
    0xd3e: vd3e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd3d(0x10000000000000000000000000000000000000000), vd37(0x1)
    0xd3f: vd3f = AND vd3e(0xffffffffffffffffffffffffffffffffffffffff), vd36
    0xd41: MSTORE vd34_0, vd3f
    0xd42: vd42(0x1) = CONST 
    0xd46: vd46 = ADD vd34_1, vd42(0x1)
    0xd48: vd48(0x20) = CONST 
    0xd4a: vd4a = ADD vd48(0x20), vd34_0
    0xd4d: vd4d = GT vd28, vd4a
    0xd4e: vd4e(0xd34) = CONST 
    0xd51: JUMPI vd4e(0xd34), vd4d

    Begin block 0xd52
    prev=[0xcfc, 0xd34], succ=[0x3c46c]
    =================================
    0xf522: vf522(0x3c46c) = CONST 
    0xf542: JUMP vf522(0x3c46c)

    Begin block 0x3c46c
    prev=[0xd52], succ=[]
    =================================
    0x3c46e: RETURNPRIVATE vcbearg0, vd0a

}

