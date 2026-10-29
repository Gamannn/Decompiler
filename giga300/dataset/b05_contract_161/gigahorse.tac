// ---- Gigahorse recovered facts ----
// Contract: b05_contract_161
// Public functions (32):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   buyTokens(address)  [0xec8ac4d8]
//   cap()  [0x355274ea]
//   changeCap(uint256)  [0x800edb9d]
//   changePrice(uint256)  [0xa2b40d19]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   destroy()  [0x83197ef0]
//   destroyAndSend(address)  [0xf5074f41]
//   endTime()  [0x3197cbb6]
//   fallback()  [0x00000000]
//   hasEnded()  [0xecb70fb7]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   mint(address,uint256)  [0x40c10f19]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   pause()  [0x8456cb59]
//   paused()  [0x5c975abb]
//   price()  [0xa035b1fe]
//   reclaimToken(address)  [0x17ffc320]
//   startTime()  [0x78e97925]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   unpause()  [0x3f4ba83a]
//   weiRaised()  [0x4042b66f]
//   withdrawToAdress(address,uint256)  [0x4f73f1f8]
//   withdrawToOwner(uint256)  [0x6a5bbc1d]
// Storage (14 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x3, bytes 1-20, width 20 bytes (address-sized)   [stor0x3_1_20]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xa_0_0]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
// Access-guarded functions (11):
//   approve(address,uint256) guarded by 0x5
//   changeCap(uint256) guarded by stor0x3_1_20 [owner/access-guarded]
//   changePrice(uint256) guarded by stor0x3_1_20 [owner/access-guarded]
//   decreaseApproval(address,uint256) guarded by 0x5
//   destroy() guarded by stor0x3_1_20 [owner/access-guarded]
//   destroyAndSend(address) guarded by stor0x3_1_20 [owner/access-guarded]
//   mint(address,uint256) guarded by stor0x3_1_20 [owner/access-guarded]
//   pause() guarded by stor0x3_1_20 [owner/access-guarded]
//   reclaimToken(address) guarded by stor0x3_1_20 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x3_1_20 [owner/access-guarded]
//   unpause() guarded by stor0x3_1_20 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x47494]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x33494: v33494(0x47494) = CONST 
    0x334b4: JUMPI v33494(0x47494), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x47e94]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x33e94: v33e94(0x47e94) = CONST 
    0x33eb4: JUMPI v33e94(0x47e94), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x48894]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x34894: v34894(0x48894) = CONST 
    0x348b4: JUMPI v34894(0x48894), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x49294]
    =================================
    0x4d: v4d(0x17ffc320) = CONST 
    0x52: v52 = EQ v4d(0x17ffc320), v35
    0x35294: v35294(0x49294) = CONST 
    0x352b4: JUMPI v35294(0x49294), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x49c94]
    =================================
    0x58: v58(0x18160ddd) = CONST 
    0x5d: v5d = EQ v58(0x18160ddd), v35
    0x35c94: v35c94(0x49c94) = CONST 
    0x35cb4: JUMPI v35c94(0x49c94), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x4a694]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x36694: v36694(0x4a694) = CONST 
    0x366b4: JUMPI v36694(0x4a694), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x4b094]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x37094: v37094(0x4b094) = CONST 
    0x370b4: JUMPI v37094(0x4b094), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x4ba94]
    =================================
    0x79: v79(0x3197cbb6) = CONST 
    0x7e: v7e = EQ v79(0x3197cbb6), v35
    0x37a94: v37a94(0x4ba94) = CONST 
    0x37ab4: JUMPI v37a94(0x4ba94), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x4c494]
    =================================
    0x84: v84(0x355274ea) = CONST 
    0x89: v89 = EQ v84(0x355274ea), v35
    0x38494: v38494(0x4c494) = CONST 
    0x384b4: JUMPI v38494(0x4c494), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x4ce94]
    =================================
    0x8f: v8f(0x3f4ba83a) = CONST 
    0x94: v94 = EQ v8f(0x3f4ba83a), v35
    0x38e94: v38e94(0x4ce94) = CONST 
    0x38eb4: JUMPI v38e94(0x4ce94), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x4d894]
    =================================
    0x9a: v9a(0x4042b66f) = CONST 
    0x9f: v9f = EQ v9a(0x4042b66f), v35
    0x39894: v39894(0x4d894) = CONST 
    0x398b4: JUMPI v39894(0x4d894), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x4e294]
    =================================
    0xa5: va5(0x40c10f19) = CONST 
    0xaa: vaa = EQ va5(0x40c10f19), v35
    0x3a294: v3a294(0x4e294) = CONST 
    0x3a2b4: JUMPI v3a294(0x4e294), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x4ec94]
    =================================
    0xb0: vb0(0x4f73f1f8) = CONST 
    0xb5: vb5 = EQ vb0(0x4f73f1f8), v35
    0x3ac94: v3ac94(0x4ec94) = CONST 
    0x3acb4: JUMPI v3ac94(0x4ec94), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x4f694]
    =================================
    0xbb: vbb(0x5c975abb) = CONST 
    0xc0: vc0 = EQ vbb(0x5c975abb), v35
    0x3b694: v3b694(0x4f694) = CONST 
    0x3b6b4: JUMPI v3b694(0x4f694), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x50094]
    =================================
    0xc6: vc6(0x66188463) = CONST 
    0xcb: vcb = EQ vc6(0x66188463), v35
    0x3c094: v3c094(0x50094) = CONST 
    0x3c0b4: JUMPI v3c094(0x50094), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x50a94]
    =================================
    0xd1: vd1(0x6a5bbc1d) = CONST 
    0xd6: vd6 = EQ vd1(0x6a5bbc1d), v35
    0x3ca94: v3ca94(0x50a94) = CONST 
    0x3cab4: JUMPI v3ca94(0x50a94), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x51494]
    =================================
    0xdc: vdc(0x70a08231) = CONST 
    0xe1: ve1 = EQ vdc(0x70a08231), v35
    0x3d494: v3d494(0x51494) = CONST 
    0x3d4b4: JUMPI v3d494(0x51494), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x51e94]
    =================================
    0xe7: ve7(0x78e97925) = CONST 
    0xec: vec = EQ ve7(0x78e97925), v35
    0x3de94: v3de94(0x51e94) = CONST 
    0x3deb4: JUMPI v3de94(0x51e94), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x52894]
    =================================
    0xf2: vf2(0x800edb9d) = CONST 
    0xf7: vf7 = EQ vf2(0x800edb9d), v35
    0x3e894: v3e894(0x52894) = CONST 
    0x3e8b4: JUMPI v3e894(0x52894), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x53294]
    =================================
    0xfd: vfd(0x83197ef0) = CONST 
    0x102: v102 = EQ vfd(0x83197ef0), v35
    0x3f294: v3f294(0x53294) = CONST 
    0x3f2b4: JUMPI v3f294(0x53294), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x53c94]
    =================================
    0x108: v108(0x8456cb59) = CONST 
    0x10d: v10d = EQ v108(0x8456cb59), v35
    0x3fc94: v3fc94(0x53c94) = CONST 
    0x3fcb4: JUMPI v3fc94(0x53c94), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x54694]
    =================================
    0x113: v113(0x8da5cb5b) = CONST 
    0x118: v118 = EQ v113(0x8da5cb5b), v35
    0x40694: v40694(0x54694) = CONST 
    0x406b4: JUMPI v40694(0x54694), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x55094]
    =================================
    0x11e: v11e(0x95d89b41) = CONST 
    0x123: v123 = EQ v11e(0x95d89b41), v35
    0x41094: v41094(0x55094) = CONST 
    0x410b4: JUMPI v41094(0x55094), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x55a94]
    =================================
    0x129: v129(0xa035b1fe) = CONST 
    0x12e: v12e = EQ v129(0xa035b1fe), v35
    0x41a94: v41a94(0x55a94) = CONST 
    0x41ab4: JUMPI v41a94(0x55a94), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x56494]
    =================================
    0x134: v134(0xa2b40d19) = CONST 
    0x139: v139 = EQ v134(0xa2b40d19), v35
    0x42494: v42494(0x56494) = CONST 
    0x424b4: JUMPI v42494(0x56494), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x56e94]
    =================================
    0x13f: v13f(0xa9059cbb) = CONST 
    0x144: v144 = EQ v13f(0xa9059cbb), v35
    0x42e94: v42e94(0x56e94) = CONST 
    0x42eb4: JUMPI v42e94(0x56e94), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x57894]
    =================================
    0x14a: v14a(0xd73dd623) = CONST 
    0x14f: v14f = EQ v14a(0xd73dd623), v35
    0x43894: v43894(0x57894) = CONST 
    0x438b4: JUMPI v43894(0x57894), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x15f, 0x58294]
    =================================
    0x155: v155(0xdd62ed3e) = CONST 
    0x15a: v15a = EQ v155(0xdd62ed3e), v35
    0x44294: v44294(0x58294) = CONST 
    0x442b4: JUMPI v44294(0x58294), v15a

    Begin block 0x15f
    prev=[0x154], succ=[0x16a, 0x58c94]
    =================================
    0x160: v160(0xec8ac4d8) = CONST 
    0x165: v165 = EQ v160(0xec8ac4d8), v35
    0x44c94: v44c94(0x58c94) = CONST 
    0x44cb4: JUMPI v44c94(0x58c94), v165

    Begin block 0x16a
    prev=[0x15f], succ=[0x175, 0x59694]
    =================================
    0x16b: v16b(0xecb70fb7) = CONST 
    0x170: v170 = EQ v16b(0xecb70fb7), v35
    0x45694: v45694(0x59694) = CONST 
    0x456b4: JUMPI v45694(0x59694), v170

    Begin block 0x175
    prev=[0x16a], succ=[0x180, 0x5a094]
    =================================
    0x176: v176(0xf2fde38b) = CONST 
    0x17b: v17b = EQ v176(0xf2fde38b), v35
    0x46094: v46094(0x5a094) = CONST 
    0x460b4: JUMPI v46094(0x5a094), v17b

    Begin block 0x180
    prev=[0x175], succ=[0x47494, 0x5aa94]
    =================================
    0x181: v181(0xf5074f41) = CONST 
    0x186: v186 = EQ v181(0xf5074f41), v35
    0x46a94: v46a94(0x5aa94) = CONST 
    0x46ab4: JUMPI v46a94(0x5aa94), v186

    Begin block 0x47494
    prev=[0x0, 0x180], succ=[]
    =================================
    0x474b4: v474b4(0x18b) = CONST 
    0x474d4: CALLPRIVATE v474b4(0x18b)

    Begin block 0x5aa94
    prev=[0x180], succ=[]
    =================================
    0x5aab4: v5aab4(0x904) = CONST 
    0x5aad4: CALLPRIVATE v5aab4(0x904)

    Begin block 0x5a094
    prev=[0x175], succ=[]
    =================================
    0x5a0b4: v5a0b4(0x8cb) = CONST 
    0x5a0d4: CALLPRIVATE v5a0b4(0x8cb)

    Begin block 0x59694
    prev=[0x16a], succ=[]
    =================================
    0x596b4: v596b4(0x89e) = CONST 
    0x596d4: CALLPRIVATE v596b4(0x89e)

    Begin block 0x58c94
    prev=[0x15f], succ=[]
    =================================
    0x58cb4: v58cb4(0x870) = CONST 
    0x58cd4: CALLPRIVATE v58cb4(0x870)

    Begin block 0x58294
    prev=[0x154], succ=[]
    =================================
    0x582b4: v582b4(0x804) = CONST 
    0x582d4: CALLPRIVATE v582b4(0x804)

    Begin block 0x57894
    prev=[0x149], succ=[]
    =================================
    0x578b4: v578b4(0x7aa) = CONST 
    0x578d4: CALLPRIVATE v578b4(0x7aa)

    Begin block 0x56e94
    prev=[0x13e], succ=[]
    =================================
    0x56eb4: v56eb4(0x750) = CONST 
    0x56ed4: CALLPRIVATE v56eb4(0x750)

    Begin block 0x56494
    prev=[0x133], succ=[]
    =================================
    0x564b4: v564b4(0x72d) = CONST 
    0x564d4: CALLPRIVATE v564b4(0x72d)

    Begin block 0x55a94
    prev=[0x128], succ=[]
    =================================
    0x55ab4: v55ab4(0x704) = CONST 
    0x55ad4: CALLPRIVATE v55ab4(0x704)

    Begin block 0x55094
    prev=[0x11d], succ=[]
    =================================
    0x550b4: v550b4(0x676) = CONST 
    0x550d4: CALLPRIVATE v550b4(0x676)

    Begin block 0x54694
    prev=[0x112], succ=[]
    =================================
    0x546b4: v546b4(0x621) = CONST 
    0x546d4: CALLPRIVATE v546b4(0x621)

    Begin block 0x53c94
    prev=[0x107], succ=[]
    =================================
    0x53cb4: v53cb4(0x60c) = CONST 
    0x53cd4: CALLPRIVATE v53cb4(0x60c)

    Begin block 0x53294
    prev=[0xfc], succ=[]
    =================================
    0x532b4: v532b4(0x5f7) = CONST 
    0x532d4: CALLPRIVATE v532b4(0x5f7)

    Begin block 0x52894
    prev=[0xf1], succ=[]
    =================================
    0x528b4: v528b4(0x5d4) = CONST 
    0x528d4: CALLPRIVATE v528b4(0x5d4)

    Begin block 0x51e94
    prev=[0xe6], succ=[]
    =================================
    0x51eb4: v51eb4(0x5ab) = CONST 
    0x51ed4: CALLPRIVATE v51eb4(0x5ab)

    Begin block 0x51494
    prev=[0xdb], succ=[]
    =================================
    0x514b4: v514b4(0x55e) = CONST 
    0x514d4: CALLPRIVATE v514b4(0x55e)

    Begin block 0x50a94
    prev=[0xd0], succ=[]
    =================================
    0x50ab4: v50ab4(0x53b) = CONST 
    0x50ad4: CALLPRIVATE v50ab4(0x53b)

    Begin block 0x50094
    prev=[0xc5], succ=[]
    =================================
    0x500b4: v500b4(0x4e1) = CONST 
    0x500d4: CALLPRIVATE v500b4(0x4e1)

    Begin block 0x4f694
    prev=[0xba], succ=[]
    =================================
    0x4f6b4: v4f6b4(0x4b4) = CONST 
    0x4f6d4: CALLPRIVATE v4f6b4(0x4b4)

    Begin block 0x4ec94
    prev=[0xaf], succ=[]
    =================================
    0x4ecb4: v4ecb4(0x472) = CONST 
    0x4ecd4: CALLPRIVATE v4ecb4(0x472)

    Begin block 0x4e294
    prev=[0xa4], succ=[]
    =================================
    0x4e2b4: v4e2b4(0x418) = CONST 
    0x4e2d4: CALLPRIVATE v4e2b4(0x418)

    Begin block 0x4d894
    prev=[0x99], succ=[]
    =================================
    0x4d8b4: v4d8b4(0x3ef) = CONST 
    0x4d8d4: CALLPRIVATE v4d8b4(0x3ef)

    Begin block 0x4ce94
    prev=[0x8e], succ=[]
    =================================
    0x4ceb4: v4ceb4(0x3da) = CONST 
    0x4ced4: CALLPRIVATE v4ceb4(0x3da)

    Begin block 0x4c494
    prev=[0x83], succ=[]
    =================================
    0x4c4b4: v4c4b4(0x3b1) = CONST 
    0x4c4d4: CALLPRIVATE v4c4b4(0x3b1)

    Begin block 0x4ba94
    prev=[0x78], succ=[]
    =================================
    0x4bab4: v4bab4(0x388) = CONST 
    0x4bad4: CALLPRIVATE v4bab4(0x388)

    Begin block 0x4b094
    prev=[0x6d], succ=[]
    =================================
    0x4b0b4: v4b0b4(0x359) = CONST 
    0x4b0d4: CALLPRIVATE v4b0b4(0x359)

    Begin block 0x4a694
    prev=[0x62], succ=[]
    =================================
    0x4a6b4: v4a6b4(0x2e0) = CONST 
    0x4a6d4: CALLPRIVATE v4a6b4(0x2e0)

    Begin block 0x49c94
    prev=[0x57], succ=[]
    =================================
    0x49cb4: v49cb4(0x2b7) = CONST 
    0x49cd4: CALLPRIVATE v49cb4(0x2b7)

    Begin block 0x49294
    prev=[0x4c], succ=[]
    =================================
    0x492b4: v492b4(0x27e) = CONST 
    0x492d4: CALLPRIVATE v492b4(0x27e)

    Begin block 0x48894
    prev=[0x41], succ=[]
    =================================
    0x488b4: v488b4(0x224) = CONST 
    0x488d4: CALLPRIVATE v488b4(0x224)

    Begin block 0x47e94
    prev=[0xd], succ=[]
    =================================
    0x47eb4: v47eb4(0x196) = CONST 
    0x47ed4: CALLPRIVATE v47eb4(0x196)

}

function 0x15df(v15dfarg0, v15dfarg1, v15dfarg2) private {
    Begin block 0x15df
    prev=[], succ=[0x1637, 0x163b]
    =================================
    0x15e0: v15e0(0x3) = CONST 
    0x15e2: v15e2(0x1) = CONST 
    0x15e5: v15e5 = SLOAD v15e0(0x3)
    0x15e7: v15e7(0x100) = CONST 
    0x15ea: v15ea(0x100) = EXP v15e7(0x100), v15e2(0x1)
    0x15ec: v15ec = DIV v15e5, v15ea(0x100)
    0x15ed: v15ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1602: v1602 = AND v15ed(0xffffffffffffffffffffffffffffffffffffffff), v15ec
    0x1603: v1603(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1618: v1618 = AND v1603(0xffffffffffffffffffffffffffffffffffffffff), v1602
    0x1619: v1619 = CALLER 
    0x161a: v161a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162f: v162f = AND v161a(0xffffffffffffffffffffffffffffffffffffffff), v1619
    0x1630: v1630 = EQ v162f, v1618
    0x1631: v1631 = ISZERO v1630
    0x1632: v1632 = ISZERO v1631
    0x1633: v1633(0x163b) = CONST 
    0x1636: JUMPI v1633(0x163b), v1632

    Begin block 0x1637
    prev=[0x15df], succ=[]
    =================================
    0x1637: v1637(0x0) = CONST 
    0x163a: REVERT v1637(0x0), v1637(0x0)

    Begin block 0x163b
    prev=[0x15df], succ=[0x1673, 0x1677]
    =================================
    0x163c: v163c(0x0) = CONST 
    0x163e: v163e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1653: v1653(0x0) = AND v163e(0xffffffffffffffffffffffffffffffffffffffff), v163c(0x0)
    0x1655: v1655(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x166a: v166a = AND v1655(0xffffffffffffffffffffffffffffffffffffffff), v15dfarg1
    0x166b: v166b = EQ v166a, v1653(0x0)
    0x166c: v166c = ISZERO v166b
    0x166d: v166d = ISZERO v166c
    0x166e: v166e = ISZERO v166d
    0x166f: v166f(0x1677) = CONST 
    0x1672: JUMPI v166f(0x1677), v166e

    Begin block 0x1673
    prev=[0x163b], succ=[]
    =================================
    0x1673: v1673(0x0) = CONST 
    0x1676: REVERT v1673(0x0), v1673(0x0)

    Begin block 0x1677
    prev=[0x163b], succ=[0x1699, 0x169d]
    =================================
    0x1679: v1679 = ADDRESS 
    0x167a: v167a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x168f: v168f = AND v167a(0xffffffffffffffffffffffffffffffffffffffff), v1679
    0x1690: v1690 = BALANCE v168f
    0x1691: v1691 = LT v1690, v15dfarg0
    0x1692: v1692 = ISZERO v1691
    0x1693: v1693 = ISZERO v1692
    0x1694: v1694 = ISZERO v1693
    0x1695: v1695(0x169d) = CONST 
    0x1698: JUMPI v1695(0x169d), v1694

    Begin block 0x1699
    prev=[0x1677], succ=[]
    =================================
    0x1699: v1699(0x0) = CONST 
    0x169c: REVERT v1699(0x0), v1699(0x0)

    Begin block 0x169d
    prev=[0x1677], succ=[0x16d9, 0x16dd]
    =================================
    0x169f: v169f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16b4: v16b4 = AND v169f(0xffffffffffffffffffffffffffffffffffffffff), v15dfarg1
    0x16b5: v16b5(0x8fc) = CONST 
    0x16bb: v16bb = ISZERO v15dfarg0
    0x16bc: v16bc = MUL v16bb, v16b5(0x8fc)
    0x16be: v16be(0x40) = CONST 
    0x16c0: v16c0 = MLOAD v16be(0x40)
    0x16c1: v16c1(0x0) = CONST 
    0x16c3: v16c3(0x40) = CONST 
    0x16c5: v16c5 = MLOAD v16c3(0x40)
    0x16c8: v16c8 = SUB v16c0, v16c5
    0x16cd: v16cd = CALL v16bc, v16b4, v15dfarg0, v16c5, v16c8, v16c5, v16c1(0x0)
    0x16d3: v16d3 = ISZERO v16cd
    0x16d4: v16d4 = ISZERO v16d3
    0x16d5: v16d5(0x16dd) = CONST 
    0x16d8: JUMPI v16d5(0x16dd), v16d4

    Begin block 0x16d9
    prev=[0x169d], succ=[]
    =================================
    0x16d9: v16d9(0x0) = CONST 
    0x16dc: REVERT v16d9(0x0), v16d9(0x0)

    Begin block 0x16dd
    prev=[0x169d], succ=[]
    =================================
    0x16e0: RETURNPRIVATE v15dfarg2

}

function fallback()() public {
    Begin block 0x18b
    prev=[], succ=[0x194]
    =================================
    0x18c: v18c(0x194) = CONST 
    0x18f: v18f = CALLER 
    0x190: v190(0x93d) = CONST 
    0x193: CALLPRIVATE v190(0x93d), v18f, v18c(0x194)

    Begin block 0x194
    prev=[0x18b], succ=[]
    =================================
    0x195: STOP 

}

function name()() public {
    Begin block 0x196
    prev=[], succ=[0x19d, 0x1a1]
    =================================
    0x197: v197 = CALLVALUE 
    0x198: v198 = ISZERO v197
    0x199: v199(0x1a1) = CONST 
    0x19c: JUMPI v199(0x1a1), v198

    Begin block 0x19d
    prev=[0x196], succ=[]
    =================================
    0x19d: v19d(0x0) = CONST 
    0x1a0: REVERT v19d(0x0), v19d(0x0)

    Begin block 0x1a1
    prev=[0x196], succ=[0x1a9]
    =================================
    0x1a2: v1a2(0x1a9) = CONST 
    0x1a5: v1a5(0xbda) = CONST 
    0x1a8: v1a8_0, v1a8_1 = CALLPRIVATE v1a5(0xbda), v1a2(0x1a9)

    Begin block 0x1a9
    prev=[0x1a1], succ=[0x1ce]
    =================================
    0x1aa: v1aa(0x40) = CONST 
    0x1ac: v1ac = MLOAD v1aa(0x40)
    0x1af: v1af(0x20) = CONST 
    0x1b1: v1b1 = ADD v1af(0x20), v1ac
    0x1b4: v1b4 = SUB v1b1, v1ac
    0x1b6: MSTORE v1ac, v1b4
    0x1ba: v1ba = MLOAD v1a8_0
    0x1bc: MSTORE v1b1, v1ba
    0x1bd: v1bd(0x20) = CONST 
    0x1bf: v1bf = ADD v1bd(0x20), v1b1
    0x1c3: v1c3 = MLOAD v1a8_0
    0x1c5: v1c5(0x20) = CONST 
    0x1c7: v1c7 = ADD v1c5(0x20), v1a8_0
    0x1cc: v1cc(0x0) = CONST 
    0x4a3c: v4a3c(0x1ce) = CONST 
    0x4a5c: JUMP v4a3c(0x1ce)

    Begin block 0x1ce
    prev=[0x1a9, 0x1d7], succ=[0x1d7, 0x1e9]
    =================================
    0x1ce_0x0: v1ce_0 = PHI v1cc(0x0), v1e2
    0x1d1: v1d1 = LT v1ce_0, v1c3
    0x1d2: v1d2 = ISZERO v1d1
    0x1d3: v1d3(0x1e9) = CONST 
    0x1d6: JUMPI v1d3(0x1e9), v1d2

    Begin block 0x1d7
    prev=[0x1ce], succ=[0x1ce]
    =================================
    0x1d7_0x0: v1d7_0 = PHI v1cc(0x0), v1e2
    0x1d9: v1d9 = ADD v1c7, v1d7_0
    0x1da: v1da = MLOAD v1d9
    0x1dd: v1dd = ADD v1bf, v1d7_0
    0x1de: MSTORE v1dd, v1da
    0x1df: v1df(0x20) = CONST 
    0x1e2: v1e2 = ADD v1d7_0, v1df(0x20)
    0x1e5: v1e5(0x1ce) = CONST 
    0x1e8: JUMP v1e5(0x1ce)

    Begin block 0x1e9
    prev=[0x1ce], succ=[0x1fd, 0x216]
    =================================
    0x1f2: v1f2 = ADD v1c3, v1bf
    0x1f4: v1f4(0x1f) = CONST 
    0x1f6: v1f6 = AND v1f4(0x1f), v1c3
    0x1f8: v1f8 = ISZERO v1f6
    0x1f9: v1f9(0x216) = CONST 
    0x1fc: JUMPI v1f9(0x216), v1f8

    Begin block 0x1fd
    prev=[0x1e9], succ=[0x216]
    =================================
    0x1ff: v1ff = SUB v1f2, v1f6
    0x201: v201 = MLOAD v1ff
    0x202: v202(0x1) = CONST 
    0x205: v205(0x20) = CONST 
    0x207: v207 = SUB v205(0x20), v1f6
    0x208: v208(0x100) = CONST 
    0x20b: v20b = EXP v208(0x100), v207
    0x20c: v20c = SUB v20b, v202(0x1)
    0x20d: v20d = NOT v20c
    0x20e: v20e = AND v20d, v201
    0x210: MSTORE v1ff, v20e
    0x211: v211(0x20) = CONST 
    0x213: v213 = ADD v211(0x20), v1ff
    0x543c: v543c(0x216) = CONST 
    0x545c: JUMP v543c(0x216)

    Begin block 0x216
    prev=[0x1e9, 0x1fd], succ=[]
    =================================
    0x216_0x1: v216_1 = PHI v1f2, v213
    0x21c: v21c(0x40) = CONST 
    0x21e: v21e = MLOAD v21c(0x40)
    0x221: v221 = SUB v216_1, v21e
    0x223: RETURN v21e, v221

}

function 0x19a1(v19a1arg0, v19a1arg1) private {
    Begin block 0x19a1
    prev=[], succ=[0x19f9, 0x19fd]
    =================================
    0x19a2: v19a2(0x3) = CONST 
    0x19a4: v19a4(0x1) = CONST 
    0x19a7: v19a7 = SLOAD v19a2(0x3)
    0x19a9: v19a9(0x100) = CONST 
    0x19ac: v19ac(0x100) = EXP v19a9(0x100), v19a4(0x1)
    0x19ae: v19ae = DIV v19a7, v19ac(0x100)
    0x19af: v19af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19c4: v19c4 = AND v19af(0xffffffffffffffffffffffffffffffffffffffff), v19ae
    0x19c5: v19c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19da: v19da = AND v19c5(0xffffffffffffffffffffffffffffffffffffffff), v19c4
    0x19db: v19db = CALLER 
    0x19dc: v19dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19f1: v19f1 = AND v19dc(0xffffffffffffffffffffffffffffffffffffffff), v19db
    0x19f2: v19f2 = EQ v19f1, v19da
    0x19f3: v19f3 = ISZERO v19f2
    0x19f4: v19f4 = ISZERO v19f3
    0x19f5: v19f5(0x19fd) = CONST 
    0x19f8: JUMPI v19f5(0x19fd), v19f4

    Begin block 0x19f9
    prev=[0x19a1], succ=[]
    =================================
    0x19f9: v19f9(0x0) = CONST 
    0x19fc: REVERT v19f9(0x0), v19f9(0x0)

    Begin block 0x19fd
    prev=[0x19a1], succ=[0x1a1f, 0x1a23]
    =================================
    0x19ff: v19ff = ADDRESS 
    0x1a00: v1a00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a15: v1a15 = AND v1a00(0xffffffffffffffffffffffffffffffffffffffff), v19ff
    0x1a16: v1a16 = BALANCE v1a15
    0x1a17: v1a17 = LT v1a16, v19a1arg0
    0x1a18: v1a18 = ISZERO v1a17
    0x1a19: v1a19 = ISZERO v1a18
    0x1a1a: v1a1a = ISZERO v1a19
    0x1a1b: v1a1b(0x1a23) = CONST 
    0x1a1e: JUMPI v1a1b(0x1a23), v1a1a

    Begin block 0x1a1f
    prev=[0x19fd], succ=[]
    =================================
    0x1a1f: v1a1f(0x0) = CONST 
    0x1a22: REVERT v1a1f(0x0), v1a1f(0x0)

    Begin block 0x1a23
    prev=[0x19fd], succ=[0x1a81, 0x1a85]
    =================================
    0x1a24: v1a24(0x3) = CONST 
    0x1a26: v1a26(0x1) = CONST 
    0x1a29: v1a29 = SLOAD v1a24(0x3)
    0x1a2b: v1a2b(0x100) = CONST 
    0x1a2e: v1a2e(0x100) = EXP v1a2b(0x100), v1a26(0x1)
    0x1a30: v1a30 = DIV v1a29, v1a2e(0x100)
    0x1a31: v1a31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a46: v1a46 = AND v1a31(0xffffffffffffffffffffffffffffffffffffffff), v1a30
    0x1a47: v1a47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a5c: v1a5c = AND v1a47(0xffffffffffffffffffffffffffffffffffffffff), v1a46
    0x1a5d: v1a5d(0x8fc) = CONST 
    0x1a63: v1a63 = ISZERO v19a1arg0
    0x1a64: v1a64 = MUL v1a63, v1a5d(0x8fc)
    0x1a66: v1a66(0x40) = CONST 
    0x1a68: v1a68 = MLOAD v1a66(0x40)
    0x1a69: v1a69(0x0) = CONST 
    0x1a6b: v1a6b(0x40) = CONST 
    0x1a6d: v1a6d = MLOAD v1a6b(0x40)
    0x1a70: v1a70 = SUB v1a68, v1a6d
    0x1a75: v1a75 = CALL v1a64, v1a5c, v19a1arg0, v1a6d, v1a70, v1a6d, v1a69(0x0)
    0x1a7b: v1a7b = ISZERO v1a75
    0x1a7c: v1a7c = ISZERO v1a7b
    0x1a7d: v1a7d(0x1a85) = CONST 
    0x1a80: JUMPI v1a7d(0x1a85), v1a7c

    Begin block 0x1a81
    prev=[0x1a23], succ=[]
    =================================
    0x1a81: v1a81(0x0) = CONST 
    0x1a84: REVERT v1a81(0x0), v1a81(0x0)

    Begin block 0x1a85
    prev=[0x1a23], succ=[]
    =================================
    0x1a87: RETURNPRIVATE v19a1arg1

}

function 0x1cca(v1ccaarg0) private {
    Begin block 0x1cca
    prev=[], succ=[0x1d1a, 0x19926]
    =================================
    0x1ccb: v1ccb(0x1) = CONST 
    0x1cce: v1cce = SLOAD v1ccb(0x1)
    0x1ccf: v1ccf(0x1) = CONST 
    0x1cd2: v1cd2(0x1) = CONST 
    0x1cd4: v1cd4 = AND v1cd2(0x1), v1cce
    0x1cd5: v1cd5 = ISZERO v1cd4
    0x1cd6: v1cd6(0x100) = CONST 
    0x1cd9: v1cd9 = MUL v1cd6(0x100), v1cd5
    0x1cda: v1cda = SUB v1cd9, v1ccf(0x1)
    0x1cdb: v1cdb = AND v1cda, v1cce
    0x1cdc: v1cdc(0x2) = CONST 
    0x1cdf: v1cdf = DIV v1cdb, v1cdc(0x2)
    0x1ce1: v1ce1(0x1f) = CONST 
    0x1ce3: v1ce3 = ADD v1ce1(0x1f), v1cdf
    0x1ce4: v1ce4(0x20) = CONST 
    0x1ce8: v1ce8 = DIV v1ce3, v1ce4(0x20)
    0x1ce9: v1ce9 = MUL v1ce8, v1ce4(0x20)
    0x1cea: v1cea(0x20) = CONST 
    0x1cec: v1cec = ADD v1cea(0x20), v1ce9
    0x1ced: v1ced(0x40) = CONST 
    0x1cef: v1cef = MLOAD v1ced(0x40)
    0x1cf2: v1cf2 = ADD v1cef, v1cec
    0x1cf3: v1cf3(0x40) = CONST 
    0x1cf5: MSTORE v1cf3(0x40), v1cf2
    0x1cfc: MSTORE v1cef, v1cdf
    0x1cfd: v1cfd(0x20) = CONST 
    0x1cff: v1cff = ADD v1cfd(0x20), v1cef
    0x1d02: v1d02 = SLOAD v1ccb(0x1)
    0x1d03: v1d03(0x1) = CONST 
    0x1d06: v1d06(0x1) = CONST 
    0x1d08: v1d08 = AND v1d06(0x1), v1d02
    0x1d09: v1d09 = ISZERO v1d08
    0x1d0a: v1d0a(0x100) = CONST 
    0x1d0d: v1d0d = MUL v1d0a(0x100), v1d09
    0x1d0e: v1d0e = SUB v1d0d, v1d03(0x1)
    0x1d0f: v1d0f = AND v1d0e, v1d02
    0x1d10: v1d10(0x2) = CONST 
    0x1d13: v1d13 = DIV v1d0f, v1d10(0x2)
    0x1d15: v1d15 = ISZERO v1d13
    0x1d16: v1d16(0x19926) = CONST 
    0x1d19: JUMPI v1d16(0x19926), v1d15

    Begin block 0x1d1a
    prev=[0x1cca], succ=[0x1d22, 0x1d35]
    =================================
    0x1d1b: v1d1b(0x1f) = CONST 
    0x1d1d: v1d1d = LT v1d1b(0x1f), v1d13
    0x1d1e: v1d1e(0x1d35) = CONST 
    0x1d21: JUMPI v1d1e(0x1d35), v1d1d

    Begin block 0x1d22
    prev=[0x1d1a], succ=[0x1994d]
    =================================
    0x1d22: v1d22(0x100) = CONST 
    0x1d27: v1d27 = SLOAD v1ccb(0x1)
    0x1d28: v1d28 = DIV v1d27, v1d22(0x100)
    0x1d29: v1d29 = MUL v1d28, v1d22(0x100)
    0x1d2b: MSTORE v1cff, v1d29
    0x1d2d: v1d2d(0x20) = CONST 
    0x1d2f: v1d2f = ADD v1d2d(0x20), v1cff
    0x1d31: v1d31(0x1994d) = CONST 
    0x1d34: JUMP v1d31(0x1994d)

    Begin block 0x1994d
    prev=[0x1d22], succ=[]
    =================================
    0x19954: RETURNPRIVATE v1ccaarg0, v1cef, v1ccaarg0

    Begin block 0x1d35
    prev=[0x1d1a], succ=[0x1d43]
    =================================
    0x1d37: v1d37 = ADD v1cff, v1d13
    0x1d3a: v1d3a(0x0) = CONST 
    0x1d3c: MSTORE v1d3a(0x0), v1ccb(0x1)
    0x1d3d: v1d3d(0x20) = CONST 
    0x1d3f: v1d3f(0x0) = CONST 
    0x1d41: v1d41 = SHA3 v1d3f(0x0), v1d3d(0x20)
    0x9a3c: v9a3c(0x1d43) = CONST 
    0x9a5c: JUMP v9a3c(0x1d43)

    Begin block 0x1d43
    prev=[0x1d35, 0x1d43], succ=[0x1d43, 0x1d57]
    =================================
    0x1d43_0x0: v1d43_0 = PHI v1cff, v1d4f
    0x1d43_0x1: v1d43_1 = PHI v1d41, v1d4b
    0x1d45: v1d45 = SLOAD v1d43_1
    0x1d47: MSTORE v1d43_0, v1d45
    0x1d49: v1d49(0x1) = CONST 
    0x1d4b: v1d4b = ADD v1d49(0x1), v1d43_1
    0x1d4d: v1d4d(0x20) = CONST 
    0x1d4f: v1d4f = ADD v1d4d(0x20), v1d43_0
    0x1d52: v1d52 = GT v1d37, v1d4f
    0x1d53: v1d53(0x1d43) = CONST 
    0x1d56: JUMPI v1d53(0x1d43), v1d52

    Begin block 0x1d57
    prev=[0x1d43], succ=[0x199e7]
    =================================
    0x1d59: v1d59 = SUB v1d4f, v1d37
    0x1d5a: v1d5a(0x1f) = CONST 
    0x1d5c: v1d5c = AND v1d5a(0x1f), v1d59
    0x1d5e: v1d5e = ADD v1d37, v1d5c
    0xa43c: va43c(0x199e7) = CONST 
    0xa45c: JUMP va43c(0x199e7)

    Begin block 0x199e7
    prev=[0x1d57], succ=[]
    =================================
    0x199ee: RETURNPRIVATE v1ccaarg0, v1cef, v1ccaarg0

    Begin block 0x19926
    prev=[0x1cca], succ=[]
    =================================
    0x1992d: RETURNPRIVATE v1ccaarg0, v1cef, v1ccaarg0

}

function approve(address,uint256)() public {
    Begin block 0x224
    prev=[], succ=[0x22b, 0x22f]
    =================================
    0x225: v225 = CALLVALUE 
    0x226: v226 = ISZERO v225
    0x227: v227(0x22f) = CONST 
    0x22a: JUMPI v227(0x22f), v226

    Begin block 0x22b
    prev=[0x224], succ=[]
    =================================
    0x22b: v22b(0x0) = CONST 
    0x22e: REVERT v22b(0x0), v22b(0x0)

    Begin block 0x22f
    prev=[0x224], succ=[0xc78]
    =================================
    0x230: v230(0x264) = CONST 
    0x233: v233(0x4) = CONST 
    0x237: v237 = CALLDATALOAD v233(0x4)
    0x238: v238(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24d: v24d = AND v238(0xffffffffffffffffffffffffffffffffffffffff), v237
    0x24f: v24f(0x20) = CONST 
    0x251: v251(0x24) = ADD v24f(0x20), v233(0x4)
    0x256: v256 = CALLDATALOAD v251(0x24)
    0x258: v258(0x20) = CONST 
    0x25a: v25a(0x44) = ADD v258(0x20), v251(0x24)
    0x260: v260(0xc78) = CONST 
    0x263: JUMP v260(0xc78)

    Begin block 0xc78
    prev=[0x22f], succ=[0xc92, 0xc96]
    =================================
    0xc79: vc79(0x0) = CONST 
    0xc7b: vc7b(0xa) = CONST 
    0xc7d: vc7d(0x0) = CONST 
    0xc80: vc80 = SLOAD vc7b(0xa)
    0xc82: vc82(0x100) = CONST 
    0xc85: vc85(0x1) = EXP vc82(0x100), vc7d(0x0)
    0xc87: vc87 = DIV vc80, vc85(0x1)
    0xc88: vc88(0xff) = CONST 
    0xc8a: vc8a = AND vc88(0xff), vc87
    0xc8b: vc8b = ISZERO vc8a
    0xc8c: vc8c = ISZERO vc8b
    0xc8d: vc8d = ISZERO vc8c
    0xc8e: vc8e(0xc96) = CONST 
    0xc91: JUMPI vc8e(0xc96), vc8d

    Begin block 0xc92
    prev=[0xc78], succ=[]
    =================================
    0xc92: vc92(0x0) = CONST 
    0xc95: REVERT vc92(0x0), vc92(0x0)

    Begin block 0xc96
    prev=[0xc78], succ=[0xca0, 0xd21]
    =================================
    0xc97: vc97(0x0) = CONST 
    0xc9a: vc9a = EQ v256, vc97(0x0)
    0xc9c: vc9c(0xd21) = CONST 
    0xc9f: JUMPI vc9c(0xd21), vc9a

    Begin block 0xca0
    prev=[0xc96], succ=[0xd21]
    =================================
    0xca1: vca1(0x0) = CONST 
    0xca3: vca3(0x5) = CONST 
    0xca5: vca5(0x0) = CONST 
    0xca7: vca7 = CALLER 
    0xca8: vca8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbd: vcbd = AND vca8(0xffffffffffffffffffffffffffffffffffffffff), vca7
    0xcbe: vcbe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd3: vcd3 = AND vcbe(0xffffffffffffffffffffffffffffffffffffffff), vcbd
    0xcd5: MSTORE vca5(0x0), vcd3
    0xcd6: vcd6(0x20) = CONST 
    0xcd8: vcd8(0x20) = ADD vcd6(0x20), vca5(0x0)
    0xcdb: MSTORE vcd8(0x20), vca3(0x5)
    0xcdc: vcdc(0x20) = CONST 
    0xcde: vcde(0x40) = ADD vcdc(0x20), vcd8(0x20)
    0xcdf: vcdf(0x0) = CONST 
    0xce1: vce1 = SHA3 vcdf(0x0), vcde(0x40)
    0xce2: vce2(0x0) = CONST 
    0xce5: vce5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfa: vcfa = AND vce5(0xffffffffffffffffffffffffffffffffffffffff), v24d
    0xcfb: vcfb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd10: vd10 = AND vcfb(0xffffffffffffffffffffffffffffffffffffffff), vcfa
    0xd12: MSTORE vce2(0x0), vd10
    0xd13: vd13(0x20) = CONST 
    0xd15: vd15(0x20) = ADD vd13(0x20), vce2(0x0)
    0xd18: MSTORE vd15(0x20), vce1
    0xd19: vd19(0x20) = CONST 
    0xd1b: vd1b(0x40) = ADD vd19(0x20), vd15(0x20)
    0xd1c: vd1c(0x0) = CONST 
    0xd1e: vd1e = SHA3 vd1c(0x0), vd1b(0x40)
    0xd1f: vd1f = SLOAD vd1e
    0xd20: vd20 = EQ vd1f, vca1(0x0)
    0x863c: v863c(0xd21) = CONST 
    0x865c: JUMP v863c(0xd21)

    Begin block 0xd21
    prev=[0xc96, 0xca0], succ=[0xd28, 0xd2c]
    =================================
    0xd21_0x0: vd21_0 = PHI vc9a, vd20
    0xd22: vd22 = ISZERO vd21_0
    0xd23: vd23 = ISZERO vd22
    0xd24: vd24(0xd2c) = CONST 
    0xd27: JUMPI vd24(0xd2c), vd23

    Begin block 0xd28
    prev=[0xd21], succ=[]
    =================================
    0xd28: vd28(0x0) = CONST 
    0xd2b: REVERT vd28(0x0), vd28(0x0)

    Begin block 0xd2c
    prev=[0xd21], succ=[0x264]
    =================================
    0xd2e: vd2e(0x5) = CONST 
    0xd30: vd30(0x0) = CONST 
    0xd32: vd32 = CALLER 
    0xd33: vd33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd48: vd48 = AND vd33(0xffffffffffffffffffffffffffffffffffffffff), vd32
    0xd49: vd49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5e: vd5e = AND vd49(0xffffffffffffffffffffffffffffffffffffffff), vd48
    0xd60: MSTORE vd30(0x0), vd5e
    0xd61: vd61(0x20) = CONST 
    0xd63: vd63(0x20) = ADD vd61(0x20), vd30(0x0)
    0xd66: MSTORE vd63(0x20), vd2e(0x5)
    0xd67: vd67(0x20) = CONST 
    0xd69: vd69(0x40) = ADD vd67(0x20), vd63(0x20)
    0xd6a: vd6a(0x0) = CONST 
    0xd6c: vd6c = SHA3 vd6a(0x0), vd69(0x40)
    0xd6d: vd6d(0x0) = CONST 
    0xd70: vd70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd85: vd85 = AND vd70(0xffffffffffffffffffffffffffffffffffffffff), v24d
    0xd86: vd86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd9b: vd9b = AND vd86(0xffffffffffffffffffffffffffffffffffffffff), vd85
    0xd9d: MSTORE vd6d(0x0), vd9b
    0xd9e: vd9e(0x20) = CONST 
    0xda0: vda0(0x20) = ADD vd9e(0x20), vd6d(0x0)
    0xda3: MSTORE vda0(0x20), vd6c
    0xda4: vda4(0x20) = CONST 
    0xda6: vda6(0x40) = ADD vda4(0x20), vda0(0x20)
    0xda7: vda7(0x0) = CONST 
    0xda9: vda9 = SHA3 vda7(0x0), vda6(0x40)
    0xdac: SSTORE vda9, v256
    0xdaf: vdaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc4: vdc4 = AND vdaf(0xffffffffffffffffffffffffffffffffffffffff), v24d
    0xdc5: vdc5 = CALLER 
    0xdc6: vdc6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xddb: vddb = AND vdc6(0xffffffffffffffffffffffffffffffffffffffff), vdc5
    0xddc: vddc(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xdfe: vdfe(0x40) = CONST 
    0xe00: ve00 = MLOAD vdfe(0x40)
    0xe04: MSTORE ve00, v256
    0xe05: ve05(0x20) = CONST 
    0xe07: ve07 = ADD ve05(0x20), ve00
    0xe0b: ve0b(0x40) = CONST 
    0xe0d: ve0d = MLOAD ve0b(0x40)
    0xe10: ve10 = SUB ve07, ve0d
    0xe12: LOG3 ve0d, ve10, vddc(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vddb, vdc4
    0xe13: ve13(0x1) = CONST 
    0xe1b: JUMP v230(0x264)

    Begin block 0x264
    prev=[0xd2c], succ=[]
    =================================
    0x265: v265(0x40) = CONST 
    0x267: v267 = MLOAD v265(0x40)
    0x26a: v26a = ISZERO ve13(0x1)
    0x26b: v26b = ISZERO v26a
    0x26c: v26c = ISZERO v26b
    0x26d: v26d = ISZERO v26c
    0x26f: MSTORE v267, v26d
    0x270: v270(0x20) = CONST 
    0x272: v272 = ADD v270(0x20), v267
    0x276: v276(0x40) = CONST 
    0x278: v278 = MLOAD v276(0x40)
    0x27b: v27b = SUB v272, v278
    0x27d: RETURN v278, v27b

}

function 0x229f(v229farg0) private {
    Begin block 0x229f
    prev=[], succ=[0x22b7, 0x19974]
    =================================
    0x22a0: v22a0(0x0) = CONST 
    0x22a3: v22a3(0xc) = CONST 
    0x22a5: v22a5 = SLOAD v22a3(0xc)
    0x22a6: v22a6(0x9) = CONST 
    0x22a8: v22a8 = SLOAD v22a6(0x9)
    0x22a9: v22a9 = LT v22a8, v22a5
    0x22aa: v22aa = ISZERO v22a9
    0x22ad: v22ad(0x7) = CONST 
    0x22af: v22af = SLOAD v22ad(0x7)
    0x22b0: v22b0 = TIMESTAMP 
    0x22b1: v22b1 = GT v22b0, v22af
    0x22b3: v22b3(0x19974) = CONST 
    0x22b6: JUMPI v22b3(0x19974), v22b1

    Begin block 0x22b7
    prev=[0x229f], succ=[0x19a0e]
    =================================
    0xae3c: vae3c(0x19a0e) = CONST 
    0xae5c: JUMP vae3c(0x19a0e)

    Begin block 0x19a0e
    prev=[0x22b7], succ=[]
    =================================
    0x19a13: RETURNPRIVATE v229farg0, v22aa

    Begin block 0x19974
    prev=[0x229f], succ=[]
    =================================
    0x19979: RETURNPRIVATE v229farg0, v22b1

}

function 0x2450(v2450arg0) private {
    Begin block 0x2450
    prev=[], succ=[0x2463, 0x246a]
    =================================
    0x2451: v2451(0x0) = CONST 
    0x2454: v2454(0x0) = CONST 
    0x2457: v2457(0x6) = CONST 
    0x2459: v2459 = SLOAD v2457(0x6)
    0x245a: v245a = TIMESTAMP 
    0x245b: v245b = LT v245a, v2459
    0x245c: v245c = ISZERO v245b
    0x245e: v245e = ISZERO v245c
    0x245f: v245f(0x246a) = CONST 
    0x2462: JUMPI v245f(0x246a), v245e

    Begin block 0x2463
    prev=[0x2450], succ=[0x246a]
    =================================
    0x2464: v2464(0x7) = CONST 
    0x2466: v2466 = SLOAD v2464(0x7)
    0x2467: v2467 = TIMESTAMP 
    0x2468: v2468 = GT v2467, v2466
    0x2469: v2469 = ISZERO v2468
    0xb83c: vb83c(0x246a) = CONST 
    0xb85c: JUMP vb83c(0x246a)

    Begin block 0x246a
    prev=[0x2450, 0x2463], succ=[0x248b]
    =================================
    0x246d: v246d(0x0) = CONST 
    0x246f: v246f = CALLVALUE 
    0x2470: v2470 = EQ v246f, v246d(0x0)
    0x2471: v2471 = ISZERO v2470
    0x2474: v2474(0xc) = CONST 
    0x2476: v2476 = SLOAD v2474(0xc)
    0x2477: v2477(0x248b) = CONST 
    0x247a: v247a = CALLVALUE 
    0x247b: v247b(0x9) = CONST 
    0x247d: v247d = SLOAD v247b(0x9)
    0x247e: v247e(0x24c5) = CONST 
    0x2484: v2484(0xffffffff) = CONST 
    0x2489: v2489(0x24c5) = AND v2484(0xffffffff), v247e(0x24c5)
    0x248a: v248a_0 = CALLPRIVATE v2489(0x24c5), v247a, v247d, v2477(0x248b)

    Begin block 0x248b
    prev=[0x246a], succ=[0x2497, 0x2499]
    =================================
    0x248b_0x4: v248b_4 = PHI v245c, v2469
    0x248c: v248c = GT v248a_0, v2476
    0x248d: v248d = ISZERO v248c
    0x2492: v2492 = ISZERO v248b_4
    0x2493: v2493(0x2499) = CONST 
    0x2496: JUMPI v2493(0x2499), v2492

    Begin block 0x2497
    prev=[0x248b], succ=[0x2499]
    =================================
    0xc23c: vc23c(0x2499) = CONST 
    0xc25c: JUMP vc23c(0x2499)

    Begin block 0x2499
    prev=[0x248b, 0x2497], succ=[0x24a0, 0x19999]
    =================================
    0x2499_0x0: v2499_0 = PHI v245c, v2469, v2471
    0x249b: v249b = ISZERO v2499_0
    0x249c: v249c(0x19999) = CONST 
    0x249f: JUMPI v249c(0x19999), v249b

    Begin block 0x24a0
    prev=[0x2499], succ=[0x19a33]
    =================================
    0xcc3c: vcc3c(0x19a33) = CONST 
    0xcc5c: JUMP vcc3c(0x19a33)

    Begin block 0x19a33
    prev=[0x24a0], succ=[]
    =================================
    0x19a3a: RETURNPRIVATE v2450arg0, v248d

    Begin block 0x19999
    prev=[0x2499], succ=[]
    =================================
    0x19999_0x0: v19999_0 = PHI v245c, v2469, v2471
    0x199a0: RETURNPRIVATE v2450arg0, v19999_0

}

function 0x24c5(v24c5arg0, v24c5arg1, v24c5arg2) private {
    Begin block 0x24c5
    prev=[], succ=[0x24d8, 0x24d9]
    =================================
    0x24c6: v24c6(0x0) = CONST 
    0x24cb: v24cb = ADD v24c5arg1, v24c5arg0
    0x24d0: v24d0 = LT v24cb, v24c5arg1
    0x24d1: v24d1 = ISZERO v24d0
    0x24d2: v24d2 = ISZERO v24d1
    0x24d3: v24d3 = ISZERO v24d2
    0x24d4: v24d4(0x24d9) = CONST 
    0x24d7: JUMPI v24d4(0x24d9), v24d3

    Begin block 0x24d8
    prev=[0x24c5], succ=[]
    =================================
    0x24d8: THROW 

    Begin block 0x24d9
    prev=[0x24c5], succ=[]
    =================================
    0x24e2: RETURNPRIVATE v24c5arg2, v24cb

}

function 0x24e3(v24e3arg0, v24e3arg1, v24e3arg2) private {
    Begin block 0x24e3
    prev=[], succ=[0x24f0, 0x24f1]
    =================================
    0x24e4: v24e4(0x0) = CONST 
    0x24e8: v24e8 = GT v24e3arg0, v24e3arg1
    0x24e9: v24e9 = ISZERO v24e8
    0x24ea: v24ea = ISZERO v24e9
    0x24eb: v24eb = ISZERO v24ea
    0x24ec: v24ec(0x24f1) = CONST 
    0x24ef: JUMPI v24ec(0x24f1), v24eb

    Begin block 0x24f0
    prev=[0x24e3], succ=[]
    =================================
    0x24f0: THROW 

    Begin block 0x24f1
    prev=[0x24e3], succ=[]
    =================================
    0x24f4: v24f4 = SUB v24e3arg1, v24e3arg0
    0x24fb: RETURNPRIVATE v24e3arg2, v24f4

}

function reclaimToken(address)() public {
    Begin block 0x27e
    prev=[], succ=[0x285, 0x289]
    =================================
    0x27f: v27f = CALLVALUE 
    0x280: v280 = ISZERO v27f
    0x281: v281(0x289) = CONST 
    0x284: JUMPI v281(0x289), v280

    Begin block 0x285
    prev=[0x27e], succ=[]
    =================================
    0x285: v285(0x0) = CONST 
    0x288: REVERT v285(0x0), v285(0x0)

    Begin block 0x289
    prev=[0x27e], succ=[0xe1c]
    =================================
    0x28a: v28a(0x2b5) = CONST 
    0x28d: v28d(0x4) = CONST 
    0x291: v291 = CALLDATALOAD v28d(0x4)
    0x292: v292(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a7: v2a7 = AND v292(0xffffffffffffffffffffffffffffffffffffffff), v291
    0x2a9: v2a9(0x20) = CONST 
    0x2ab: v2ab(0x24) = ADD v2a9(0x20), v28d(0x4)
    0x2b1: v2b1(0xe1c) = CONST 
    0x2b4: JUMP v2b1(0xe1c)

    Begin block 0xe1c
    prev=[0x289], succ=[0xe74, 0xe78]
    =================================
    0xe1d: ve1d(0x3) = CONST 
    0xe1f: ve1f(0x1) = CONST 
    0xe22: ve22 = SLOAD ve1d(0x3)
    0xe24: ve24(0x100) = CONST 
    0xe27: ve27(0x100) = EXP ve24(0x100), ve1f(0x1)
    0xe29: ve29 = DIV ve22, ve27(0x100)
    0xe2a: ve2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3f: ve3f = AND ve2a(0xffffffffffffffffffffffffffffffffffffffff), ve29
    0xe40: ve40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe55: ve55 = AND ve40(0xffffffffffffffffffffffffffffffffffffffff), ve3f
    0xe56: ve56 = CALLER 
    0xe57: ve57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe6c: ve6c = AND ve57(0xffffffffffffffffffffffffffffffffffffffff), ve56
    0xe6d: ve6d = EQ ve6c, ve55
    0xe6e: ve6e = ISZERO ve6d
    0xe6f: ve6f = ISZERO ve6e
    0xe70: ve70(0xe78) = CONST 
    0xe73: JUMPI ve70(0xe78), ve6f

    Begin block 0xe74
    prev=[0xe1c], succ=[]
    =================================
    0xe74: ve74(0x0) = CONST 
    0xe77: REVERT ve74(0x0), ve74(0x0)

    Begin block 0xe78
    prev=[0xe1c], succ=[0xf17, 0xf1b]
    =================================
    0xe7a: ve7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe8f: ve8f = AND ve7a(0xffffffffffffffffffffffffffffffffffffffff), v2a7
    0xe90: ve90(0x70a08231) = CONST 
    0xe95: ve95 = ADDRESS 
    0xe96: ve96(0x0) = CONST 
    0xe98: ve98(0x40) = CONST 
    0xe9a: ve9a = MLOAD ve98(0x40)
    0xe9b: ve9b(0x20) = CONST 
    0xe9d: ve9d = ADD ve9b(0x20), ve9a
    0xe9e: MSTORE ve9d, ve96(0x0)
    0xe9f: ve9f(0x40) = CONST 
    0xea1: vea1 = MLOAD ve9f(0x40)
    0xea3: vea3(0xffffffff) = CONST 
    0xea8: vea8(0x70a08231) = AND vea3(0xffffffff), ve90(0x70a08231)
    0xea9: vea9(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xec7: vec7(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vea9(0x100000000000000000000000000000000000000000000000000000000), vea8(0x70a08231)
    0xec9: MSTORE vea1, vec7(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xeca: veca(0x4) = CONST 
    0xecc: vecc = ADD veca(0x4), vea1
    0xecf: vecf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee4: vee4 = AND vecf(0xffffffffffffffffffffffffffffffffffffffff), ve95
    0xee5: vee5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefa: vefa = AND vee5(0xffffffffffffffffffffffffffffffffffffffff), vee4
    0xefc: MSTORE vecc, vefa
    0xefd: vefd(0x20) = CONST 
    0xeff: veff = ADD vefd(0x20), vecc
    0xf03: vf03(0x20) = CONST 
    0xf05: vf05(0x40) = CONST 
    0xf07: vf07 = MLOAD vf05(0x40)
    0xf0a: vf0a = SUB veff, vf07
    0xf0c: vf0c(0x0) = CONST 
    0xf10: vf10 = EXTCODESIZE ve8f
    0xf11: vf11 = ISZERO vf10
    0xf12: vf12 = ISZERO vf11
    0xf13: vf13(0xf1b) = CONST 
    0xf16: JUMPI vf13(0xf1b), vf12

    Begin block 0xf17
    prev=[0xe78], succ=[]
    =================================
    0xf17: vf17(0x0) = CONST 
    0xf1a: REVERT vf17(0x0), vf17(0x0)

    Begin block 0xf1b
    prev=[0xe78], succ=[0xf28, 0xf2c]
    =================================
    0xf1c: vf1c(0x2c6) = CONST 
    0xf1f: vf1f = GAS 
    0xf20: vf20 = SUB vf1f, vf1c(0x2c6)
    0xf21: vf21 = CALL vf20, ve8f, vf0c(0x0), vf07, vf0a, vf07, vf03(0x20)
    0xf22: vf22 = ISZERO vf21
    0xf23: vf23 = ISZERO vf22
    0xf24: vf24(0xf2c) = CONST 
    0xf27: JUMPI vf24(0xf2c), vf23

    Begin block 0xf28
    prev=[0xf1b], succ=[]
    =================================
    0xf28: vf28(0x0) = CONST 
    0xf2b: REVERT vf28(0x0), vf28(0x0)

    Begin block 0xf2c
    prev=[0xf1b], succ=[0x1007, 0x100b]
    =================================
    0xf30: vf30(0x40) = CONST 
    0xf32: vf32 = MLOAD vf30(0x40)
    0xf34: vf34 = MLOAD vf32
    0xf37: vf37(0xb) = CONST 
    0xf3b: SSTORE vf37(0xb), vf34
    0xf3e: vf3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf53: vf53 = AND vf3e(0xffffffffffffffffffffffffffffffffffffffff), v2a7
    0xf54: vf54(0xa9059cbb) = CONST 
    0xf59: vf59(0x3) = CONST 
    0xf5b: vf5b(0x1) = CONST 
    0xf5e: vf5e = SLOAD vf59(0x3)
    0xf60: vf60(0x100) = CONST 
    0xf63: vf63(0x100) = EXP vf60(0x100), vf5b(0x1)
    0xf65: vf65 = DIV vf5e, vf63(0x100)
    0xf66: vf66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf7b: vf7b = AND vf66(0xffffffffffffffffffffffffffffffffffffffff), vf65
    0xf7c: vf7c(0xb) = CONST 
    0xf7e: vf7e = SLOAD vf7c(0xb)
    0xf7f: vf7f(0x0) = CONST 
    0xf81: vf81(0x40) = CONST 
    0xf83: vf83 = MLOAD vf81(0x40)
    0xf84: vf84(0x20) = CONST 
    0xf86: vf86 = ADD vf84(0x20), vf83
    0xf87: MSTORE vf86, vf7f(0x0)
    0xf88: vf88(0x40) = CONST 
    0xf8a: vf8a = MLOAD vf88(0x40)
    0xf8c: vf8c(0xffffffff) = CONST 
    0xf91: vf91(0xa9059cbb) = AND vf8c(0xffffffff), vf54(0xa9059cbb)
    0xf92: vf92(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xfb0: vfb0(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vf92(0x100000000000000000000000000000000000000000000000000000000), vf91(0xa9059cbb)
    0xfb2: MSTORE vf8a, vfb0(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xfb3: vfb3(0x4) = CONST 
    0xfb5: vfb5 = ADD vfb3(0x4), vf8a
    0xfb8: vfb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfcd: vfcd = AND vfb8(0xffffffffffffffffffffffffffffffffffffffff), vf7b
    0xfce: vfce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe3: vfe3 = AND vfce(0xffffffffffffffffffffffffffffffffffffffff), vfcd
    0xfe5: MSTORE vfb5, vfe3
    0xfe6: vfe6(0x20) = CONST 
    0xfe8: vfe8 = ADD vfe6(0x20), vfb5
    0xfeb: MSTORE vfe8, vf7e
    0xfec: vfec(0x20) = CONST 
    0xfee: vfee = ADD vfec(0x20), vfe8
    0xff3: vff3(0x20) = CONST 
    0xff5: vff5(0x40) = CONST 
    0xff7: vff7 = MLOAD vff5(0x40)
    0xffa: vffa = SUB vfee, vff7
    0xffc: vffc(0x0) = CONST 
    0x1000: v1000 = EXTCODESIZE vf53
    0x1001: v1001 = ISZERO v1000
    0x1002: v1002 = ISZERO v1001
    0x1003: v1003(0x100b) = CONST 
    0x1006: JUMPI v1003(0x100b), v1002

    Begin block 0x1007
    prev=[0xf2c], succ=[]
    =================================
    0x1007: v1007(0x0) = CONST 
    0x100a: REVERT v1007(0x0), v1007(0x0)

    Begin block 0x100b
    prev=[0xf2c], succ=[0x1018, 0x101c]
    =================================
    0x100c: v100c(0x2c6) = CONST 
    0x100f: v100f = GAS 
    0x1010: v1010 = SUB v100f, v100c(0x2c6)
    0x1011: v1011 = CALL v1010, vf53, vffc(0x0), vff7, vffa, vff7, vff3(0x20)
    0x1012: v1012 = ISZERO v1011
    0x1013: v1013 = ISZERO v1012
    0x1014: v1014(0x101c) = CONST 
    0x1017: JUMPI v1014(0x101c), v1013

    Begin block 0x1018
    prev=[0x100b], succ=[]
    =================================
    0x1018: v1018(0x0) = CONST 
    0x101b: REVERT v1018(0x0), v1018(0x0)

    Begin block 0x101c
    prev=[0x100b], succ=[0x2b5]
    =================================
    0x1020: v1020(0x40) = CONST 
    0x1022: v1022 = MLOAD v1020(0x40)
    0x1024: v1024 = MLOAD v1022
    0x1028: v1028(0x0) = CONST 
    0x102a: v102a(0xb) = CONST 
    0x102e: SSTORE v102a(0xb), v1028(0x0)
    0x1031: JUMP v28a(0x2b5)

    Begin block 0x2b5
    prev=[0x101c], succ=[]
    =================================
    0x2b6: STOP 

}

function totalSupply()() public {
    Begin block 0x2b7
    prev=[], succ=[0x2be, 0x2c2]
    =================================
    0x2b8: v2b8 = CALLVALUE 
    0x2b9: v2b9 = ISZERO v2b8
    0x2ba: v2ba(0x2c2) = CONST 
    0x2bd: JUMPI v2ba(0x2c2), v2b9

    Begin block 0x2be
    prev=[0x2b7], succ=[]
    =================================
    0x2be: v2be(0x0) = CONST 
    0x2c1: REVERT v2be(0x0), v2be(0x0)

    Begin block 0x2c2
    prev=[0x2b7], succ=[0x1032]
    =================================
    0x2c3: v2c3(0x2ca) = CONST 
    0x2c6: v2c6(0x1032) = CONST 
    0x2c9: JUMP v2c6(0x1032)

    Begin block 0x1032
    prev=[0x2c2], succ=[0x2ca]
    =================================
    0x1033: v1033(0x0) = CONST 
    0x1035: v1035(0x2) = CONST 
    0x1037: v1037 = SLOAD v1035(0x2)
    0x103b: JUMP v2c3(0x2ca)

    Begin block 0x2ca
    prev=[0x1032], succ=[]
    =================================
    0x2cb: v2cb(0x40) = CONST 
    0x2cd: v2cd = MLOAD v2cb(0x40)
    0x2d1: MSTORE v2cd, v1037
    0x2d2: v2d2(0x20) = CONST 
    0x2d4: v2d4 = ADD v2d2(0x20), v2cd
    0x2d8: v2d8(0x40) = CONST 
    0x2da: v2da = MLOAD v2d8(0x40)
    0x2dd: v2dd = SUB v2d4, v2da
    0x2df: RETURN v2da, v2dd

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2e0
    prev=[], succ=[0x2e7, 0x2eb]
    =================================
    0x2e1: v2e1 = CALLVALUE 
    0x2e2: v2e2 = ISZERO v2e1
    0x2e3: v2e3(0x2eb) = CONST 
    0x2e6: JUMPI v2e3(0x2eb), v2e2

    Begin block 0x2e7
    prev=[0x2e0], succ=[]
    =================================
    0x2e7: v2e7(0x0) = CONST 
    0x2ea: REVERT v2e7(0x0), v2e7(0x0)

    Begin block 0x2eb
    prev=[0x2e0], succ=[0x103c]
    =================================
    0x2ec: v2ec(0x33f) = CONST 
    0x2ef: v2ef(0x4) = CONST 
    0x2f3: v2f3 = CALLDATALOAD v2ef(0x4)
    0x2f4: v2f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x309: v309 = AND v2f4(0xffffffffffffffffffffffffffffffffffffffff), v2f3
    0x30b: v30b(0x20) = CONST 
    0x30d: v30d(0x24) = ADD v30b(0x20), v2ef(0x4)
    0x312: v312 = CALLDATALOAD v30d(0x24)
    0x313: v313(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x328: v328 = AND v313(0xffffffffffffffffffffffffffffffffffffffff), v312
    0x32a: v32a(0x20) = CONST 
    0x32c: v32c(0x44) = ADD v32a(0x20), v30d(0x24)
    0x331: v331 = CALLDATALOAD v32c(0x44)
    0x333: v333(0x20) = CONST 
    0x335: v335(0x64) = ADD v333(0x20), v32c(0x44)
    0x33b: v33b(0x103c) = CONST 
    0x33e: JUMP v33b(0x103c)

    Begin block 0x103c
    prev=[0x2eb], succ=[0x1057, 0x105b]
    =================================
    0x103d: v103d(0x0) = CONST 
    0x1040: v1040(0xa) = CONST 
    0x1042: v1042(0x0) = CONST 
    0x1045: v1045 = SLOAD v1040(0xa)
    0x1047: v1047(0x100) = CONST 
    0x104a: v104a(0x1) = EXP v1047(0x100), v1042(0x0)
    0x104c: v104c = DIV v1045, v104a(0x1)
    0x104d: v104d(0xff) = CONST 
    0x104f: v104f = AND v104d(0xff), v104c
    0x1050: v1050 = ISZERO v104f
    0x1051: v1051 = ISZERO v1050
    0x1052: v1052 = ISZERO v1051
    0x1053: v1053(0x105b) = CONST 
    0x1056: JUMPI v1053(0x105b), v1052

    Begin block 0x1057
    prev=[0x103c], succ=[]
    =================================
    0x1057: v1057(0x0) = CONST 
    0x105a: REVERT v1057(0x0), v1057(0x0)

    Begin block 0x105b
    prev=[0x103c], succ=[0x1093, 0x1097]
    =================================
    0x105c: v105c(0x0) = CONST 
    0x105e: v105e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1073: v1073(0x0) = AND v105e(0xffffffffffffffffffffffffffffffffffffffff), v105c(0x0)
    0x1075: v1075(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108a: v108a = AND v1075(0xffffffffffffffffffffffffffffffffffffffff), v328
    0x108b: v108b = EQ v108a, v1073(0x0)
    0x108c: v108c = ISZERO v108b
    0x108d: v108d = ISZERO v108c
    0x108e: v108e = ISZERO v108d
    0x108f: v108f(0x1097) = CONST 
    0x1092: JUMPI v108f(0x1097), v108e

    Begin block 0x1093
    prev=[0x105b], succ=[]
    =================================
    0x1093: v1093(0x0) = CONST 
    0x1096: REVERT v1093(0x0), v1093(0x0)

    Begin block 0x1097
    prev=[0x105b], succ=[0x1168]
    =================================
    0x1098: v1098(0x5) = CONST 
    0x109a: v109a(0x0) = CONST 
    0x109d: v109d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b2: v10b2 = AND v109d(0xffffffffffffffffffffffffffffffffffffffff), v309
    0x10b3: v10b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c8: v10c8 = AND v10b3(0xffffffffffffffffffffffffffffffffffffffff), v10b2
    0x10ca: MSTORE v109a(0x0), v10c8
    0x10cb: v10cb(0x20) = CONST 
    0x10cd: v10cd(0x20) = ADD v10cb(0x20), v109a(0x0)
    0x10d0: MSTORE v10cd(0x20), v1098(0x5)
    0x10d1: v10d1(0x20) = CONST 
    0x10d3: v10d3(0x40) = ADD v10d1(0x20), v10cd(0x20)
    0x10d4: v10d4(0x0) = CONST 
    0x10d6: v10d6 = SHA3 v10d4(0x0), v10d3(0x40)
    0x10d7: v10d7(0x0) = CONST 
    0x10d9: v10d9 = CALLER 
    0x10da: v10da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ef: v10ef = AND v10da(0xffffffffffffffffffffffffffffffffffffffff), v10d9
    0x10f0: v10f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1105: v1105 = AND v10f0(0xffffffffffffffffffffffffffffffffffffffff), v10ef
    0x1107: MSTORE v10d7(0x0), v1105
    0x1108: v1108(0x20) = CONST 
    0x110a: v110a(0x20) = ADD v1108(0x20), v10d7(0x0)
    0x110d: MSTORE v110a(0x20), v10d6
    0x110e: v110e(0x20) = CONST 
    0x1110: v1110(0x40) = ADD v110e(0x20), v110a(0x20)
    0x1111: v1111(0x0) = CONST 
    0x1113: v1113 = SHA3 v1111(0x0), v1110(0x40)
    0x1114: v1114 = SLOAD v1113
    0x1117: v1117(0x1168) = CONST 
    0x111b: v111b(0x4) = CONST 
    0x111d: v111d(0x0) = CONST 
    0x1120: v1120(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1135: v1135 = AND v1120(0xffffffffffffffffffffffffffffffffffffffff), v309
    0x1136: v1136(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114b: v114b = AND v1136(0xffffffffffffffffffffffffffffffffffffffff), v1135
    0x114d: MSTORE v111d(0x0), v114b
    0x114e: v114e(0x20) = CONST 
    0x1150: v1150(0x20) = ADD v114e(0x20), v111d(0x0)
    0x1153: MSTORE v1150(0x20), v111b(0x4)
    0x1154: v1154(0x20) = CONST 
    0x1156: v1156(0x40) = ADD v1154(0x20), v1150(0x20)
    0x1157: v1157(0x0) = CONST 
    0x1159: v1159 = SHA3 v1157(0x0), v1156(0x40)
    0x115a: v115a = SLOAD v1159
    0x115b: v115b(0x24e3) = CONST 
    0x1161: v1161(0xffffffff) = CONST 
    0x1166: v1166(0x24e3) = AND v1161(0xffffffff), v115b(0x24e3)
    0x1167: v1167_0 = CALLPRIVATE v1166(0x24e3), v331, v115a, v1117(0x1168)

    Begin block 0x1168
    prev=[0x1097], succ=[0x11fd]
    =================================
    0x1169: v1169(0x4) = CONST 
    0x116b: v116b(0x0) = CONST 
    0x116e: v116e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1183: v1183 = AND v116e(0xffffffffffffffffffffffffffffffffffffffff), v309
    0x1184: v1184(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1199: v1199 = AND v1184(0xffffffffffffffffffffffffffffffffffffffff), v1183
    0x119b: MSTORE v116b(0x0), v1199
    0x119c: v119c(0x20) = CONST 
    0x119e: v119e(0x20) = ADD v119c(0x20), v116b(0x0)
    0x11a1: MSTORE v119e(0x20), v1169(0x4)
    0x11a2: v11a2(0x20) = CONST 
    0x11a4: v11a4(0x40) = ADD v11a2(0x20), v119e(0x20)
    0x11a5: v11a5(0x0) = CONST 
    0x11a7: v11a7 = SHA3 v11a5(0x0), v11a4(0x40)
    0x11aa: SSTORE v11a7, v1167_0
    0x11ac: v11ac(0x11fd) = CONST 
    0x11b0: v11b0(0x4) = CONST 
    0x11b2: v11b2(0x0) = CONST 
    0x11b5: v11b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ca: v11ca = AND v11b5(0xffffffffffffffffffffffffffffffffffffffff), v328
    0x11cb: v11cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e0: v11e0 = AND v11cb(0xffffffffffffffffffffffffffffffffffffffff), v11ca
    0x11e2: MSTORE v11b2(0x0), v11e0
    0x11e3: v11e3(0x20) = CONST 
    0x11e5: v11e5(0x20) = ADD v11e3(0x20), v11b2(0x0)
    0x11e8: MSTORE v11e5(0x20), v11b0(0x4)
    0x11e9: v11e9(0x20) = CONST 
    0x11eb: v11eb(0x40) = ADD v11e9(0x20), v11e5(0x20)
    0x11ec: v11ec(0x0) = CONST 
    0x11ee: v11ee = SHA3 v11ec(0x0), v11eb(0x40)
    0x11ef: v11ef = SLOAD v11ee
    0x11f0: v11f0(0x24c5) = CONST 
    0x11f6: v11f6(0xffffffff) = CONST 
    0x11fb: v11fb(0x24c5) = AND v11f6(0xffffffff), v11f0(0x24c5)
    0x11fc: v11fc_0 = CALLPRIVATE v11fb(0x24c5), v331, v11ef, v11ac(0x11fd)

    Begin block 0x11fd
    prev=[0x1168], succ=[0x1253]
    =================================
    0x11fe: v11fe(0x4) = CONST 
    0x1200: v1200(0x0) = CONST 
    0x1203: v1203(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1218: v1218 = AND v1203(0xffffffffffffffffffffffffffffffffffffffff), v328
    0x1219: v1219(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122e: v122e = AND v1219(0xffffffffffffffffffffffffffffffffffffffff), v1218
    0x1230: MSTORE v1200(0x0), v122e
    0x1231: v1231(0x20) = CONST 
    0x1233: v1233(0x20) = ADD v1231(0x20), v1200(0x0)
    0x1236: MSTORE v1233(0x20), v11fe(0x4)
    0x1237: v1237(0x20) = CONST 
    0x1239: v1239(0x40) = ADD v1237(0x20), v1233(0x20)
    0x123a: v123a(0x0) = CONST 
    0x123c: v123c = SHA3 v123a(0x0), v1239(0x40)
    0x123f: SSTORE v123c, v11fc_0
    0x1241: v1241(0x1253) = CONST 
    0x1246: v1246(0x24e3) = CONST 
    0x124c: v124c(0xffffffff) = CONST 
    0x1251: v1251(0x24e3) = AND v124c(0xffffffff), v1246(0x24e3)
    0x1252: v1252_0 = CALLPRIVATE v1251(0x24e3), v331, v1114, v1241(0x1253)

    Begin block 0x1253
    prev=[0x11fd], succ=[0x33f]
    =================================
    0x1254: v1254(0x5) = CONST 
    0x1256: v1256(0x0) = CONST 
    0x1259: v1259(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126e: v126e = AND v1259(0xffffffffffffffffffffffffffffffffffffffff), v309
    0x126f: v126f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1284: v1284 = AND v126f(0xffffffffffffffffffffffffffffffffffffffff), v126e
    0x1286: MSTORE v1256(0x0), v1284
    0x1287: v1287(0x20) = CONST 
    0x1289: v1289(0x20) = ADD v1287(0x20), v1256(0x0)
    0x128c: MSTORE v1289(0x20), v1254(0x5)
    0x128d: v128d(0x20) = CONST 
    0x128f: v128f(0x40) = ADD v128d(0x20), v1289(0x20)
    0x1290: v1290(0x0) = CONST 
    0x1292: v1292 = SHA3 v1290(0x0), v128f(0x40)
    0x1293: v1293(0x0) = CONST 
    0x1295: v1295 = CALLER 
    0x1296: v1296(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ab: v12ab = AND v1296(0xffffffffffffffffffffffffffffffffffffffff), v1295
    0x12ac: v12ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c1: v12c1 = AND v12ac(0xffffffffffffffffffffffffffffffffffffffff), v12ab
    0x12c3: MSTORE v1293(0x0), v12c1
    0x12c4: v12c4(0x20) = CONST 
    0x12c6: v12c6(0x20) = ADD v12c4(0x20), v1293(0x0)
    0x12c9: MSTORE v12c6(0x20), v1292
    0x12ca: v12ca(0x20) = CONST 
    0x12cc: v12cc(0x40) = ADD v12ca(0x20), v12c6(0x20)
    0x12cd: v12cd(0x0) = CONST 
    0x12cf: v12cf = SHA3 v12cd(0x0), v12cc(0x40)
    0x12d2: SSTORE v12cf, v1252_0
    0x12d5: v12d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ea: v12ea = AND v12d5(0xffffffffffffffffffffffffffffffffffffffff), v328
    0x12ec: v12ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1301: v1301 = AND v12ec(0xffffffffffffffffffffffffffffffffffffffff), v309
    0x1302: v1302(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1324: v1324(0x40) = CONST 
    0x1326: v1326 = MLOAD v1324(0x40)
    0x132a: MSTORE v1326, v331
    0x132b: v132b(0x20) = CONST 
    0x132d: v132d = ADD v132b(0x20), v1326
    0x1331: v1331(0x40) = CONST 
    0x1333: v1333 = MLOAD v1331(0x40)
    0x1336: v1336 = SUB v132d, v1333
    0x1338: LOG3 v1333, v1336, v1302(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1301, v12ea
    0x1339: v1339(0x1) = CONST 
    0x1343: JUMP v2ec(0x33f)

    Begin block 0x33f
    prev=[0x1253], succ=[]
    =================================
    0x340: v340(0x40) = CONST 
    0x342: v342 = MLOAD v340(0x40)
    0x345: v345 = ISZERO v1339(0x1)
    0x346: v346 = ISZERO v345
    0x347: v347 = ISZERO v346
    0x348: v348 = ISZERO v347
    0x34a: MSTORE v342, v348
    0x34b: v34b(0x20) = CONST 
    0x34d: v34d = ADD v34b(0x20), v342
    0x351: v351(0x40) = CONST 
    0x353: v353 = MLOAD v351(0x40)
    0x356: v356 = SUB v34d, v353
    0x358: RETURN v353, v356

}

function decimals()() public {
    Begin block 0x359
    prev=[], succ=[0x360, 0x364]
    =================================
    0x35a: v35a = CALLVALUE 
    0x35b: v35b = ISZERO v35a
    0x35c: v35c(0x364) = CONST 
    0x35f: JUMPI v35c(0x364), v35b

    Begin block 0x360
    prev=[0x359], succ=[]
    =================================
    0x360: v360(0x0) = CONST 
    0x363: REVERT v360(0x0), v360(0x0)

    Begin block 0x364
    prev=[0x359], succ=[0x1344]
    =================================
    0x365: v365(0x36c) = CONST 
    0x368: v368(0x1344) = CONST 
    0x36b: JUMP v368(0x1344)

    Begin block 0x1344
    prev=[0x364], succ=[0x36c]
    =================================
    0x1345: v1345(0x3) = CONST 
    0x1347: v1347(0x0) = CONST 
    0x134a: v134a = SLOAD v1345(0x3)
    0x134c: v134c(0x100) = CONST 
    0x134f: v134f(0x1) = EXP v134c(0x100), v1347(0x0)
    0x1351: v1351 = DIV v134a, v134f(0x1)
    0x1352: v1352(0xff) = CONST 
    0x1354: v1354 = AND v1352(0xff), v1351
    0x1356: JUMP v365(0x36c)

    Begin block 0x36c
    prev=[0x1344], succ=[]
    =================================
    0x36d: v36d(0x40) = CONST 
    0x36f: v36f = MLOAD v36d(0x40)
    0x372: v372(0xff) = CONST 
    0x374: v374 = AND v372(0xff), v1354
    0x375: v375(0xff) = CONST 
    0x377: v377 = AND v375(0xff), v374
    0x379: MSTORE v36f, v377
    0x37a: v37a(0x20) = CONST 
    0x37c: v37c = ADD v37a(0x20), v36f
    0x380: v380(0x40) = CONST 
    0x382: v382 = MLOAD v380(0x40)
    0x385: v385 = SUB v37c, v382
    0x387: RETURN v382, v385

}

function endTime()() public {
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
    prev=[0x388], succ=[0x1357]
    =================================
    0x394: v394(0x39b) = CONST 
    0x397: v397(0x1357) = CONST 
    0x39a: JUMP v397(0x1357)

    Begin block 0x1357
    prev=[0x393], succ=[0x39b]
    =================================
    0x1358: v1358(0x7) = CONST 
    0x135a: v135a = SLOAD v1358(0x7)
    0x135c: JUMP v394(0x39b)

    Begin block 0x39b
    prev=[0x1357], succ=[]
    =================================
    0x39c: v39c(0x40) = CONST 
    0x39e: v39e = MLOAD v39c(0x40)
    0x3a2: MSTORE v39e, v135a
    0x3a3: v3a3(0x20) = CONST 
    0x3a5: v3a5 = ADD v3a3(0x20), v39e
    0x3a9: v3a9(0x40) = CONST 
    0x3ab: v3ab = MLOAD v3a9(0x40)
    0x3ae: v3ae = SUB v3a5, v3ab
    0x3b0: RETURN v3ab, v3ae

}

function cap()() public {
    Begin block 0x3b1
    prev=[], succ=[0x3b8, 0x3bc]
    =================================
    0x3b2: v3b2 = CALLVALUE 
    0x3b3: v3b3 = ISZERO v3b2
    0x3b4: v3b4(0x3bc) = CONST 
    0x3b7: JUMPI v3b4(0x3bc), v3b3

    Begin block 0x3b8
    prev=[0x3b1], succ=[]
    =================================
    0x3b8: v3b8(0x0) = CONST 
    0x3bb: REVERT v3b8(0x0), v3b8(0x0)

    Begin block 0x3bc
    prev=[0x3b1], succ=[0x135d]
    =================================
    0x3bd: v3bd(0x3c4) = CONST 
    0x3c0: v3c0(0x135d) = CONST 
    0x3c3: JUMP v3c0(0x135d)

    Begin block 0x135d
    prev=[0x3bc], succ=[0x3c4]
    =================================
    0x135e: v135e(0xc) = CONST 
    0x1360: v1360 = SLOAD v135e(0xc)
    0x1362: JUMP v3bd(0x3c4)

    Begin block 0x3c4
    prev=[0x135d], succ=[]
    =================================
    0x3c5: v3c5(0x40) = CONST 
    0x3c7: v3c7 = MLOAD v3c5(0x40)
    0x3cb: MSTORE v3c7, v1360
    0x3cc: v3cc(0x20) = CONST 
    0x3ce: v3ce = ADD v3cc(0x20), v3c7
    0x3d2: v3d2(0x40) = CONST 
    0x3d4: v3d4 = MLOAD v3d2(0x40)
    0x3d7: v3d7 = SUB v3ce, v3d4
    0x3d9: RETURN v3d4, v3d7

}

function unpause()() public {
    Begin block 0x3da
    prev=[], succ=[0x3e1, 0x3e5]
    =================================
    0x3db: v3db = CALLVALUE 
    0x3dc: v3dc = ISZERO v3db
    0x3dd: v3dd(0x3e5) = CONST 
    0x3e0: JUMPI v3dd(0x3e5), v3dc

    Begin block 0x3e1
    prev=[0x3da], succ=[]
    =================================
    0x3e1: v3e1(0x0) = CONST 
    0x3e4: REVERT v3e1(0x0), v3e1(0x0)

    Begin block 0x3e5
    prev=[0x3da], succ=[0x1363]
    =================================
    0x3e6: v3e6(0x3ed) = CONST 
    0x3e9: v3e9(0x1363) = CONST 
    0x3ec: JUMP v3e9(0x1363)

    Begin block 0x1363
    prev=[0x3e5], succ=[0x13bb, 0x13bf]
    =================================
    0x1364: v1364(0x3) = CONST 
    0x1366: v1366(0x1) = CONST 
    0x1369: v1369 = SLOAD v1364(0x3)
    0x136b: v136b(0x100) = CONST 
    0x136e: v136e(0x100) = EXP v136b(0x100), v1366(0x1)
    0x1370: v1370 = DIV v1369, v136e(0x100)
    0x1371: v1371(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1386: v1386 = AND v1371(0xffffffffffffffffffffffffffffffffffffffff), v1370
    0x1387: v1387(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139c: v139c = AND v1387(0xffffffffffffffffffffffffffffffffffffffff), v1386
    0x139d: v139d = CALLER 
    0x139e: v139e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b3: v13b3 = AND v139e(0xffffffffffffffffffffffffffffffffffffffff), v139d
    0x13b4: v13b4 = EQ v13b3, v139c
    0x13b5: v13b5 = ISZERO v13b4
    0x13b6: v13b6 = ISZERO v13b5
    0x13b7: v13b7(0x13bf) = CONST 
    0x13ba: JUMPI v13b7(0x13bf), v13b6

    Begin block 0x13bb
    prev=[0x1363], succ=[]
    =================================
    0x13bb: v13bb(0x0) = CONST 
    0x13be: REVERT v13bb(0x0), v13bb(0x0)

    Begin block 0x13bf
    prev=[0x1363], succ=[0x13d6, 0x13da]
    =================================
    0x13c0: v13c0(0xa) = CONST 
    0x13c2: v13c2(0x0) = CONST 
    0x13c5: v13c5 = SLOAD v13c0(0xa)
    0x13c7: v13c7(0x100) = CONST 
    0x13ca: v13ca(0x1) = EXP v13c7(0x100), v13c2(0x0)
    0x13cc: v13cc = DIV v13c5, v13ca(0x1)
    0x13cd: v13cd(0xff) = CONST 
    0x13cf: v13cf = AND v13cd(0xff), v13cc
    0x13d0: v13d0 = ISZERO v13cf
    0x13d1: v13d1 = ISZERO v13d0
    0x13d2: v13d2(0x13da) = CONST 
    0x13d5: JUMPI v13d2(0x13da), v13d1

    Begin block 0x13d6
    prev=[0x13bf], succ=[]
    =================================
    0x13d6: v13d6(0x0) = CONST 
    0x13d9: REVERT v13d6(0x0), v13d6(0x0)

    Begin block 0x13da
    prev=[0x13bf], succ=[0x3ed]
    =================================
    0x13db: v13db(0x0) = CONST 
    0x13dd: v13dd(0xa) = CONST 
    0x13df: v13df(0x0) = CONST 
    0x13e1: v13e1(0x100) = CONST 
    0x13e4: v13e4(0x1) = EXP v13e1(0x100), v13df(0x0)
    0x13e6: v13e6 = SLOAD v13dd(0xa)
    0x13e8: v13e8(0xff) = CONST 
    0x13ea: v13ea(0xff) = MUL v13e8(0xff), v13e4(0x1)
    0x13eb: v13eb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v13ea(0xff)
    0x13ec: v13ec = AND v13eb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v13e6
    0x13ef: v13ef(0x1) = ISZERO v13db(0x0)
    0x13f0: v13f0(0x0) = ISZERO v13ef(0x1)
    0x13f1: v13f1(0x0) = MUL v13f0(0x0), v13e4(0x1)
    0x13f2: v13f2 = OR v13f1(0x0), v13ec
    0x13f4: SSTORE v13dd(0xa), v13f2
    0x13f6: v13f6(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33) = CONST 
    0x1417: v1417(0x40) = CONST 
    0x1419: v1419 = MLOAD v1417(0x40)
    0x141a: v141a(0x40) = CONST 
    0x141c: v141c = MLOAD v141a(0x40)
    0x141f: v141f = SUB v1419, v141c
    0x1421: LOG1 v141c, v141f, v13f6(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33)
    0x1422: JUMP v3e6(0x3ed)

    Begin block 0x3ed
    prev=[0x13da], succ=[]
    =================================
    0x3ee: STOP 

}

function weiRaised()() public {
    Begin block 0x3ef
    prev=[], succ=[0x3f6, 0x3fa]
    =================================
    0x3f0: v3f0 = CALLVALUE 
    0x3f1: v3f1 = ISZERO v3f0
    0x3f2: v3f2(0x3fa) = CONST 
    0x3f5: JUMPI v3f2(0x3fa), v3f1

    Begin block 0x3f6
    prev=[0x3ef], succ=[]
    =================================
    0x3f6: v3f6(0x0) = CONST 
    0x3f9: REVERT v3f6(0x0), v3f6(0x0)

    Begin block 0x3fa
    prev=[0x3ef], succ=[0x1423]
    =================================
    0x3fb: v3fb(0x402) = CONST 
    0x3fe: v3fe(0x1423) = CONST 
    0x401: JUMP v3fe(0x1423)

    Begin block 0x1423
    prev=[0x3fa], succ=[0x402]
    =================================
    0x1424: v1424(0x9) = CONST 
    0x1426: v1426 = SLOAD v1424(0x9)
    0x1428: JUMP v3fb(0x402)

    Begin block 0x402
    prev=[0x1423], succ=[]
    =================================
    0x403: v403(0x40) = CONST 
    0x405: v405 = MLOAD v403(0x40)
    0x409: MSTORE v405, v1426
    0x40a: v40a(0x20) = CONST 
    0x40c: v40c = ADD v40a(0x20), v405
    0x410: v410(0x40) = CONST 
    0x412: v412 = MLOAD v410(0x40)
    0x415: v415 = SUB v40c, v412
    0x417: RETURN v412, v415

}

function mint(address,uint256)() public {
    Begin block 0x418
    prev=[], succ=[0x41f, 0x423]
    =================================
    0x419: v419 = CALLVALUE 
    0x41a: v41a = ISZERO v419
    0x41b: v41b(0x423) = CONST 
    0x41e: JUMPI v41b(0x423), v41a

    Begin block 0x41f
    prev=[0x418], succ=[]
    =================================
    0x41f: v41f(0x0) = CONST 
    0x422: REVERT v41f(0x0), v41f(0x0)

    Begin block 0x423
    prev=[0x418], succ=[0x1429]
    =================================
    0x424: v424(0x458) = CONST 
    0x427: v427(0x4) = CONST 
    0x42b: v42b = CALLDATALOAD v427(0x4)
    0x42c: v42c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x441: v441 = AND v42c(0xffffffffffffffffffffffffffffffffffffffff), v42b
    0x443: v443(0x20) = CONST 
    0x445: v445(0x24) = ADD v443(0x20), v427(0x4)
    0x44a: v44a = CALLDATALOAD v445(0x24)
    0x44c: v44c(0x20) = CONST 
    0x44e: v44e(0x44) = ADD v44c(0x20), v445(0x24)
    0x454: v454(0x1429) = CONST 
    0x457: JUMP v454(0x1429)

    Begin block 0x1429
    prev=[0x423], succ=[0x1483, 0x1487]
    =================================
    0x142a: v142a(0x0) = CONST 
    0x142c: v142c(0x3) = CONST 
    0x142e: v142e(0x1) = CONST 
    0x1431: v1431 = SLOAD v142c(0x3)
    0x1433: v1433(0x100) = CONST 
    0x1436: v1436(0x100) = EXP v1433(0x100), v142e(0x1)
    0x1438: v1438 = DIV v1431, v1436(0x100)
    0x1439: v1439(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x144e: v144e = AND v1439(0xffffffffffffffffffffffffffffffffffffffff), v1438
    0x144f: v144f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1464: v1464 = AND v144f(0xffffffffffffffffffffffffffffffffffffffff), v144e
    0x1465: v1465 = CALLER 
    0x1466: v1466(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x147b: v147b = AND v1466(0xffffffffffffffffffffffffffffffffffffffff), v1465
    0x147c: v147c = EQ v147b, v1464
    0x147d: v147d = ISZERO v147c
    0x147e: v147e = ISZERO v147d
    0x147f: v147f(0x1487) = CONST 
    0x1482: JUMPI v147f(0x1487), v147e

    Begin block 0x1483
    prev=[0x1429], succ=[]
    =================================
    0x1483: v1483(0x0) = CONST 
    0x1486: REVERT v1483(0x0), v1483(0x0)

    Begin block 0x1487
    prev=[0x1429], succ=[0x149c]
    =================================
    0x1488: v1488(0x149c) = CONST 
    0x148c: v148c(0x2) = CONST 
    0x148e: v148e = SLOAD v148c(0x2)
    0x148f: v148f(0x24c5) = CONST 
    0x1495: v1495(0xffffffff) = CONST 
    0x149a: v149a(0x24c5) = AND v1495(0xffffffff), v148f(0x24c5)
    0x149b: v149b_0 = CALLPRIVATE v149a(0x24c5), v44a, v148e, v1488(0x149c)

    Begin block 0x149c
    prev=[0x1487], succ=[0x14f4]
    =================================
    0x149d: v149d(0x2) = CONST 
    0x14a1: SSTORE v149d(0x2), v149b_0
    0x14a3: v14a3(0x14f4) = CONST 
    0x14a7: v14a7(0x4) = CONST 
    0x14a9: v14a9(0x0) = CONST 
    0x14ac: v14ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c1: v14c1 = AND v14ac(0xffffffffffffffffffffffffffffffffffffffff), v441
    0x14c2: v14c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14d7: v14d7 = AND v14c2(0xffffffffffffffffffffffffffffffffffffffff), v14c1
    0x14d9: MSTORE v14a9(0x0), v14d7
    0x14da: v14da(0x20) = CONST 
    0x14dc: v14dc(0x20) = ADD v14da(0x20), v14a9(0x0)
    0x14df: MSTORE v14dc(0x20), v14a7(0x4)
    0x14e0: v14e0(0x20) = CONST 
    0x14e2: v14e2(0x40) = ADD v14e0(0x20), v14dc(0x20)
    0x14e3: v14e3(0x0) = CONST 
    0x14e5: v14e5 = SHA3 v14e3(0x0), v14e2(0x40)
    0x14e6: v14e6 = SLOAD v14e5
    0x14e7: v14e7(0x24c5) = CONST 
    0x14ed: v14ed(0xffffffff) = CONST 
    0x14f2: v14f2(0x24c5) = AND v14ed(0xffffffff), v14e7(0x24c5)
    0x14f3: v14f3_0 = CALLPRIVATE v14f2(0x24c5), v44a, v14e6, v14a3(0x14f4)

    Begin block 0x14f4
    prev=[0x149c], succ=[0x458]
    =================================
    0x14f5: v14f5(0x4) = CONST 
    0x14f7: v14f7(0x0) = CONST 
    0x14fa: v14fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x150f: v150f = AND v14fa(0xffffffffffffffffffffffffffffffffffffffff), v441
    0x1510: v1510(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1525: v1525 = AND v1510(0xffffffffffffffffffffffffffffffffffffffff), v150f
    0x1527: MSTORE v14f7(0x0), v1525
    0x1528: v1528(0x20) = CONST 
    0x152a: v152a(0x20) = ADD v1528(0x20), v14f7(0x0)
    0x152d: MSTORE v152a(0x20), v14f5(0x4)
    0x152e: v152e(0x20) = CONST 
    0x1530: v1530(0x40) = ADD v152e(0x20), v152a(0x20)
    0x1531: v1531(0x0) = CONST 
    0x1533: v1533 = SHA3 v1531(0x0), v1530(0x40)
    0x1536: SSTORE v1533, v14f3_0
    0x1539: v1539(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x154e: v154e = AND v1539(0xffffffffffffffffffffffffffffffffffffffff), v441
    0x154f: v154f(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885) = CONST 
    0x1571: v1571(0x40) = CONST 
    0x1573: v1573 = MLOAD v1571(0x40)
    0x1577: MSTORE v1573, v44a
    0x1578: v1578(0x20) = CONST 
    0x157a: v157a = ADD v1578(0x20), v1573
    0x157e: v157e(0x40) = CONST 
    0x1580: v1580 = MLOAD v157e(0x40)
    0x1583: v1583 = SUB v157a, v1580
    0x1585: LOG2 v1580, v1583, v154f(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885), v154e
    0x1587: v1587(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159c: v159c = AND v1587(0xffffffffffffffffffffffffffffffffffffffff), v441
    0x159d: v159d(0x0) = CONST 
    0x159f: v159f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x15c1: v15c1(0x40) = CONST 
    0x15c3: v15c3 = MLOAD v15c1(0x40)
    0x15c7: MSTORE v15c3, v44a
    0x15c8: v15c8(0x20) = CONST 
    0x15ca: v15ca = ADD v15c8(0x20), v15c3
    0x15ce: v15ce(0x40) = CONST 
    0x15d0: v15d0 = MLOAD v15ce(0x40)
    0x15d3: v15d3 = SUB v15ca, v15d0
    0x15d5: LOG3 v15d0, v15d3, v159f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v159d(0x0), v159c
    0x15d6: v15d6(0x1) = CONST 
    0x15de: JUMP v424(0x458)

    Begin block 0x458
    prev=[0x14f4], succ=[]
    =================================
    0x459: v459(0x40) = CONST 
    0x45b: v45b = MLOAD v459(0x40)
    0x45e: v45e = ISZERO v15d6(0x1)
    0x45f: v45f = ISZERO v45e
    0x460: v460 = ISZERO v45f
    0x461: v461 = ISZERO v460
    0x463: MSTORE v45b, v461
    0x464: v464(0x20) = CONST 
    0x466: v466 = ADD v464(0x20), v45b
    0x46a: v46a(0x40) = CONST 
    0x46c: v46c = MLOAD v46a(0x40)
    0x46f: v46f = SUB v466, v46c
    0x471: RETURN v46c, v46f

}

function withdrawToAdress(address,uint256)() public {
    Begin block 0x472
    prev=[], succ=[0x479, 0x47d]
    =================================
    0x473: v473 = CALLVALUE 
    0x474: v474 = ISZERO v473
    0x475: v475(0x47d) = CONST 
    0x478: JUMPI v475(0x47d), v474

    Begin block 0x479
    prev=[0x472], succ=[]
    =================================
    0x479: v479(0x0) = CONST 
    0x47c: REVERT v479(0x0), v479(0x0)

    Begin block 0x47d
    prev=[0x472], succ=[0x4b2]
    =================================
    0x47e: v47e(0x4b2) = CONST 
    0x481: v481(0x4) = CONST 
    0x485: v485 = CALLDATALOAD v481(0x4)
    0x486: v486(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x49b: v49b = AND v486(0xffffffffffffffffffffffffffffffffffffffff), v485
    0x49d: v49d(0x20) = CONST 
    0x49f: v49f(0x24) = ADD v49d(0x20), v481(0x4)
    0x4a4: v4a4 = CALLDATALOAD v49f(0x24)
    0x4a6: v4a6(0x20) = CONST 
    0x4a8: v4a8(0x44) = ADD v4a6(0x20), v49f(0x24)
    0x4ae: v4ae(0x15df) = CONST 
    0x4b1: CALLPRIVATE v4ae(0x15df), v4a4, v49b, v47e(0x4b2)

    Begin block 0x4b2
    prev=[0x47d], succ=[]
    =================================
    0x4b3: STOP 

}

function paused()() public {
    Begin block 0x4b4
    prev=[], succ=[0x4bb, 0x4bf]
    =================================
    0x4b5: v4b5 = CALLVALUE 
    0x4b6: v4b6 = ISZERO v4b5
    0x4b7: v4b7(0x4bf) = CONST 
    0x4ba: JUMPI v4b7(0x4bf), v4b6

    Begin block 0x4bb
    prev=[0x4b4], succ=[]
    =================================
    0x4bb: v4bb(0x0) = CONST 
    0x4be: REVERT v4bb(0x0), v4bb(0x0)

    Begin block 0x4bf
    prev=[0x4b4], succ=[0x16e1]
    =================================
    0x4c0: v4c0(0x4c7) = CONST 
    0x4c3: v4c3(0x16e1) = CONST 
    0x4c6: JUMP v4c3(0x16e1)

    Begin block 0x16e1
    prev=[0x4bf], succ=[0x4c7]
    =================================
    0x16e2: v16e2(0xa) = CONST 
    0x16e4: v16e4(0x0) = CONST 
    0x16e7: v16e7 = SLOAD v16e2(0xa)
    0x16e9: v16e9(0x100) = CONST 
    0x16ec: v16ec(0x1) = EXP v16e9(0x100), v16e4(0x0)
    0x16ee: v16ee = DIV v16e7, v16ec(0x1)
    0x16ef: v16ef(0xff) = CONST 
    0x16f1: v16f1 = AND v16ef(0xff), v16ee
    0x16f3: JUMP v4c0(0x4c7)

    Begin block 0x4c7
    prev=[0x16e1], succ=[]
    =================================
    0x4c8: v4c8(0x40) = CONST 
    0x4ca: v4ca = MLOAD v4c8(0x40)
    0x4cd: v4cd = ISZERO v16f1
    0x4ce: v4ce = ISZERO v4cd
    0x4cf: v4cf = ISZERO v4ce
    0x4d0: v4d0 = ISZERO v4cf
    0x4d2: MSTORE v4ca, v4d0
    0x4d3: v4d3(0x20) = CONST 
    0x4d5: v4d5 = ADD v4d3(0x20), v4ca
    0x4d9: v4d9(0x40) = CONST 
    0x4db: v4db = MLOAD v4d9(0x40)
    0x4de: v4de = SUB v4d5, v4db
    0x4e0: RETURN v4db, v4de

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x4e1
    prev=[], succ=[0x4e8, 0x4ec]
    =================================
    0x4e2: v4e2 = CALLVALUE 
    0x4e3: v4e3 = ISZERO v4e2
    0x4e4: v4e4(0x4ec) = CONST 
    0x4e7: JUMPI v4e4(0x4ec), v4e3

    Begin block 0x4e8
    prev=[0x4e1], succ=[]
    =================================
    0x4e8: v4e8(0x0) = CONST 
    0x4eb: REVERT v4e8(0x0), v4e8(0x0)

    Begin block 0x4ec
    prev=[0x4e1], succ=[0x16f4]
    =================================
    0x4ed: v4ed(0x521) = CONST 
    0x4f0: v4f0(0x4) = CONST 
    0x4f4: v4f4 = CALLDATALOAD v4f0(0x4)
    0x4f5: v4f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50a: v50a = AND v4f5(0xffffffffffffffffffffffffffffffffffffffff), v4f4
    0x50c: v50c(0x20) = CONST 
    0x50e: v50e(0x24) = ADD v50c(0x20), v4f0(0x4)
    0x513: v513 = CALLDATALOAD v50e(0x24)
    0x515: v515(0x20) = CONST 
    0x517: v517(0x44) = ADD v515(0x20), v50e(0x24)
    0x51d: v51d(0x16f4) = CONST 
    0x520: JUMP v51d(0x16f4)

    Begin block 0x16f4
    prev=[0x4ec], succ=[0x170f, 0x1713]
    =================================
    0x16f5: v16f5(0x0) = CONST 
    0x16f8: v16f8(0xa) = CONST 
    0x16fa: v16fa(0x0) = CONST 
    0x16fd: v16fd = SLOAD v16f8(0xa)
    0x16ff: v16ff(0x100) = CONST 
    0x1702: v1702(0x1) = EXP v16ff(0x100), v16fa(0x0)
    0x1704: v1704 = DIV v16fd, v1702(0x1)
    0x1705: v1705(0xff) = CONST 
    0x1707: v1707 = AND v1705(0xff), v1704
    0x1708: v1708 = ISZERO v1707
    0x1709: v1709 = ISZERO v1708
    0x170a: v170a = ISZERO v1709
    0x170b: v170b(0x1713) = CONST 
    0x170e: JUMPI v170b(0x1713), v170a

    Begin block 0x170f
    prev=[0x16f4], succ=[]
    =================================
    0x170f: v170f(0x0) = CONST 
    0x1712: REVERT v170f(0x0), v170f(0x0)

    Begin block 0x1713
    prev=[0x16f4], succ=[0x179b, 0x1821]
    =================================
    0x1714: v1714(0x5) = CONST 
    0x1716: v1716(0x0) = CONST 
    0x1718: v1718 = CALLER 
    0x1719: v1719(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x172e: v172e = AND v1719(0xffffffffffffffffffffffffffffffffffffffff), v1718
    0x172f: v172f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1744: v1744 = AND v172f(0xffffffffffffffffffffffffffffffffffffffff), v172e
    0x1746: MSTORE v1716(0x0), v1744
    0x1747: v1747(0x20) = CONST 
    0x1749: v1749(0x20) = ADD v1747(0x20), v1716(0x0)
    0x174c: MSTORE v1749(0x20), v1714(0x5)
    0x174d: v174d(0x20) = CONST 
    0x174f: v174f(0x40) = ADD v174d(0x20), v1749(0x20)
    0x1750: v1750(0x0) = CONST 
    0x1752: v1752 = SHA3 v1750(0x0), v174f(0x40)
    0x1753: v1753(0x0) = CONST 
    0x1756: v1756(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176b: v176b = AND v1756(0xffffffffffffffffffffffffffffffffffffffff), v50a
    0x176c: v176c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1781: v1781 = AND v176c(0xffffffffffffffffffffffffffffffffffffffff), v176b
    0x1783: MSTORE v1753(0x0), v1781
    0x1784: v1784(0x20) = CONST 
    0x1786: v1786(0x20) = ADD v1784(0x20), v1753(0x0)
    0x1789: MSTORE v1786(0x20), v1752
    0x178a: v178a(0x20) = CONST 
    0x178c: v178c(0x40) = ADD v178a(0x20), v1786(0x20)
    0x178d: v178d(0x0) = CONST 
    0x178f: v178f = SHA3 v178d(0x0), v178c(0x40)
    0x1790: v1790 = SLOAD v178f
    0x1795: v1795 = GT v513, v1790
    0x1796: v1796 = ISZERO v1795
    0x1797: v1797(0x1821) = CONST 
    0x179a: JUMPI v1797(0x1821), v1796

    Begin block 0x179b
    prev=[0x1713], succ=[0x18b5]
    =================================
    0x179b: v179b(0x0) = CONST 
    0x179d: v179d(0x5) = CONST 
    0x179f: v179f(0x0) = CONST 
    0x17a1: v17a1 = CALLER 
    0x17a2: v17a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17b7: v17b7 = AND v17a2(0xffffffffffffffffffffffffffffffffffffffff), v17a1
    0x17b8: v17b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17cd: v17cd = AND v17b8(0xffffffffffffffffffffffffffffffffffffffff), v17b7
    0x17cf: MSTORE v179f(0x0), v17cd
    0x17d0: v17d0(0x20) = CONST 
    0x17d2: v17d2(0x20) = ADD v17d0(0x20), v179f(0x0)
    0x17d5: MSTORE v17d2(0x20), v179d(0x5)
    0x17d6: v17d6(0x20) = CONST 
    0x17d8: v17d8(0x40) = ADD v17d6(0x20), v17d2(0x20)
    0x17d9: v17d9(0x0) = CONST 
    0x17db: v17db = SHA3 v17d9(0x0), v17d8(0x40)
    0x17dc: v17dc(0x0) = CONST 
    0x17df: v17df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17f4: v17f4 = AND v17df(0xffffffffffffffffffffffffffffffffffffffff), v50a
    0x17f5: v17f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x180a: v180a = AND v17f5(0xffffffffffffffffffffffffffffffffffffffff), v17f4
    0x180c: MSTORE v17dc(0x0), v180a
    0x180d: v180d(0x20) = CONST 
    0x180f: v180f(0x20) = ADD v180d(0x20), v17dc(0x0)
    0x1812: MSTORE v180f(0x20), v17db
    0x1813: v1813(0x20) = CONST 
    0x1815: v1815(0x40) = ADD v1813(0x20), v180f(0x20)
    0x1816: v1816(0x0) = CONST 
    0x1818: v1818 = SHA3 v1816(0x0), v1815(0x40)
    0x181b: SSTORE v1818, v179b(0x0)
    0x181d: v181d(0x18b5) = CONST 
    0x1820: JUMP v181d(0x18b5)

    Begin block 0x18b5
    prev=[0x179b, 0x1834], succ=[0x521]
    =================================
    0x18b7: v18b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18cc: v18cc = AND v18b7(0xffffffffffffffffffffffffffffffffffffffff), v50a
    0x18cd: v18cd = CALLER 
    0x18ce: v18ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18e3: v18e3 = AND v18ce(0xffffffffffffffffffffffffffffffffffffffff), v18cd
    0x18e4: v18e4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1905: v1905(0x5) = CONST 
    0x1907: v1907(0x0) = CONST 
    0x1909: v1909 = CALLER 
    0x190a: v190a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x191f: v191f = AND v190a(0xffffffffffffffffffffffffffffffffffffffff), v1909
    0x1920: v1920(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1935: v1935 = AND v1920(0xffffffffffffffffffffffffffffffffffffffff), v191f
    0x1937: MSTORE v1907(0x0), v1935
    0x1938: v1938(0x20) = CONST 
    0x193a: v193a(0x20) = ADD v1938(0x20), v1907(0x0)
    0x193d: MSTORE v193a(0x20), v1905(0x5)
    0x193e: v193e(0x20) = CONST 
    0x1940: v1940(0x40) = ADD v193e(0x20), v193a(0x20)
    0x1941: v1941(0x0) = CONST 
    0x1943: v1943 = SHA3 v1941(0x0), v1940(0x40)
    0x1944: v1944(0x0) = CONST 
    0x1947: v1947(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x195c: v195c = AND v1947(0xffffffffffffffffffffffffffffffffffffffff), v50a
    0x195d: v195d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1972: v1972 = AND v195d(0xffffffffffffffffffffffffffffffffffffffff), v195c
    0x1974: MSTORE v1944(0x0), v1972
    0x1975: v1975(0x20) = CONST 
    0x1977: v1977(0x20) = ADD v1975(0x20), v1944(0x0)
    0x197a: MSTORE v1977(0x20), v1943
    0x197b: v197b(0x20) = CONST 
    0x197d: v197d(0x40) = ADD v197b(0x20), v1977(0x20)
    0x197e: v197e(0x0) = CONST 
    0x1980: v1980 = SHA3 v197e(0x0), v197d(0x40)
    0x1981: v1981 = SLOAD v1980
    0x1982: v1982(0x40) = CONST 
    0x1984: v1984 = MLOAD v1982(0x40)
    0x1988: MSTORE v1984, v1981
    0x1989: v1989(0x20) = CONST 
    0x198b: v198b = ADD v1989(0x20), v1984
    0x198f: v198f(0x40) = CONST 
    0x1991: v1991 = MLOAD v198f(0x40)
    0x1994: v1994 = SUB v198b, v1991
    0x1996: LOG3 v1991, v1994, v18e4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v18e3, v18cc
    0x1997: v1997(0x1) = CONST 
    0x19a0: JUMP v4ed(0x521)

    Begin block 0x521
    prev=[0x18b5], succ=[]
    =================================
    0x522: v522(0x40) = CONST 
    0x524: v524 = MLOAD v522(0x40)
    0x527: v527 = ISZERO v1997(0x1)
    0x528: v528 = ISZERO v527
    0x529: v529 = ISZERO v528
    0x52a: v52a = ISZERO v529
    0x52c: MSTORE v524, v52a
    0x52d: v52d(0x20) = CONST 
    0x52f: v52f = ADD v52d(0x20), v524
    0x533: v533(0x40) = CONST 
    0x535: v535 = MLOAD v533(0x40)
    0x538: v538 = SUB v52f, v535
    0x53a: RETURN v535, v538

    Begin block 0x1821
    prev=[0x1713], succ=[0x1834]
    =================================
    0x1822: v1822(0x1834) = CONST 
    0x1827: v1827(0x24e3) = CONST 
    0x182d: v182d(0xffffffff) = CONST 
    0x1832: v1832(0x24e3) = AND v182d(0xffffffff), v1827(0x24e3)
    0x1833: v1833_0 = CALLPRIVATE v1832(0x24e3), v513, v1790, v1822(0x1834)

    Begin block 0x1834
    prev=[0x1821], succ=[0x18b5]
    =================================
    0x1835: v1835(0x5) = CONST 
    0x1837: v1837(0x0) = CONST 
    0x1839: v1839 = CALLER 
    0x183a: v183a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x184f: v184f = AND v183a(0xffffffffffffffffffffffffffffffffffffffff), v1839
    0x1850: v1850(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1865: v1865 = AND v1850(0xffffffffffffffffffffffffffffffffffffffff), v184f
    0x1867: MSTORE v1837(0x0), v1865
    0x1868: v1868(0x20) = CONST 
    0x186a: v186a(0x20) = ADD v1868(0x20), v1837(0x0)
    0x186d: MSTORE v186a(0x20), v1835(0x5)
    0x186e: v186e(0x20) = CONST 
    0x1870: v1870(0x40) = ADD v186e(0x20), v186a(0x20)
    0x1871: v1871(0x0) = CONST 
    0x1873: v1873 = SHA3 v1871(0x0), v1870(0x40)
    0x1874: v1874(0x0) = CONST 
    0x1877: v1877(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x188c: v188c = AND v1877(0xffffffffffffffffffffffffffffffffffffffff), v50a
    0x188d: v188d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a2: v18a2 = AND v188d(0xffffffffffffffffffffffffffffffffffffffff), v188c
    0x18a4: MSTORE v1874(0x0), v18a2
    0x18a5: v18a5(0x20) = CONST 
    0x18a7: v18a7(0x20) = ADD v18a5(0x20), v1874(0x0)
    0x18aa: MSTORE v18a7(0x20), v1873
    0x18ab: v18ab(0x20) = CONST 
    0x18ad: v18ad(0x40) = ADD v18ab(0x20), v18a7(0x20)
    0x18ae: v18ae(0x0) = CONST 
    0x18b0: v18b0 = SHA3 v18ae(0x0), v18ad(0x40)
    0x18b3: SSTORE v18b0, v1833_0
    0x903c: v903c(0x18b5) = CONST 
    0x905c: JUMP v903c(0x18b5)

}

function withdrawToOwner(uint256)() public {
    Begin block 0x53b
    prev=[], succ=[0x542, 0x546]
    =================================
    0x53c: v53c = CALLVALUE 
    0x53d: v53d = ISZERO v53c
    0x53e: v53e(0x546) = CONST 
    0x541: JUMPI v53e(0x546), v53d

    Begin block 0x542
    prev=[0x53b], succ=[]
    =================================
    0x542: v542(0x0) = CONST 
    0x545: REVERT v542(0x0), v542(0x0)

    Begin block 0x546
    prev=[0x53b], succ=[0x55c]
    =================================
    0x547: v547(0x55c) = CONST 
    0x54a: v54a(0x4) = CONST 
    0x54e: v54e = CALLDATALOAD v54a(0x4)
    0x550: v550(0x20) = CONST 
    0x552: v552(0x24) = ADD v550(0x20), v54a(0x4)
    0x558: v558(0x19a1) = CONST 
    0x55b: CALLPRIVATE v558(0x19a1), v54e, v547(0x55c)

    Begin block 0x55c
    prev=[0x546], succ=[]
    =================================
    0x55d: STOP 

}

function balanceOf(address)() public {
    Begin block 0x55e
    prev=[], succ=[0x565, 0x569]
    =================================
    0x55f: v55f = CALLVALUE 
    0x560: v560 = ISZERO v55f
    0x561: v561(0x569) = CONST 
    0x564: JUMPI v561(0x569), v560

    Begin block 0x565
    prev=[0x55e], succ=[]
    =================================
    0x565: v565(0x0) = CONST 
    0x568: REVERT v565(0x0), v565(0x0)

    Begin block 0x569
    prev=[0x55e], succ=[0x1a88]
    =================================
    0x56a: v56a(0x595) = CONST 
    0x56d: v56d(0x4) = CONST 
    0x571: v571 = CALLDATALOAD v56d(0x4)
    0x572: v572(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x587: v587 = AND v572(0xffffffffffffffffffffffffffffffffffffffff), v571
    0x589: v589(0x20) = CONST 
    0x58b: v58b(0x24) = ADD v589(0x20), v56d(0x4)
    0x591: v591(0x1a88) = CONST 
    0x594: JUMP v591(0x1a88)

    Begin block 0x1a88
    prev=[0x569], succ=[0x595]
    =================================
    0x1a89: v1a89(0x0) = CONST 
    0x1a8b: v1a8b(0x4) = CONST 
    0x1a8d: v1a8d(0x0) = CONST 
    0x1a90: v1a90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aa5: v1aa5 = AND v1a90(0xffffffffffffffffffffffffffffffffffffffff), v587
    0x1aa6: v1aa6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1abb: v1abb = AND v1aa6(0xffffffffffffffffffffffffffffffffffffffff), v1aa5
    0x1abd: MSTORE v1a8d(0x0), v1abb
    0x1abe: v1abe(0x20) = CONST 
    0x1ac0: v1ac0(0x20) = ADD v1abe(0x20), v1a8d(0x0)
    0x1ac3: MSTORE v1ac0(0x20), v1a8b(0x4)
    0x1ac4: v1ac4(0x20) = CONST 
    0x1ac6: v1ac6(0x40) = ADD v1ac4(0x20), v1ac0(0x20)
    0x1ac7: v1ac7(0x0) = CONST 
    0x1ac9: v1ac9 = SHA3 v1ac7(0x0), v1ac6(0x40)
    0x1aca: v1aca = SLOAD v1ac9
    0x1ad0: JUMP v56a(0x595)

    Begin block 0x595
    prev=[0x1a88], succ=[]
    =================================
    0x596: v596(0x40) = CONST 
    0x598: v598 = MLOAD v596(0x40)
    0x59c: MSTORE v598, v1aca
    0x59d: v59d(0x20) = CONST 
    0x59f: v59f = ADD v59d(0x20), v598
    0x5a3: v5a3(0x40) = CONST 
    0x5a5: v5a5 = MLOAD v5a3(0x40)
    0x5a8: v5a8 = SUB v59f, v5a5
    0x5aa: RETURN v5a5, v5a8

}

function startTime()() public {
    Begin block 0x5ab
    prev=[], succ=[0x5b2, 0x5b6]
    =================================
    0x5ac: v5ac = CALLVALUE 
    0x5ad: v5ad = ISZERO v5ac
    0x5ae: v5ae(0x5b6) = CONST 
    0x5b1: JUMPI v5ae(0x5b6), v5ad

    Begin block 0x5b2
    prev=[0x5ab], succ=[]
    =================================
    0x5b2: v5b2(0x0) = CONST 
    0x5b5: REVERT v5b2(0x0), v5b2(0x0)

    Begin block 0x5b6
    prev=[0x5ab], succ=[0x1ad1]
    =================================
    0x5b7: v5b7(0x5be) = CONST 
    0x5ba: v5ba(0x1ad1) = CONST 
    0x5bd: JUMP v5ba(0x1ad1)

    Begin block 0x1ad1
    prev=[0x5b6], succ=[0x5be]
    =================================
    0x1ad2: v1ad2(0x6) = CONST 
    0x1ad4: v1ad4 = SLOAD v1ad2(0x6)
    0x1ad6: JUMP v5b7(0x5be)

    Begin block 0x5be
    prev=[0x1ad1], succ=[]
    =================================
    0x5bf: v5bf(0x40) = CONST 
    0x5c1: v5c1 = MLOAD v5bf(0x40)
    0x5c5: MSTORE v5c1, v1ad4
    0x5c6: v5c6(0x20) = CONST 
    0x5c8: v5c8 = ADD v5c6(0x20), v5c1
    0x5cc: v5cc(0x40) = CONST 
    0x5ce: v5ce = MLOAD v5cc(0x40)
    0x5d1: v5d1 = SUB v5c8, v5ce
    0x5d3: RETURN v5ce, v5d1

}

function changeCap(uint256)() public {
    Begin block 0x5d4
    prev=[], succ=[0x5db, 0x5df]
    =================================
    0x5d5: v5d5 = CALLVALUE 
    0x5d6: v5d6 = ISZERO v5d5
    0x5d7: v5d7(0x5df) = CONST 
    0x5da: JUMPI v5d7(0x5df), v5d6

    Begin block 0x5db
    prev=[0x5d4], succ=[]
    =================================
    0x5db: v5db(0x0) = CONST 
    0x5de: REVERT v5db(0x0), v5db(0x0)

    Begin block 0x5df
    prev=[0x5d4], succ=[0x1ad7]
    =================================
    0x5e0: v5e0(0x5f5) = CONST 
    0x5e3: v5e3(0x4) = CONST 
    0x5e7: v5e7 = CALLDATALOAD v5e3(0x4)
    0x5e9: v5e9(0x20) = CONST 
    0x5eb: v5eb(0x24) = ADD v5e9(0x20), v5e3(0x4)
    0x5f1: v5f1(0x1ad7) = CONST 
    0x5f4: JUMP v5f1(0x1ad7)

    Begin block 0x1ad7
    prev=[0x5df], succ=[0x1b2f, 0x1b33]
    =================================
    0x1ad8: v1ad8(0x3) = CONST 
    0x1ada: v1ada(0x1) = CONST 
    0x1add: v1add = SLOAD v1ad8(0x3)
    0x1adf: v1adf(0x100) = CONST 
    0x1ae2: v1ae2(0x100) = EXP v1adf(0x100), v1ada(0x1)
    0x1ae4: v1ae4 = DIV v1add, v1ae2(0x100)
    0x1ae5: v1ae5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1afa: v1afa = AND v1ae5(0xffffffffffffffffffffffffffffffffffffffff), v1ae4
    0x1afb: v1afb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b10: v1b10 = AND v1afb(0xffffffffffffffffffffffffffffffffffffffff), v1afa
    0x1b11: v1b11 = CALLER 
    0x1b12: v1b12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b27: v1b27 = AND v1b12(0xffffffffffffffffffffffffffffffffffffffff), v1b11
    0x1b28: v1b28 = EQ v1b27, v1b10
    0x1b29: v1b29 = ISZERO v1b28
    0x1b2a: v1b2a = ISZERO v1b29
    0x1b2b: v1b2b(0x1b33) = CONST 
    0x1b2e: JUMPI v1b2b(0x1b33), v1b2a

    Begin block 0x1b2f
    prev=[0x1ad7], succ=[]
    =================================
    0x1b2f: v1b2f(0x0) = CONST 
    0x1b32: REVERT v1b2f(0x0), v1b2f(0x0)

    Begin block 0x1b33
    prev=[0x1ad7], succ=[0x1b3e, 0x1b42]
    =================================
    0x1b34: v1b34(0x0) = CONST 
    0x1b37: v1b37 = GT v5e7, v1b34(0x0)
    0x1b38: v1b38 = ISZERO v1b37
    0x1b39: v1b39 = ISZERO v1b38
    0x1b3a: v1b3a(0x1b42) = CONST 
    0x1b3d: JUMPI v1b3a(0x1b42), v1b39

    Begin block 0x1b3e
    prev=[0x1b33], succ=[]
    =================================
    0x1b3e: v1b3e(0x0) = CONST 
    0x1b41: REVERT v1b3e(0x0), v1b3e(0x0)

    Begin block 0x1b42
    prev=[0x1b33], succ=[0x5f5]
    =================================
    0x1b44: v1b44(0xc) = CONST 
    0x1b48: SSTORE v1b44(0xc), v5e7
    0x1b4b: JUMP v5e0(0x5f5)

    Begin block 0x5f5
    prev=[0x1b42], succ=[]
    =================================
    0x5f6: STOP 

}

function destroy()() public {
    Begin block 0x5f7
    prev=[], succ=[0x5fe, 0x602]
    =================================
    0x5f8: v5f8 = CALLVALUE 
    0x5f9: v5f9 = ISZERO v5f8
    0x5fa: v5fa(0x602) = CONST 
    0x5fd: JUMPI v5fa(0x602), v5f9

    Begin block 0x5fe
    prev=[0x5f7], succ=[]
    =================================
    0x5fe: v5fe(0x0) = CONST 
    0x601: REVERT v5fe(0x0), v5fe(0x0)

    Begin block 0x602
    prev=[0x5f7], succ=[0x1b4c]
    =================================
    0x603: v603(0x60a) = CONST 
    0x606: v606(0x1b4c) = CONST 
    0x609: JUMP v606(0x1b4c)

    Begin block 0x1b4c
    prev=[0x602], succ=[0x1ba4, 0x1ba8]
    =================================
    0x1b4d: v1b4d(0x3) = CONST 
    0x1b4f: v1b4f(0x1) = CONST 
    0x1b52: v1b52 = SLOAD v1b4d(0x3)
    0x1b54: v1b54(0x100) = CONST 
    0x1b57: v1b57(0x100) = EXP v1b54(0x100), v1b4f(0x1)
    0x1b59: v1b59 = DIV v1b52, v1b57(0x100)
    0x1b5a: v1b5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b6f: v1b6f = AND v1b5a(0xffffffffffffffffffffffffffffffffffffffff), v1b59
    0x1b70: v1b70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b85: v1b85 = AND v1b70(0xffffffffffffffffffffffffffffffffffffffff), v1b6f
    0x1b86: v1b86 = CALLER 
    0x1b87: v1b87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b9c: v1b9c = AND v1b87(0xffffffffffffffffffffffffffffffffffffffff), v1b86
    0x1b9d: v1b9d = EQ v1b9c, v1b85
    0x1b9e: v1b9e = ISZERO v1b9d
    0x1b9f: v1b9f = ISZERO v1b9e
    0x1ba0: v1ba0(0x1ba8) = CONST 
    0x1ba3: JUMPI v1ba0(0x1ba8), v1b9f

    Begin block 0x1ba4
    prev=[0x1b4c], succ=[]
    =================================
    0x1ba4: v1ba4(0x0) = CONST 
    0x1ba7: REVERT v1ba4(0x0), v1ba4(0x0)

    Begin block 0x1ba8
    prev=[0x1b4c], succ=[]
    =================================
    0x1ba9: v1ba9(0x3) = CONST 
    0x1bab: v1bab(0x1) = CONST 
    0x1bae: v1bae = SLOAD v1ba9(0x3)
    0x1bb0: v1bb0(0x100) = CONST 
    0x1bb3: v1bb3(0x100) = EXP v1bb0(0x100), v1bab(0x1)
    0x1bb5: v1bb5 = DIV v1bae, v1bb3(0x100)
    0x1bb6: v1bb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bcb: v1bcb = AND v1bb6(0xffffffffffffffffffffffffffffffffffffffff), v1bb5
    0x1bcc: v1bcc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1be1: v1be1 = AND v1bcc(0xffffffffffffffffffffffffffffffffffffffff), v1bcb
    0x1be2: SELFDESTRUCT v1be1

}

function pause()() public {
    Begin block 0x60c
    prev=[], succ=[0x613, 0x617]
    =================================
    0x60d: v60d = CALLVALUE 
    0x60e: v60e = ISZERO v60d
    0x60f: v60f(0x617) = CONST 
    0x612: JUMPI v60f(0x617), v60e

    Begin block 0x613
    prev=[0x60c], succ=[]
    =================================
    0x613: v613(0x0) = CONST 
    0x616: REVERT v613(0x0), v613(0x0)

    Begin block 0x617
    prev=[0x60c], succ=[0x1be3]
    =================================
    0x618: v618(0x61f) = CONST 
    0x61b: v61b(0x1be3) = CONST 
    0x61e: JUMP v61b(0x1be3)

    Begin block 0x1be3
    prev=[0x617], succ=[0x1c3b, 0x1c3f]
    =================================
    0x1be4: v1be4(0x3) = CONST 
    0x1be6: v1be6(0x1) = CONST 
    0x1be9: v1be9 = SLOAD v1be4(0x3)
    0x1beb: v1beb(0x100) = CONST 
    0x1bee: v1bee(0x100) = EXP v1beb(0x100), v1be6(0x1)
    0x1bf0: v1bf0 = DIV v1be9, v1bee(0x100)
    0x1bf1: v1bf1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c06: v1c06 = AND v1bf1(0xffffffffffffffffffffffffffffffffffffffff), v1bf0
    0x1c07: v1c07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c1c: v1c1c = AND v1c07(0xffffffffffffffffffffffffffffffffffffffff), v1c06
    0x1c1d: v1c1d = CALLER 
    0x1c1e: v1c1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c33: v1c33 = AND v1c1e(0xffffffffffffffffffffffffffffffffffffffff), v1c1d
    0x1c34: v1c34 = EQ v1c33, v1c1c
    0x1c35: v1c35 = ISZERO v1c34
    0x1c36: v1c36 = ISZERO v1c35
    0x1c37: v1c37(0x1c3f) = CONST 
    0x1c3a: JUMPI v1c37(0x1c3f), v1c36

    Begin block 0x1c3b
    prev=[0x1be3], succ=[]
    =================================
    0x1c3b: v1c3b(0x0) = CONST 
    0x1c3e: REVERT v1c3b(0x0), v1c3b(0x0)

    Begin block 0x1c3f
    prev=[0x1be3], succ=[0x1c57, 0x1c5b]
    =================================
    0x1c40: v1c40(0xa) = CONST 
    0x1c42: v1c42(0x0) = CONST 
    0x1c45: v1c45 = SLOAD v1c40(0xa)
    0x1c47: v1c47(0x100) = CONST 
    0x1c4a: v1c4a(0x1) = EXP v1c47(0x100), v1c42(0x0)
    0x1c4c: v1c4c = DIV v1c45, v1c4a(0x1)
    0x1c4d: v1c4d(0xff) = CONST 
    0x1c4f: v1c4f = AND v1c4d(0xff), v1c4c
    0x1c50: v1c50 = ISZERO v1c4f
    0x1c51: v1c51 = ISZERO v1c50
    0x1c52: v1c52 = ISZERO v1c51
    0x1c53: v1c53(0x1c5b) = CONST 
    0x1c56: JUMPI v1c53(0x1c5b), v1c52

    Begin block 0x1c57
    prev=[0x1c3f], succ=[]
    =================================
    0x1c57: v1c57(0x0) = CONST 
    0x1c5a: REVERT v1c57(0x0), v1c57(0x0)

    Begin block 0x1c5b
    prev=[0x1c3f], succ=[0x61f]
    =================================
    0x1c5c: v1c5c(0x1) = CONST 
    0x1c5e: v1c5e(0xa) = CONST 
    0x1c60: v1c60(0x0) = CONST 
    0x1c62: v1c62(0x100) = CONST 
    0x1c65: v1c65(0x1) = EXP v1c62(0x100), v1c60(0x0)
    0x1c67: v1c67 = SLOAD v1c5e(0xa)
    0x1c69: v1c69(0xff) = CONST 
    0x1c6b: v1c6b(0xff) = MUL v1c69(0xff), v1c65(0x1)
    0x1c6c: v1c6c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1c6b(0xff)
    0x1c6d: v1c6d = AND v1c6c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1c67
    0x1c70: v1c70(0x0) = ISZERO v1c5c(0x1)
    0x1c71: v1c71(0x1) = ISZERO v1c70(0x0)
    0x1c72: v1c72(0x1) = MUL v1c71(0x1), v1c65(0x1)
    0x1c73: v1c73 = OR v1c72(0x1), v1c6d
    0x1c75: SSTORE v1c5e(0xa), v1c73
    0x1c77: v1c77(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625) = CONST 
    0x1c98: v1c98(0x40) = CONST 
    0x1c9a: v1c9a = MLOAD v1c98(0x40)
    0x1c9b: v1c9b(0x40) = CONST 
    0x1c9d: v1c9d = MLOAD v1c9b(0x40)
    0x1ca0: v1ca0 = SUB v1c9a, v1c9d
    0x1ca2: LOG1 v1c9d, v1ca0, v1c77(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625)
    0x1ca3: JUMP v618(0x61f)

    Begin block 0x61f
    prev=[0x1c5b], succ=[]
    =================================
    0x620: STOP 

}

function owner()() public {
    Begin block 0x621
    prev=[], succ=[0x628, 0x62c]
    =================================
    0x622: v622 = CALLVALUE 
    0x623: v623 = ISZERO v622
    0x624: v624(0x62c) = CONST 
    0x627: JUMPI v624(0x62c), v623

    Begin block 0x628
    prev=[0x621], succ=[]
    =================================
    0x628: v628(0x0) = CONST 
    0x62b: REVERT v628(0x0), v628(0x0)

    Begin block 0x62c
    prev=[0x621], succ=[0x1ca4]
    =================================
    0x62d: v62d(0x634) = CONST 
    0x630: v630(0x1ca4) = CONST 
    0x633: JUMP v630(0x1ca4)

    Begin block 0x1ca4
    prev=[0x62c], succ=[0x634]
    =================================
    0x1ca5: v1ca5(0x3) = CONST 
    0x1ca7: v1ca7(0x1) = CONST 
    0x1caa: v1caa = SLOAD v1ca5(0x3)
    0x1cac: v1cac(0x100) = CONST 
    0x1caf: v1caf(0x100) = EXP v1cac(0x100), v1ca7(0x1)
    0x1cb1: v1cb1 = DIV v1caa, v1caf(0x100)
    0x1cb2: v1cb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cc7: v1cc7 = AND v1cb2(0xffffffffffffffffffffffffffffffffffffffff), v1cb1
    0x1cc9: JUMP v62d(0x634)

    Begin block 0x634
    prev=[0x1ca4], succ=[]
    =================================
    0x635: v635(0x40) = CONST 
    0x637: v637 = MLOAD v635(0x40)
    0x63a: v63a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64f: v64f = AND v63a(0xffffffffffffffffffffffffffffffffffffffff), v1cc7
    0x650: v650(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x665: v665 = AND v650(0xffffffffffffffffffffffffffffffffffffffff), v64f
    0x667: MSTORE v637, v665
    0x668: v668(0x20) = CONST 
    0x66a: v66a = ADD v668(0x20), v637
    0x66e: v66e(0x40) = CONST 
    0x670: v670 = MLOAD v66e(0x40)
    0x673: v673 = SUB v66a, v670
    0x675: RETURN v670, v673

}

function symbol()() public {
    Begin block 0x676
    prev=[], succ=[0x67d, 0x681]
    =================================
    0x677: v677 = CALLVALUE 
    0x678: v678 = ISZERO v677
    0x679: v679(0x681) = CONST 
    0x67c: JUMPI v679(0x681), v678

    Begin block 0x67d
    prev=[0x676], succ=[]
    =================================
    0x67d: v67d(0x0) = CONST 
    0x680: REVERT v67d(0x0), v67d(0x0)

    Begin block 0x681
    prev=[0x676], succ=[0x689]
    =================================
    0x682: v682(0x689) = CONST 
    0x685: v685(0x1cca) = CONST 
    0x688: v688_0, v688_1 = CALLPRIVATE v685(0x1cca), v682(0x689)

    Begin block 0x689
    prev=[0x681], succ=[0x6ae]
    =================================
    0x68a: v68a(0x40) = CONST 
    0x68c: v68c = MLOAD v68a(0x40)
    0x68f: v68f(0x20) = CONST 
    0x691: v691 = ADD v68f(0x20), v68c
    0x694: v694 = SUB v691, v68c
    0x696: MSTORE v68c, v694
    0x69a: v69a = MLOAD v688_0
    0x69c: MSTORE v691, v69a
    0x69d: v69d(0x20) = CONST 
    0x69f: v69f = ADD v69d(0x20), v691
    0x6a3: v6a3 = MLOAD v688_0
    0x6a5: v6a5(0x20) = CONST 
    0x6a7: v6a7 = ADD v6a5(0x20), v688_0
    0x6ac: v6ac(0x0) = CONST 
    0x5e3c: v5e3c(0x6ae) = CONST 
    0x5e5c: JUMP v5e3c(0x6ae)

    Begin block 0x6ae
    prev=[0x689, 0x6b7], succ=[0x6b7, 0x6c9]
    =================================
    0x6ae_0x0: v6ae_0 = PHI v6ac(0x0), v6c2
    0x6b1: v6b1 = LT v6ae_0, v6a3
    0x6b2: v6b2 = ISZERO v6b1
    0x6b3: v6b3(0x6c9) = CONST 
    0x6b6: JUMPI v6b3(0x6c9), v6b2

    Begin block 0x6b7
    prev=[0x6ae], succ=[0x6ae]
    =================================
    0x6b7_0x0: v6b7_0 = PHI v6ac(0x0), v6c2
    0x6b9: v6b9 = ADD v6a7, v6b7_0
    0x6ba: v6ba = MLOAD v6b9
    0x6bd: v6bd = ADD v69f, v6b7_0
    0x6be: MSTORE v6bd, v6ba
    0x6bf: v6bf(0x20) = CONST 
    0x6c2: v6c2 = ADD v6b7_0, v6bf(0x20)
    0x6c5: v6c5(0x6ae) = CONST 
    0x6c8: JUMP v6c5(0x6ae)

    Begin block 0x6c9
    prev=[0x6ae], succ=[0x6dd, 0x6f6]
    =================================
    0x6d2: v6d2 = ADD v6a3, v69f
    0x6d4: v6d4(0x1f) = CONST 
    0x6d6: v6d6 = AND v6d4(0x1f), v6a3
    0x6d8: v6d8 = ISZERO v6d6
    0x6d9: v6d9(0x6f6) = CONST 
    0x6dc: JUMPI v6d9(0x6f6), v6d8

    Begin block 0x6dd
    prev=[0x6c9], succ=[0x6f6]
    =================================
    0x6df: v6df = SUB v6d2, v6d6
    0x6e1: v6e1 = MLOAD v6df
    0x6e2: v6e2(0x1) = CONST 
    0x6e5: v6e5(0x20) = CONST 
    0x6e7: v6e7 = SUB v6e5(0x20), v6d6
    0x6e8: v6e8(0x100) = CONST 
    0x6eb: v6eb = EXP v6e8(0x100), v6e7
    0x6ec: v6ec = SUB v6eb, v6e2(0x1)
    0x6ed: v6ed = NOT v6ec
    0x6ee: v6ee = AND v6ed, v6e1
    0x6f0: MSTORE v6df, v6ee
    0x6f1: v6f1(0x20) = CONST 
    0x6f3: v6f3 = ADD v6f1(0x20), v6df
    0x683c: v683c(0x6f6) = CONST 
    0x685c: JUMP v683c(0x6f6)

    Begin block 0x6f6
    prev=[0x6c9, 0x6dd], succ=[]
    =================================
    0x6f6_0x1: v6f6_1 = PHI v6d2, v6f3
    0x6fc: v6fc(0x40) = CONST 
    0x6fe: v6fe = MLOAD v6fc(0x40)
    0x701: v701 = SUB v6f6_1, v6fe
    0x703: RETURN v6fe, v701

}

function price()() public {
    Begin block 0x704
    prev=[], succ=[0x70b, 0x70f]
    =================================
    0x705: v705 = CALLVALUE 
    0x706: v706 = ISZERO v705
    0x707: v707(0x70f) = CONST 
    0x70a: JUMPI v707(0x70f), v706

    Begin block 0x70b
    prev=[0x704], succ=[]
    =================================
    0x70b: v70b(0x0) = CONST 
    0x70e: REVERT v70b(0x0), v70b(0x0)

    Begin block 0x70f
    prev=[0x704], succ=[0x1d68]
    =================================
    0x710: v710(0x717) = CONST 
    0x713: v713(0x1d68) = CONST 
    0x716: JUMP v713(0x1d68)

    Begin block 0x1d68
    prev=[0x70f], succ=[0x717]
    =================================
    0x1d69: v1d69(0x8) = CONST 
    0x1d6b: v1d6b = SLOAD v1d69(0x8)
    0x1d6d: JUMP v710(0x717)

    Begin block 0x717
    prev=[0x1d68], succ=[]
    =================================
    0x718: v718(0x40) = CONST 
    0x71a: v71a = MLOAD v718(0x40)
    0x71e: MSTORE v71a, v1d6b
    0x71f: v71f(0x20) = CONST 
    0x721: v721 = ADD v71f(0x20), v71a
    0x725: v725(0x40) = CONST 
    0x727: v727 = MLOAD v725(0x40)
    0x72a: v72a = SUB v721, v727
    0x72c: RETURN v727, v72a

}

function changePrice(uint256)() public {
    Begin block 0x72d
    prev=[], succ=[0x734, 0x738]
    =================================
    0x72e: v72e = CALLVALUE 
    0x72f: v72f = ISZERO v72e
    0x730: v730(0x738) = CONST 
    0x733: JUMPI v730(0x738), v72f

    Begin block 0x734
    prev=[0x72d], succ=[]
    =================================
    0x734: v734(0x0) = CONST 
    0x737: REVERT v734(0x0), v734(0x0)

    Begin block 0x738
    prev=[0x72d], succ=[0x1d6e]
    =================================
    0x739: v739(0x74e) = CONST 
    0x73c: v73c(0x4) = CONST 
    0x740: v740 = CALLDATALOAD v73c(0x4)
    0x742: v742(0x20) = CONST 
    0x744: v744(0x24) = ADD v742(0x20), v73c(0x4)
    0x74a: v74a(0x1d6e) = CONST 
    0x74d: JUMP v74a(0x1d6e)

    Begin block 0x1d6e
    prev=[0x738], succ=[0x1dc6, 0x1dca]
    =================================
    0x1d6f: v1d6f(0x3) = CONST 
    0x1d71: v1d71(0x1) = CONST 
    0x1d74: v1d74 = SLOAD v1d6f(0x3)
    0x1d76: v1d76(0x100) = CONST 
    0x1d79: v1d79(0x100) = EXP v1d76(0x100), v1d71(0x1)
    0x1d7b: v1d7b = DIV v1d74, v1d79(0x100)
    0x1d7c: v1d7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d91: v1d91 = AND v1d7c(0xffffffffffffffffffffffffffffffffffffffff), v1d7b
    0x1d92: v1d92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1da7: v1da7 = AND v1d92(0xffffffffffffffffffffffffffffffffffffffff), v1d91
    0x1da8: v1da8 = CALLER 
    0x1da9: v1da9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dbe: v1dbe = AND v1da9(0xffffffffffffffffffffffffffffffffffffffff), v1da8
    0x1dbf: v1dbf = EQ v1dbe, v1da7
    0x1dc0: v1dc0 = ISZERO v1dbf
    0x1dc1: v1dc1 = ISZERO v1dc0
    0x1dc2: v1dc2(0x1dca) = CONST 
    0x1dc5: JUMPI v1dc2(0x1dca), v1dc1

    Begin block 0x1dc6
    prev=[0x1d6e], succ=[]
    =================================
    0x1dc6: v1dc6(0x0) = CONST 
    0x1dc9: REVERT v1dc6(0x0), v1dc6(0x0)

    Begin block 0x1dca
    prev=[0x1d6e], succ=[0x74e]
    =================================
    0x1dcc: v1dcc(0x8) = CONST 
    0x1dd0: SSTORE v1dcc(0x8), v740
    0x1dd2: v1dd2(0x63f32f63810afda7c9be9643f9fa73ee3f39a9fd8bb35775a2b0d73e48ed9bed) = CONST 
    0x1df3: v1df3(0x8) = CONST 
    0x1df5: v1df5 = SLOAD v1df3(0x8)
    0x1df6: v1df6(0x40) = CONST 
    0x1df8: v1df8 = MLOAD v1df6(0x40)
    0x1dfc: MSTORE v1df8, v1df5
    0x1dfd: v1dfd(0x20) = CONST 
    0x1dff: v1dff = ADD v1dfd(0x20), v1df8
    0x1e03: v1e03(0x40) = CONST 
    0x1e05: v1e05 = MLOAD v1e03(0x40)
    0x1e08: v1e08 = SUB v1dff, v1e05
    0x1e0a: LOG1 v1e05, v1e08, v1dd2(0x63f32f63810afda7c9be9643f9fa73ee3f39a9fd8bb35775a2b0d73e48ed9bed)
    0x1e0c: JUMP v739(0x74e)

    Begin block 0x74e
    prev=[0x1dca], succ=[]
    =================================
    0x74f: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x750
    prev=[], succ=[0x757, 0x75b]
    =================================
    0x751: v751 = CALLVALUE 
    0x752: v752 = ISZERO v751
    0x753: v753(0x75b) = CONST 
    0x756: JUMPI v753(0x75b), v752

    Begin block 0x757
    prev=[0x750], succ=[]
    =================================
    0x757: v757(0x0) = CONST 
    0x75a: REVERT v757(0x0), v757(0x0)

    Begin block 0x75b
    prev=[0x750], succ=[0x1e0d]
    =================================
    0x75c: v75c(0x790) = CONST 
    0x75f: v75f(0x4) = CONST 
    0x763: v763 = CALLDATALOAD v75f(0x4)
    0x764: v764(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x779: v779 = AND v764(0xffffffffffffffffffffffffffffffffffffffff), v763
    0x77b: v77b(0x20) = CONST 
    0x77d: v77d(0x24) = ADD v77b(0x20), v75f(0x4)
    0x782: v782 = CALLDATALOAD v77d(0x24)
    0x784: v784(0x20) = CONST 
    0x786: v786(0x44) = ADD v784(0x20), v77d(0x24)
    0x78c: v78c(0x1e0d) = CONST 
    0x78f: JUMP v78c(0x1e0d)

    Begin block 0x1e0d
    prev=[0x75b], succ=[0x1e27, 0x1e2b]
    =================================
    0x1e0e: v1e0e(0x0) = CONST 
    0x1e10: v1e10(0xa) = CONST 
    0x1e12: v1e12(0x0) = CONST 
    0x1e15: v1e15 = SLOAD v1e10(0xa)
    0x1e17: v1e17(0x100) = CONST 
    0x1e1a: v1e1a(0x1) = EXP v1e17(0x100), v1e12(0x0)
    0x1e1c: v1e1c = DIV v1e15, v1e1a(0x1)
    0x1e1d: v1e1d(0xff) = CONST 
    0x1e1f: v1e1f = AND v1e1d(0xff), v1e1c
    0x1e20: v1e20 = ISZERO v1e1f
    0x1e21: v1e21 = ISZERO v1e20
    0x1e22: v1e22 = ISZERO v1e21
    0x1e23: v1e23(0x1e2b) = CONST 
    0x1e26: JUMPI v1e23(0x1e2b), v1e22

    Begin block 0x1e27
    prev=[0x1e0d], succ=[]
    =================================
    0x1e27: v1e27(0x0) = CONST 
    0x1e2a: REVERT v1e27(0x0), v1e27(0x0)

    Begin block 0x1e2b
    prev=[0x1e0d], succ=[0x1e63, 0x1e67]
    =================================
    0x1e2c: v1e2c(0x0) = CONST 
    0x1e2e: v1e2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e43: v1e43(0x0) = AND v1e2e(0xffffffffffffffffffffffffffffffffffffffff), v1e2c(0x0)
    0x1e45: v1e45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e5a: v1e5a = AND v1e45(0xffffffffffffffffffffffffffffffffffffffff), v779
    0x1e5b: v1e5b = EQ v1e5a, v1e43(0x0)
    0x1e5c: v1e5c = ISZERO v1e5b
    0x1e5d: v1e5d = ISZERO v1e5c
    0x1e5e: v1e5e = ISZERO v1e5d
    0x1e5f: v1e5f(0x1e67) = CONST 
    0x1e62: JUMPI v1e5f(0x1e67), v1e5e

    Begin block 0x1e63
    prev=[0x1e2b], succ=[]
    =================================
    0x1e63: v1e63(0x0) = CONST 
    0x1e66: REVERT v1e63(0x0), v1e63(0x0)

    Begin block 0x1e67
    prev=[0x1e2b], succ=[0x1eb9]
    =================================
    0x1e68: v1e68(0x1eb9) = CONST 
    0x1e6c: v1e6c(0x4) = CONST 
    0x1e6e: v1e6e(0x0) = CONST 
    0x1e70: v1e70 = CALLER 
    0x1e71: v1e71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e86: v1e86 = AND v1e71(0xffffffffffffffffffffffffffffffffffffffff), v1e70
    0x1e87: v1e87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e9c: v1e9c = AND v1e87(0xffffffffffffffffffffffffffffffffffffffff), v1e86
    0x1e9e: MSTORE v1e6e(0x0), v1e9c
    0x1e9f: v1e9f(0x20) = CONST 
    0x1ea1: v1ea1(0x20) = ADD v1e9f(0x20), v1e6e(0x0)
    0x1ea4: MSTORE v1ea1(0x20), v1e6c(0x4)
    0x1ea5: v1ea5(0x20) = CONST 
    0x1ea7: v1ea7(0x40) = ADD v1ea5(0x20), v1ea1(0x20)
    0x1ea8: v1ea8(0x0) = CONST 
    0x1eaa: v1eaa = SHA3 v1ea8(0x0), v1ea7(0x40)
    0x1eab: v1eab = SLOAD v1eaa
    0x1eac: v1eac(0x24e3) = CONST 
    0x1eb2: v1eb2(0xffffffff) = CONST 
    0x1eb7: v1eb7(0x24e3) = AND v1eb2(0xffffffff), v1eac(0x24e3)
    0x1eb8: v1eb8_0 = CALLPRIVATE v1eb7(0x24e3), v782, v1eab, v1e68(0x1eb9)

    Begin block 0x1eb9
    prev=[0x1e67], succ=[0x1f4e]
    =================================
    0x1eba: v1eba(0x4) = CONST 
    0x1ebc: v1ebc(0x0) = CONST 
    0x1ebe: v1ebe = CALLER 
    0x1ebf: v1ebf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ed4: v1ed4 = AND v1ebf(0xffffffffffffffffffffffffffffffffffffffff), v1ebe
    0x1ed5: v1ed5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1eea: v1eea = AND v1ed5(0xffffffffffffffffffffffffffffffffffffffff), v1ed4
    0x1eec: MSTORE v1ebc(0x0), v1eea
    0x1eed: v1eed(0x20) = CONST 
    0x1eef: v1eef(0x20) = ADD v1eed(0x20), v1ebc(0x0)
    0x1ef2: MSTORE v1eef(0x20), v1eba(0x4)
    0x1ef3: v1ef3(0x20) = CONST 
    0x1ef5: v1ef5(0x40) = ADD v1ef3(0x20), v1eef(0x20)
    0x1ef6: v1ef6(0x0) = CONST 
    0x1ef8: v1ef8 = SHA3 v1ef6(0x0), v1ef5(0x40)
    0x1efb: SSTORE v1ef8, v1eb8_0
    0x1efd: v1efd(0x1f4e) = CONST 
    0x1f01: v1f01(0x4) = CONST 
    0x1f03: v1f03(0x0) = CONST 
    0x1f06: v1f06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f1b: v1f1b = AND v1f06(0xffffffffffffffffffffffffffffffffffffffff), v779
    0x1f1c: v1f1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f31: v1f31 = AND v1f1c(0xffffffffffffffffffffffffffffffffffffffff), v1f1b
    0x1f33: MSTORE v1f03(0x0), v1f31
    0x1f34: v1f34(0x20) = CONST 
    0x1f36: v1f36(0x20) = ADD v1f34(0x20), v1f03(0x0)
    0x1f39: MSTORE v1f36(0x20), v1f01(0x4)
    0x1f3a: v1f3a(0x20) = CONST 
    0x1f3c: v1f3c(0x40) = ADD v1f3a(0x20), v1f36(0x20)
    0x1f3d: v1f3d(0x0) = CONST 
    0x1f3f: v1f3f = SHA3 v1f3d(0x0), v1f3c(0x40)
    0x1f40: v1f40 = SLOAD v1f3f
    0x1f41: v1f41(0x24c5) = CONST 
    0x1f47: v1f47(0xffffffff) = CONST 
    0x1f4c: v1f4c(0x24c5) = AND v1f47(0xffffffff), v1f41(0x24c5)
    0x1f4d: v1f4d_0 = CALLPRIVATE v1f4c(0x24c5), v782, v1f40, v1efd(0x1f4e)

    Begin block 0x1f4e
    prev=[0x1eb9], succ=[0x790]
    =================================
    0x1f4f: v1f4f(0x4) = CONST 
    0x1f51: v1f51(0x0) = CONST 
    0x1f54: v1f54(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f69: v1f69 = AND v1f54(0xffffffffffffffffffffffffffffffffffffffff), v779
    0x1f6a: v1f6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f7f: v1f7f = AND v1f6a(0xffffffffffffffffffffffffffffffffffffffff), v1f69
    0x1f81: MSTORE v1f51(0x0), v1f7f
    0x1f82: v1f82(0x20) = CONST 
    0x1f84: v1f84(0x20) = ADD v1f82(0x20), v1f51(0x0)
    0x1f87: MSTORE v1f84(0x20), v1f4f(0x4)
    0x1f88: v1f88(0x20) = CONST 
    0x1f8a: v1f8a(0x40) = ADD v1f88(0x20), v1f84(0x20)
    0x1f8b: v1f8b(0x0) = CONST 
    0x1f8d: v1f8d = SHA3 v1f8b(0x0), v1f8a(0x40)
    0x1f90: SSTORE v1f8d, v1f4d_0
    0x1f93: v1f93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fa8: v1fa8 = AND v1f93(0xffffffffffffffffffffffffffffffffffffffff), v779
    0x1fa9: v1fa9 = CALLER 
    0x1faa: v1faa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fbf: v1fbf = AND v1faa(0xffffffffffffffffffffffffffffffffffffffff), v1fa9
    0x1fc0: v1fc0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1fe2: v1fe2(0x40) = CONST 
    0x1fe4: v1fe4 = MLOAD v1fe2(0x40)
    0x1fe8: MSTORE v1fe4, v782
    0x1fe9: v1fe9(0x20) = CONST 
    0x1feb: v1feb = ADD v1fe9(0x20), v1fe4
    0x1fef: v1fef(0x40) = CONST 
    0x1ff1: v1ff1 = MLOAD v1fef(0x40)
    0x1ff4: v1ff4 = SUB v1feb, v1ff1
    0x1ff6: LOG3 v1ff1, v1ff4, v1fc0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1fbf, v1fa8
    0x1ff7: v1ff7(0x1) = CONST 
    0x1fff: JUMP v75c(0x790)

    Begin block 0x790
    prev=[0x1f4e], succ=[]
    =================================
    0x791: v791(0x40) = CONST 
    0x793: v793 = MLOAD v791(0x40)
    0x796: v796 = ISZERO v1ff7(0x1)
    0x797: v797 = ISZERO v796
    0x798: v798 = ISZERO v797
    0x799: v799 = ISZERO v798
    0x79b: MSTORE v793, v799
    0x79c: v79c(0x20) = CONST 
    0x79e: v79e = ADD v79c(0x20), v793
    0x7a2: v7a2(0x40) = CONST 
    0x7a4: v7a4 = MLOAD v7a2(0x40)
    0x7a7: v7a7 = SUB v79e, v7a4
    0x7a9: RETURN v7a4, v7a7

}

function increaseApproval(address,uint256)() public {
    Begin block 0x7aa
    prev=[], succ=[0x7b1, 0x7b5]
    =================================
    0x7ab: v7ab = CALLVALUE 
    0x7ac: v7ac = ISZERO v7ab
    0x7ad: v7ad(0x7b5) = CONST 
    0x7b0: JUMPI v7ad(0x7b5), v7ac

    Begin block 0x7b1
    prev=[0x7aa], succ=[]
    =================================
    0x7b1: v7b1(0x0) = CONST 
    0x7b4: REVERT v7b1(0x0), v7b1(0x0)

    Begin block 0x7b5
    prev=[0x7aa], succ=[0x2000]
    =================================
    0x7b6: v7b6(0x7ea) = CONST 
    0x7b9: v7b9(0x4) = CONST 
    0x7bd: v7bd = CALLDATALOAD v7b9(0x4)
    0x7be: v7be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d3: v7d3 = AND v7be(0xffffffffffffffffffffffffffffffffffffffff), v7bd
    0x7d5: v7d5(0x20) = CONST 
    0x7d7: v7d7(0x24) = ADD v7d5(0x20), v7b9(0x4)
    0x7dc: v7dc = CALLDATALOAD v7d7(0x24)
    0x7de: v7de(0x20) = CONST 
    0x7e0: v7e0(0x44) = ADD v7de(0x20), v7d7(0x24)
    0x7e6: v7e6(0x2000) = CONST 
    0x7e9: JUMP v7e6(0x2000)

    Begin block 0x2000
    prev=[0x7b5], succ=[0x201a, 0x201e]
    =================================
    0x2001: v2001(0x0) = CONST 
    0x2003: v2003(0xa) = CONST 
    0x2005: v2005(0x0) = CONST 
    0x2008: v2008 = SLOAD v2003(0xa)
    0x200a: v200a(0x100) = CONST 
    0x200d: v200d(0x1) = EXP v200a(0x100), v2005(0x0)
    0x200f: v200f = DIV v2008, v200d(0x1)
    0x2010: v2010(0xff) = CONST 
    0x2012: v2012 = AND v2010(0xff), v200f
    0x2013: v2013 = ISZERO v2012
    0x2014: v2014 = ISZERO v2013
    0x2015: v2015 = ISZERO v2014
    0x2016: v2016(0x201e) = CONST 
    0x2019: JUMPI v2016(0x201e), v2015

    Begin block 0x201a
    prev=[0x2000], succ=[]
    =================================
    0x201a: v201a(0x0) = CONST 
    0x201d: REVERT v201a(0x0), v201a(0x0)

    Begin block 0x201e
    prev=[0x2000], succ=[0x20ad]
    =================================
    0x201f: v201f(0x20ad) = CONST 
    0x2023: v2023(0x5) = CONST 
    0x2025: v2025(0x0) = CONST 
    0x2027: v2027 = CALLER 
    0x2028: v2028(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x203d: v203d = AND v2028(0xffffffffffffffffffffffffffffffffffffffff), v2027
    0x203e: v203e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2053: v2053 = AND v203e(0xffffffffffffffffffffffffffffffffffffffff), v203d
    0x2055: MSTORE v2025(0x0), v2053
    0x2056: v2056(0x20) = CONST 
    0x2058: v2058(0x20) = ADD v2056(0x20), v2025(0x0)
    0x205b: MSTORE v2058(0x20), v2023(0x5)
    0x205c: v205c(0x20) = CONST 
    0x205e: v205e(0x40) = ADD v205c(0x20), v2058(0x20)
    0x205f: v205f(0x0) = CONST 
    0x2061: v2061 = SHA3 v205f(0x0), v205e(0x40)
    0x2062: v2062(0x0) = CONST 
    0x2065: v2065(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x207a: v207a = AND v2065(0xffffffffffffffffffffffffffffffffffffffff), v7d3
    0x207b: v207b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2090: v2090 = AND v207b(0xffffffffffffffffffffffffffffffffffffffff), v207a
    0x2092: MSTORE v2062(0x0), v2090
    0x2093: v2093(0x20) = CONST 
    0x2095: v2095(0x20) = ADD v2093(0x20), v2062(0x0)
    0x2098: MSTORE v2095(0x20), v2061
    0x2099: v2099(0x20) = CONST 
    0x209b: v209b(0x40) = ADD v2099(0x20), v2095(0x20)
    0x209c: v209c(0x0) = CONST 
    0x209e: v209e = SHA3 v209c(0x0), v209b(0x40)
    0x209f: v209f = SLOAD v209e
    0x20a0: v20a0(0x24c5) = CONST 
    0x20a6: v20a6(0xffffffff) = CONST 
    0x20ab: v20ab(0x24c5) = AND v20a6(0xffffffff), v20a0(0x24c5)
    0x20ac: v20ac_0 = CALLPRIVATE v20ab(0x24c5), v7dc, v209f, v201f(0x20ad)

    Begin block 0x20ad
    prev=[0x201e], succ=[0x7ea]
    =================================
    0x20ae: v20ae(0x5) = CONST 
    0x20b0: v20b0(0x0) = CONST 
    0x20b2: v20b2 = CALLER 
    0x20b3: v20b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20c8: v20c8 = AND v20b3(0xffffffffffffffffffffffffffffffffffffffff), v20b2
    0x20c9: v20c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20de: v20de = AND v20c9(0xffffffffffffffffffffffffffffffffffffffff), v20c8
    0x20e0: MSTORE v20b0(0x0), v20de
    0x20e1: v20e1(0x20) = CONST 
    0x20e3: v20e3(0x20) = ADD v20e1(0x20), v20b0(0x0)
    0x20e6: MSTORE v20e3(0x20), v20ae(0x5)
    0x20e7: v20e7(0x20) = CONST 
    0x20e9: v20e9(0x40) = ADD v20e7(0x20), v20e3(0x20)
    0x20ea: v20ea(0x0) = CONST 
    0x20ec: v20ec = SHA3 v20ea(0x0), v20e9(0x40)
    0x20ed: v20ed(0x0) = CONST 
    0x20f0: v20f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2105: v2105 = AND v20f0(0xffffffffffffffffffffffffffffffffffffffff), v7d3
    0x2106: v2106(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x211b: v211b = AND v2106(0xffffffffffffffffffffffffffffffffffffffff), v2105
    0x211d: MSTORE v20ed(0x0), v211b
    0x211e: v211e(0x20) = CONST 
    0x2120: v2120(0x20) = ADD v211e(0x20), v20ed(0x0)
    0x2123: MSTORE v2120(0x20), v20ec
    0x2124: v2124(0x20) = CONST 
    0x2126: v2126(0x40) = ADD v2124(0x20), v2120(0x20)
    0x2127: v2127(0x0) = CONST 
    0x2129: v2129 = SHA3 v2127(0x0), v2126(0x40)
    0x212c: SSTORE v2129, v20ac_0
    0x212f: v212f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2144: v2144 = AND v212f(0xffffffffffffffffffffffffffffffffffffffff), v7d3
    0x2145: v2145 = CALLER 
    0x2146: v2146(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x215b: v215b = AND v2146(0xffffffffffffffffffffffffffffffffffffffff), v2145
    0x215c: v215c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x217d: v217d(0x5) = CONST 
    0x217f: v217f(0x0) = CONST 
    0x2181: v2181 = CALLER 
    0x2182: v2182(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2197: v2197 = AND v2182(0xffffffffffffffffffffffffffffffffffffffff), v2181
    0x2198: v2198(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21ad: v21ad = AND v2198(0xffffffffffffffffffffffffffffffffffffffff), v2197
    0x21af: MSTORE v217f(0x0), v21ad
    0x21b0: v21b0(0x20) = CONST 
    0x21b2: v21b2(0x20) = ADD v21b0(0x20), v217f(0x0)
    0x21b5: MSTORE v21b2(0x20), v217d(0x5)
    0x21b6: v21b6(0x20) = CONST 
    0x21b8: v21b8(0x40) = ADD v21b6(0x20), v21b2(0x20)
    0x21b9: v21b9(0x0) = CONST 
    0x21bb: v21bb = SHA3 v21b9(0x0), v21b8(0x40)
    0x21bc: v21bc(0x0) = CONST 
    0x21bf: v21bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21d4: v21d4 = AND v21bf(0xffffffffffffffffffffffffffffffffffffffff), v7d3
    0x21d5: v21d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21ea: v21ea = AND v21d5(0xffffffffffffffffffffffffffffffffffffffff), v21d4
    0x21ec: MSTORE v21bc(0x0), v21ea
    0x21ed: v21ed(0x20) = CONST 
    0x21ef: v21ef(0x20) = ADD v21ed(0x20), v21bc(0x0)
    0x21f2: MSTORE v21ef(0x20), v21bb
    0x21f3: v21f3(0x20) = CONST 
    0x21f5: v21f5(0x40) = ADD v21f3(0x20), v21ef(0x20)
    0x21f6: v21f6(0x0) = CONST 
    0x21f8: v21f8 = SHA3 v21f6(0x0), v21f5(0x40)
    0x21f9: v21f9 = SLOAD v21f8
    0x21fa: v21fa(0x40) = CONST 
    0x21fc: v21fc = MLOAD v21fa(0x40)
    0x2200: MSTORE v21fc, v21f9
    0x2201: v2201(0x20) = CONST 
    0x2203: v2203 = ADD v2201(0x20), v21fc
    0x2207: v2207(0x40) = CONST 
    0x2209: v2209 = MLOAD v2207(0x40)
    0x220c: v220c = SUB v2203, v2209
    0x220e: LOG3 v2209, v220c, v215c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v215b, v2144
    0x220f: v220f(0x1) = CONST 
    0x2217: JUMP v7b6(0x7ea)

    Begin block 0x7ea
    prev=[0x20ad], succ=[]
    =================================
    0x7eb: v7eb(0x40) = CONST 
    0x7ed: v7ed = MLOAD v7eb(0x40)
    0x7f0: v7f0 = ISZERO v220f(0x1)
    0x7f1: v7f1 = ISZERO v7f0
    0x7f2: v7f2 = ISZERO v7f1
    0x7f3: v7f3 = ISZERO v7f2
    0x7f5: MSTORE v7ed, v7f3
    0x7f6: v7f6(0x20) = CONST 
    0x7f8: v7f8 = ADD v7f6(0x20), v7ed
    0x7fc: v7fc(0x40) = CONST 
    0x7fe: v7fe = MLOAD v7fc(0x40)
    0x801: v801 = SUB v7f8, v7fe
    0x803: RETURN v7fe, v801

}

function allowance(address,address)() public {
    Begin block 0x804
    prev=[], succ=[0x80b, 0x80f]
    =================================
    0x805: v805 = CALLVALUE 
    0x806: v806 = ISZERO v805
    0x807: v807(0x80f) = CONST 
    0x80a: JUMPI v807(0x80f), v806

    Begin block 0x80b
    prev=[0x804], succ=[]
    =================================
    0x80b: v80b(0x0) = CONST 
    0x80e: REVERT v80b(0x0), v80b(0x0)

    Begin block 0x80f
    prev=[0x804], succ=[0x2218]
    =================================
    0x810: v810(0x85a) = CONST 
    0x813: v813(0x4) = CONST 
    0x817: v817 = CALLDATALOAD v813(0x4)
    0x818: v818(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82d: v82d = AND v818(0xffffffffffffffffffffffffffffffffffffffff), v817
    0x82f: v82f(0x20) = CONST 
    0x831: v831(0x24) = ADD v82f(0x20), v813(0x4)
    0x836: v836 = CALLDATALOAD v831(0x24)
    0x837: v837(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84c: v84c = AND v837(0xffffffffffffffffffffffffffffffffffffffff), v836
    0x84e: v84e(0x20) = CONST 
    0x850: v850(0x44) = ADD v84e(0x20), v831(0x24)
    0x856: v856(0x2218) = CONST 
    0x859: JUMP v856(0x2218)

    Begin block 0x2218
    prev=[0x80f], succ=[0x85a]
    =================================
    0x2219: v2219(0x0) = CONST 
    0x221b: v221b(0x5) = CONST 
    0x221d: v221d(0x0) = CONST 
    0x2220: v2220(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2235: v2235 = AND v2220(0xffffffffffffffffffffffffffffffffffffffff), v82d
    0x2236: v2236(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x224b: v224b = AND v2236(0xffffffffffffffffffffffffffffffffffffffff), v2235
    0x224d: MSTORE v221d(0x0), v224b
    0x224e: v224e(0x20) = CONST 
    0x2250: v2250(0x20) = ADD v224e(0x20), v221d(0x0)
    0x2253: MSTORE v2250(0x20), v221b(0x5)
    0x2254: v2254(0x20) = CONST 
    0x2256: v2256(0x40) = ADD v2254(0x20), v2250(0x20)
    0x2257: v2257(0x0) = CONST 
    0x2259: v2259 = SHA3 v2257(0x0), v2256(0x40)
    0x225a: v225a(0x0) = CONST 
    0x225d: v225d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2272: v2272 = AND v225d(0xffffffffffffffffffffffffffffffffffffffff), v84c
    0x2273: v2273(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2288: v2288 = AND v2273(0xffffffffffffffffffffffffffffffffffffffff), v2272
    0x228a: MSTORE v225a(0x0), v2288
    0x228b: v228b(0x20) = CONST 
    0x228d: v228d(0x20) = ADD v228b(0x20), v225a(0x0)
    0x2290: MSTORE v228d(0x20), v2259
    0x2291: v2291(0x20) = CONST 
    0x2293: v2293(0x40) = ADD v2291(0x20), v228d(0x20)
    0x2294: v2294(0x0) = CONST 
    0x2296: v2296 = SHA3 v2294(0x0), v2293(0x40)
    0x2297: v2297 = SLOAD v2296
    0x229e: JUMP v810(0x85a)

    Begin block 0x85a
    prev=[0x2218], succ=[]
    =================================
    0x85b: v85b(0x40) = CONST 
    0x85d: v85d = MLOAD v85b(0x40)
    0x861: MSTORE v85d, v2297
    0x862: v862(0x20) = CONST 
    0x864: v864 = ADD v862(0x20), v85d
    0x868: v868(0x40) = CONST 
    0x86a: v86a = MLOAD v868(0x40)
    0x86d: v86d = SUB v864, v86a
    0x86f: RETURN v86a, v86d

}

function buyTokens(address)() public {
    Begin block 0x870
    prev=[], succ=[0x89c]
    =================================
    0x871: v871(0x89c) = CONST 
    0x874: v874(0x4) = CONST 
    0x878: v878 = CALLDATALOAD v874(0x4)
    0x879: v879(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88e: v88e = AND v879(0xffffffffffffffffffffffffffffffffffffffff), v878
    0x890: v890(0x20) = CONST 
    0x892: v892(0x24) = ADD v890(0x20), v874(0x4)
    0x898: v898(0x93d) = CONST 
    0x89b: CALLPRIVATE v898(0x93d), v88e, v871(0x89c)

    Begin block 0x89c
    prev=[0x870], succ=[]
    =================================
    0x89d: STOP 

}

function hasEnded()() public {
    Begin block 0x89e
    prev=[], succ=[0x8a5, 0x8a9]
    =================================
    0x89f: v89f = CALLVALUE 
    0x8a0: v8a0 = ISZERO v89f
    0x8a1: v8a1(0x8a9) = CONST 
    0x8a4: JUMPI v8a1(0x8a9), v8a0

    Begin block 0x8a5
    prev=[0x89e], succ=[]
    =================================
    0x8a5: v8a5(0x0) = CONST 
    0x8a8: REVERT v8a5(0x0), v8a5(0x0)

    Begin block 0x8a9
    prev=[0x89e], succ=[0x8b1]
    =================================
    0x8aa: v8aa(0x8b1) = CONST 
    0x8ad: v8ad(0x229f) = CONST 
    0x8b0: v8b0_0 = CALLPRIVATE v8ad(0x229f), v8aa(0x8b1)

    Begin block 0x8b1
    prev=[0x8a9], succ=[]
    =================================
    0x8b2: v8b2(0x40) = CONST 
    0x8b4: v8b4 = MLOAD v8b2(0x40)
    0x8b7: v8b7 = ISZERO v8b0_0
    0x8b8: v8b8 = ISZERO v8b7
    0x8b9: v8b9 = ISZERO v8b8
    0x8ba: v8ba = ISZERO v8b9
    0x8bc: MSTORE v8b4, v8ba
    0x8bd: v8bd(0x20) = CONST 
    0x8bf: v8bf = ADD v8bd(0x20), v8b4
    0x8c3: v8c3(0x40) = CONST 
    0x8c5: v8c5 = MLOAD v8c3(0x40)
    0x8c8: v8c8 = SUB v8bf, v8c5
    0x8ca: RETURN v8c5, v8c8

}

function transferOwnership(address)() public {
    Begin block 0x8cb
    prev=[], succ=[0x8d2, 0x8d6]
    =================================
    0x8cc: v8cc = CALLVALUE 
    0x8cd: v8cd = ISZERO v8cc
    0x8ce: v8ce(0x8d6) = CONST 
    0x8d1: JUMPI v8ce(0x8d6), v8cd

    Begin block 0x8d2
    prev=[0x8cb], succ=[]
    =================================
    0x8d2: v8d2(0x0) = CONST 
    0x8d5: REVERT v8d2(0x0), v8d2(0x0)

    Begin block 0x8d6
    prev=[0x8cb], succ=[0x22bf]
    =================================
    0x8d7: v8d7(0x902) = CONST 
    0x8da: v8da(0x4) = CONST 
    0x8de: v8de = CALLDATALOAD v8da(0x4)
    0x8df: v8df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f4: v8f4 = AND v8df(0xffffffffffffffffffffffffffffffffffffffff), v8de
    0x8f6: v8f6(0x20) = CONST 
    0x8f8: v8f8(0x24) = ADD v8f6(0x20), v8da(0x4)
    0x8fe: v8fe(0x22bf) = CONST 
    0x901: JUMP v8fe(0x22bf)

    Begin block 0x22bf
    prev=[0x8d6], succ=[0x2317, 0x231b]
    =================================
    0x22c0: v22c0(0x3) = CONST 
    0x22c2: v22c2(0x1) = CONST 
    0x22c5: v22c5 = SLOAD v22c0(0x3)
    0x22c7: v22c7(0x100) = CONST 
    0x22ca: v22ca(0x100) = EXP v22c7(0x100), v22c2(0x1)
    0x22cc: v22cc = DIV v22c5, v22ca(0x100)
    0x22cd: v22cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22e2: v22e2 = AND v22cd(0xffffffffffffffffffffffffffffffffffffffff), v22cc
    0x22e3: v22e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22f8: v22f8 = AND v22e3(0xffffffffffffffffffffffffffffffffffffffff), v22e2
    0x22f9: v22f9 = CALLER 
    0x22fa: v22fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x230f: v230f = AND v22fa(0xffffffffffffffffffffffffffffffffffffffff), v22f9
    0x2310: v2310 = EQ v230f, v22f8
    0x2311: v2311 = ISZERO v2310
    0x2312: v2312 = ISZERO v2311
    0x2313: v2313(0x231b) = CONST 
    0x2316: JUMPI v2313(0x231b), v2312

    Begin block 0x2317
    prev=[0x22bf], succ=[]
    =================================
    0x2317: v2317(0x0) = CONST 
    0x231a: REVERT v2317(0x0), v2317(0x0)

    Begin block 0x231b
    prev=[0x22bf], succ=[0x902]
    =================================
    0x231d: v231d(0x3) = CONST 
    0x231f: v231f(0x1) = CONST 
    0x2321: v2321(0x100) = CONST 
    0x2324: v2324(0x100) = EXP v2321(0x100), v231f(0x1)
    0x2326: v2326 = SLOAD v231d(0x3)
    0x2328: v2328(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x233d: v233d(0xffffffffffffffffffffffffffffffffffffffff00) = MUL v2328(0xffffffffffffffffffffffffffffffffffffffff), v2324(0x100)
    0x233e: v233e(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v233d(0xffffffffffffffffffffffffffffffffffffffff00)
    0x233f: v233f = AND v233e(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff), v2326
    0x2342: v2342(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2357: v2357 = AND v2342(0xffffffffffffffffffffffffffffffffffffffff), v8f4
    0x2358: v2358 = MUL v2357, v2324(0x100)
    0x2359: v2359 = OR v2358, v233f
    0x235b: SSTORE v231d(0x3), v2359
    0x235e: v235e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2373: v2373 = AND v235e(0xffffffffffffffffffffffffffffffffffffffff), v8f4
    0x2374: v2374(0x3) = CONST 
    0x2376: v2376(0x1) = CONST 
    0x2379: v2379 = SLOAD v2374(0x3)
    0x237b: v237b(0x100) = CONST 
    0x237e: v237e(0x100) = EXP v237b(0x100), v2376(0x1)
    0x2380: v2380 = DIV v2379, v237e(0x100)
    0x2381: v2381(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2396: v2396 = AND v2381(0xffffffffffffffffffffffffffffffffffffffff), v2380
    0x2397: v2397(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23ac: v23ac = AND v2397(0xffffffffffffffffffffffffffffffffffffffff), v2396
    0x23ad: v23ad(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x23ce: v23ce(0x40) = CONST 
    0x23d0: v23d0 = MLOAD v23ce(0x40)
    0x23d1: v23d1(0x40) = CONST 
    0x23d3: v23d3 = MLOAD v23d1(0x40)
    0x23d6: v23d6 = SUB v23d0, v23d3
    0x23d8: LOG3 v23d3, v23d6, v23ad(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v23ac, v2373
    0x23da: JUMP v8d7(0x902)

    Begin block 0x902
    prev=[0x231b], succ=[]
    =================================
    0x903: STOP 

}

function destroyAndSend(address)() public {
    Begin block 0x904
    prev=[], succ=[0x90b, 0x90f]
    =================================
    0x905: v905 = CALLVALUE 
    0x906: v906 = ISZERO v905
    0x907: v907(0x90f) = CONST 
    0x90a: JUMPI v907(0x90f), v906

    Begin block 0x90b
    prev=[0x904], succ=[]
    =================================
    0x90b: v90b(0x0) = CONST 
    0x90e: REVERT v90b(0x0), v90b(0x0)

    Begin block 0x90f
    prev=[0x904], succ=[0x23db]
    =================================
    0x910: v910(0x93b) = CONST 
    0x913: v913(0x4) = CONST 
    0x917: v917 = CALLDATALOAD v913(0x4)
    0x918: v918(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92d: v92d = AND v918(0xffffffffffffffffffffffffffffffffffffffff), v917
    0x92f: v92f(0x20) = CONST 
    0x931: v931(0x24) = ADD v92f(0x20), v913(0x4)
    0x937: v937(0x23db) = CONST 
    0x93a: JUMP v937(0x23db)

    Begin block 0x23db
    prev=[0x90f], succ=[0x2433, 0x2437]
    =================================
    0x23dc: v23dc(0x3) = CONST 
    0x23de: v23de(0x1) = CONST 
    0x23e1: v23e1 = SLOAD v23dc(0x3)
    0x23e3: v23e3(0x100) = CONST 
    0x23e6: v23e6(0x100) = EXP v23e3(0x100), v23de(0x1)
    0x23e8: v23e8 = DIV v23e1, v23e6(0x100)
    0x23e9: v23e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23fe: v23fe = AND v23e9(0xffffffffffffffffffffffffffffffffffffffff), v23e8
    0x23ff: v23ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2414: v2414 = AND v23ff(0xffffffffffffffffffffffffffffffffffffffff), v23fe
    0x2415: v2415 = CALLER 
    0x2416: v2416(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x242b: v242b = AND v2416(0xffffffffffffffffffffffffffffffffffffffff), v2415
    0x242c: v242c = EQ v242b, v2414
    0x242d: v242d = ISZERO v242c
    0x242e: v242e = ISZERO v242d
    0x242f: v242f(0x2437) = CONST 
    0x2432: JUMPI v242f(0x2437), v242e

    Begin block 0x2433
    prev=[0x23db], succ=[]
    =================================
    0x2433: v2433(0x0) = CONST 
    0x2436: REVERT v2433(0x0), v2433(0x0)

    Begin block 0x2437
    prev=[0x23db], succ=[]
    =================================
    0x2439: v2439(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x244e: v244e = AND v2439(0xffffffffffffffffffffffffffffffffffffffff), v92d
    0x244f: SELFDESTRUCT v244e

}

function 0x93d(v93darg0, v93darg1) private {
    Begin block 0x93d
    prev=[], succ=[0x958, 0x95c]
    =================================
    0x93e: v93e(0x0) = CONST 
    0x941: v941(0xa) = CONST 
    0x943: v943(0x0) = CONST 
    0x946: v946 = SLOAD v941(0xa)
    0x948: v948(0x100) = CONST 
    0x94b: v94b(0x1) = EXP v948(0x100), v943(0x0)
    0x94d: v94d = DIV v946, v94b(0x1)
    0x94e: v94e(0xff) = CONST 
    0x950: v950 = AND v94e(0xff), v94d
    0x951: v951 = ISZERO v950
    0x952: v952 = ISZERO v951
    0x953: v953 = ISZERO v952
    0x954: v954(0x95c) = CONST 
    0x957: JUMPI v954(0x95c), v953

    Begin block 0x958
    prev=[0x93d], succ=[]
    =================================
    0x958: v958(0x0) = CONST 
    0x95b: REVERT v958(0x0), v958(0x0)

    Begin block 0x95c
    prev=[0x93d], succ=[0x994, 0x998]
    =================================
    0x95d: v95d(0x0) = CONST 
    0x95f: v95f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x974: v974(0x0) = AND v95f(0xffffffffffffffffffffffffffffffffffffffff), v95d(0x0)
    0x976: v976(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98b: v98b = AND v976(0xffffffffffffffffffffffffffffffffffffffff), v93darg0
    0x98c: v98c = EQ v98b, v974(0x0)
    0x98d: v98d = ISZERO v98c
    0x98e: v98e = ISZERO v98d
    0x98f: v98f = ISZERO v98e
    0x990: v990(0x998) = CONST 
    0x993: JUMPI v990(0x998), v98f

    Begin block 0x994
    prev=[0x95c], succ=[]
    =================================
    0x994: v994(0x0) = CONST 
    0x997: REVERT v994(0x0), v994(0x0)

    Begin block 0x998
    prev=[0x95c], succ=[0x9a0]
    =================================
    0x999: v999(0x9a0) = CONST 
    0x99c: v99c(0x2450) = CONST 
    0x99f: v99f_0 = CALLPRIVATE v99c(0x2450), v999(0x9a0)

    Begin block 0x9a0
    prev=[0x998], succ=[0x9a7, 0x9ab]
    =================================
    0x9a1: v9a1 = ISZERO v99f_0
    0x9a2: v9a2 = ISZERO v9a1
    0x9a3: v9a3(0x9ab) = CONST 
    0x9a6: JUMPI v9a3(0x9ab), v9a2

    Begin block 0x9a7
    prev=[0x9a0], succ=[]
    =================================
    0x9a7: v9a7(0x0) = CONST 
    0x9aa: REVERT v9a7(0x0), v9a7(0x0)

    Begin block 0x9ab
    prev=[0x9a0], succ=[0x24aa]
    =================================
    0x9ac: v9ac = CALLVALUE 
    0x9af: v9af(0x9c3) = CONST 
    0x9b2: v9b2(0x8) = CONST 
    0x9b4: v9b4 = SLOAD v9b2(0x8)
    0x9b6: v9b6(0x24aa) = CONST 
    0x9bc: v9bc(0xffffffff) = CONST 
    0x9c1: v9c1(0x24aa) = AND v9bc(0xffffffff), v9b6(0x24aa)
    0x9c2: JUMP v9c1(0x24aa)

    Begin block 0x24aa
    prev=[0x9ab], succ=[0x24b7, 0x24b8]
    =================================
    0x24ab: v24ab(0x0) = CONST 
    0x24b1: v24b1 = ISZERO v9b4
    0x24b2: v24b2 = ISZERO v24b1
    0x24b3: v24b3(0x24b8) = CONST 
    0x24b6: JUMPI v24b3(0x24b8), v24b2

    Begin block 0x24b7
    prev=[0x24aa], succ=[]
    =================================
    0x24b7: THROW 

    Begin block 0x24b8
    prev=[0x24aa], succ=[0x9c3]
    =================================
    0x24b9: v24b9 = DIV v9ac, v9b4
    0x24c4: JUMP v9af(0x9c3)

    Begin block 0x9c3
    prev=[0x24b8], succ=[0x9da]
    =================================
    0x9c6: v9c6(0x9da) = CONST 
    0x9ca: v9ca(0x9) = CONST 
    0x9cc: v9cc = SLOAD v9ca(0x9)
    0x9cd: v9cd(0x24c5) = CONST 
    0x9d3: v9d3(0xffffffff) = CONST 
    0x9d8: v9d8(0x24c5) = AND v9d3(0xffffffff), v9cd(0x24c5)
    0x9d9: v9d9_0 = CALLPRIVATE v9d8(0x24c5), v9ac, v9cc, v9c6(0x9da)

    Begin block 0x9da
    prev=[0x9c3], succ=[0xa54]
    =================================
    0x9db: v9db(0x9) = CONST 
    0x9df: SSTORE v9db(0x9), v9d9_0
    0x9e1: v9e1(0xa54) = CONST 
    0x9e5: v9e5(0x4) = CONST 
    0x9e7: v9e7(0x0) = CONST 
    0x9e9: v9e9(0x3) = CONST 
    0x9eb: v9eb(0x1) = CONST 
    0x9ee: v9ee = SLOAD v9e9(0x3)
    0x9f0: v9f0(0x100) = CONST 
    0x9f3: v9f3(0x100) = EXP v9f0(0x100), v9eb(0x1)
    0x9f5: v9f5 = DIV v9ee, v9f3(0x100)
    0x9f6: v9f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa0b: va0b = AND v9f6(0xffffffffffffffffffffffffffffffffffffffff), v9f5
    0xa0c: va0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa21: va21 = AND va0c(0xffffffffffffffffffffffffffffffffffffffff), va0b
    0xa22: va22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa37: va37 = AND va22(0xffffffffffffffffffffffffffffffffffffffff), va21
    0xa39: MSTORE v9e7(0x0), va37
    0xa3a: va3a(0x20) = CONST 
    0xa3c: va3c(0x20) = ADD va3a(0x20), v9e7(0x0)
    0xa3f: MSTORE va3c(0x20), v9e5(0x4)
    0xa40: va40(0x20) = CONST 
    0xa42: va42(0x40) = ADD va40(0x20), va3c(0x20)
    0xa43: va43(0x0) = CONST 
    0xa45: va45 = SHA3 va43(0x0), va42(0x40)
    0xa46: va46 = SLOAD va45
    0xa47: va47(0x24e3) = CONST 
    0xa4d: va4d(0xffffffff) = CONST 
    0xa52: va52(0x24e3) = AND va4d(0xffffffff), va47(0x24e3)
    0xa53: va53_0 = CALLPRIVATE va52(0x24e3), v24b9, va46, v9e1(0xa54)

    Begin block 0xa54
    prev=[0x9da], succ=[0xb0b]
    =================================
    0xa55: va55(0x4) = CONST 
    0xa57: va57(0x0) = CONST 
    0xa59: va59(0x3) = CONST 
    0xa5b: va5b(0x1) = CONST 
    0xa5e: va5e = SLOAD va59(0x3)
    0xa60: va60(0x100) = CONST 
    0xa63: va63(0x100) = EXP va60(0x100), va5b(0x1)
    0xa65: va65 = DIV va5e, va63(0x100)
    0xa66: va66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7b: va7b = AND va66(0xffffffffffffffffffffffffffffffffffffffff), va65
    0xa7c: va7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa91: va91 = AND va7c(0xffffffffffffffffffffffffffffffffffffffff), va7b
    0xa92: va92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa7: vaa7 = AND va92(0xffffffffffffffffffffffffffffffffffffffff), va91
    0xaa9: MSTORE va57(0x0), vaa7
    0xaaa: vaaa(0x20) = CONST 
    0xaac: vaac(0x20) = ADD vaaa(0x20), va57(0x0)
    0xaaf: MSTORE vaac(0x20), va55(0x4)
    0xab0: vab0(0x20) = CONST 
    0xab2: vab2(0x40) = ADD vab0(0x20), vaac(0x20)
    0xab3: vab3(0x0) = CONST 
    0xab5: vab5 = SHA3 vab3(0x0), vab2(0x40)
    0xab8: SSTORE vab5, va53_0
    0xaba: vaba(0xb0b) = CONST 
    0xabe: vabe(0x4) = CONST 
    0xac0: vac0(0x0) = CONST 
    0xac3: vac3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad8: vad8 = AND vac3(0xffffffffffffffffffffffffffffffffffffffff), v93darg0
    0xad9: vad9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaee: vaee = AND vad9(0xffffffffffffffffffffffffffffffffffffffff), vad8
    0xaf0: MSTORE vac0(0x0), vaee
    0xaf1: vaf1(0x20) = CONST 
    0xaf3: vaf3(0x20) = ADD vaf1(0x20), vac0(0x0)
    0xaf6: MSTORE vaf3(0x20), vabe(0x4)
    0xaf7: vaf7(0x20) = CONST 
    0xaf9: vaf9(0x40) = ADD vaf7(0x20), vaf3(0x20)
    0xafa: vafa(0x0) = CONST 
    0xafc: vafc = SHA3 vafa(0x0), vaf9(0x40)
    0xafd: vafd = SLOAD vafc
    0xafe: vafe(0x24c5) = CONST 
    0xb04: vb04(0xffffffff) = CONST 
    0xb09: vb09(0x24c5) = AND vb04(0xffffffff), vafe(0x24c5)
    0xb0a: vb0a_0 = CALLPRIVATE vb09(0x24c5), v24b9, vafd, vaba(0xb0b)

    Begin block 0xb0b
    prev=[0xa54], succ=[]
    =================================
    0xb0c: vb0c(0x4) = CONST 
    0xb0e: vb0e(0x0) = CONST 
    0xb11: vb11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb26: vb26 = AND vb11(0xffffffffffffffffffffffffffffffffffffffff), v93darg0
    0xb27: vb27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3c: vb3c = AND vb27(0xffffffffffffffffffffffffffffffffffffffff), vb26
    0xb3e: MSTORE vb0e(0x0), vb3c
    0xb3f: vb3f(0x20) = CONST 
    0xb41: vb41(0x20) = ADD vb3f(0x20), vb0e(0x0)
    0xb44: MSTORE vb41(0x20), vb0c(0x4)
    0xb45: vb45(0x20) = CONST 
    0xb47: vb47(0x40) = ADD vb45(0x20), vb41(0x20)
    0xb48: vb48(0x0) = CONST 
    0xb4a: vb4a = SHA3 vb48(0x0), vb47(0x40)
    0xb4d: SSTORE vb4a, vb0a_0
    0xb50: vb50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb65: vb65 = AND vb50(0xffffffffffffffffffffffffffffffffffffffff), v93darg0
    0xb66: vb66(0x3) = CONST 
    0xb68: vb68(0x1) = CONST 
    0xb6b: vb6b = SLOAD vb66(0x3)
    0xb6d: vb6d(0x100) = CONST 
    0xb70: vb70(0x100) = EXP vb6d(0x100), vb68(0x1)
    0xb72: vb72 = DIV vb6b, vb70(0x100)
    0xb73: vb73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb88: vb88 = AND vb73(0xffffffffffffffffffffffffffffffffffffffff), vb72
    0xb89: vb89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9e: vb9e = AND vb89(0xffffffffffffffffffffffffffffffffffffffff), vb88
    0xb9f: vb9f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xbc1: vbc1(0x40) = CONST 
    0xbc3: vbc3 = MLOAD vbc1(0x40)
    0xbc7: MSTORE vbc3, v24b9
    0xbc8: vbc8(0x20) = CONST 
    0xbca: vbca = ADD vbc8(0x20), vbc3
    0xbce: vbce(0x40) = CONST 
    0xbd0: vbd0 = MLOAD vbce(0x40)
    0xbd3: vbd3 = SUB vbca, vbd0
    0xbd5: LOG3 vbd0, vbd3, vb9f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vb9e, vb65
    0xbd9: RETURNPRIVATE v93darg1

}

function 0xbda(vbdaarg0) private {
    Begin block 0xbda
    prev=[], succ=[0xc2a, 0x198d8]
    =================================
    0xbdb: vbdb(0x0) = CONST 
    0xbde: vbde = SLOAD vbdb(0x0)
    0xbdf: vbdf(0x1) = CONST 
    0xbe2: vbe2(0x1) = CONST 
    0xbe4: vbe4 = AND vbe2(0x1), vbde
    0xbe5: vbe5 = ISZERO vbe4
    0xbe6: vbe6(0x100) = CONST 
    0xbe9: vbe9 = MUL vbe6(0x100), vbe5
    0xbea: vbea = SUB vbe9, vbdf(0x1)
    0xbeb: vbeb = AND vbea, vbde
    0xbec: vbec(0x2) = CONST 
    0xbef: vbef = DIV vbeb, vbec(0x2)
    0xbf1: vbf1(0x1f) = CONST 
    0xbf3: vbf3 = ADD vbf1(0x1f), vbef
    0xbf4: vbf4(0x20) = CONST 
    0xbf8: vbf8 = DIV vbf3, vbf4(0x20)
    0xbf9: vbf9 = MUL vbf8, vbf4(0x20)
    0xbfa: vbfa(0x20) = CONST 
    0xbfc: vbfc = ADD vbfa(0x20), vbf9
    0xbfd: vbfd(0x40) = CONST 
    0xbff: vbff = MLOAD vbfd(0x40)
    0xc02: vc02 = ADD vbff, vbfc
    0xc03: vc03(0x40) = CONST 
    0xc05: MSTORE vc03(0x40), vc02
    0xc0c: MSTORE vbff, vbef
    0xc0d: vc0d(0x20) = CONST 
    0xc0f: vc0f = ADD vc0d(0x20), vbff
    0xc12: vc12 = SLOAD vbdb(0x0)
    0xc13: vc13(0x1) = CONST 
    0xc16: vc16(0x1) = CONST 
    0xc18: vc18 = AND vc16(0x1), vc12
    0xc19: vc19 = ISZERO vc18
    0xc1a: vc1a(0x100) = CONST 
    0xc1d: vc1d = MUL vc1a(0x100), vc19
    0xc1e: vc1e = SUB vc1d, vc13(0x1)
    0xc1f: vc1f = AND vc1e, vc12
    0xc20: vc20(0x2) = CONST 
    0xc23: vc23 = DIV vc1f, vc20(0x2)
    0xc25: vc25 = ISZERO vc23
    0xc26: vc26(0x198d8) = CONST 
    0xc29: JUMPI vc26(0x198d8), vc25

    Begin block 0xc2a
    prev=[0xbda], succ=[0xc32, 0xc45]
    =================================
    0xc2b: vc2b(0x1f) = CONST 
    0xc2d: vc2d = LT vc2b(0x1f), vc23
    0xc2e: vc2e(0xc45) = CONST 
    0xc31: JUMPI vc2e(0xc45), vc2d

    Begin block 0xc32
    prev=[0xc2a], succ=[0x198ff]
    =================================
    0xc32: vc32(0x100) = CONST 
    0xc37: vc37 = SLOAD vbdb(0x0)
    0xc38: vc38 = DIV vc37, vc32(0x100)
    0xc39: vc39 = MUL vc38, vc32(0x100)
    0xc3b: MSTORE vc0f, vc39
    0xc3d: vc3d(0x20) = CONST 
    0xc3f: vc3f = ADD vc3d(0x20), vc0f
    0xc41: vc41(0x198ff) = CONST 
    0xc44: JUMP vc41(0x198ff)

    Begin block 0x198ff
    prev=[0xc32], succ=[]
    =================================
    0x19906: RETURNPRIVATE vbdaarg0, vbff, vbdaarg0

    Begin block 0xc45
    prev=[0xc2a], succ=[0xc53]
    =================================
    0xc47: vc47 = ADD vc0f, vc23
    0xc4a: vc4a(0x0) = CONST 
    0xc4c: MSTORE vc4a(0x0), vbdb(0x0)
    0xc4d: vc4d(0x20) = CONST 
    0xc4f: vc4f(0x0) = CONST 
    0xc51: vc51 = SHA3 vc4f(0x0), vc4d(0x20)
    0x723c: v723c(0xc53) = CONST 
    0x725c: JUMP v723c(0xc53)

    Begin block 0xc53
    prev=[0xc45, 0xc53], succ=[0xc53, 0xc67]
    =================================
    0xc53_0x0: vc53_0 = PHI vc0f, vc5f
    0xc53_0x1: vc53_1 = PHI vc51, vc5b
    0xc55: vc55 = SLOAD vc53_1
    0xc57: MSTORE vc53_0, vc55
    0xc59: vc59(0x1) = CONST 
    0xc5b: vc5b = ADD vc59(0x1), vc53_1
    0xc5d: vc5d(0x20) = CONST 
    0xc5f: vc5f = ADD vc5d(0x20), vc53_0
    0xc62: vc62 = GT vc47, vc5f
    0xc63: vc63(0xc53) = CONST 
    0xc66: JUMPI vc63(0xc53), vc62

    Begin block 0xc67
    prev=[0xc53], succ=[0x199c0]
    =================================
    0xc69: vc69 = SUB vc5f, vc47
    0xc6a: vc6a(0x1f) = CONST 
    0xc6c: vc6c = AND vc6a(0x1f), vc69
    0xc6e: vc6e = ADD vc47, vc6c
    0x7c3c: v7c3c(0x199c0) = CONST 
    0x7c5c: JUMP v7c3c(0x199c0)

    Begin block 0x199c0
    prev=[0xc67], succ=[]
    =================================
    0x199c7: RETURNPRIVATE vbdaarg0, vbff, vbdaarg0

    Begin block 0x198d8
    prev=[0xbda], succ=[]
    =================================
    0x198df: RETURNPRIVATE vbdaarg0, vbff, vbdaarg0

}

