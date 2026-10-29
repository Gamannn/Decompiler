// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1122
// Public functions (26):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   changeRate(uint256)  [0x74e7493b]
//   closeIco()  [0x48546971]
//   contract_owner()  [0x384f58eb]
//   decimals()  [0x313ce567]
//   exchangeRate()  [0x3ba0b9a9]
//   fallback()  [0x00000000]
//   founderLockance(address)  [0x18f729da]
//   freezeAccount(address)  [0xf26c159f]
//   icoOpen()  [0x927a90da]
//   maxSupply()  [0xd5abeb01]
//   multisend(address[],uint256)  [0x2dc9ad7f]
//   name()  [0x6fdde03]
//   openIco()  [0x846786f1]
//   ownerUnlock(address,uint256)  [0x40528f98]
//   publicToken()  [0x4ee3dc91]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   unfreezeAccount(address)  [0x788649ea]
//   unlockFounder()  [0xbb389952]
//   weAreClosed()  [0x96dfcc21]
//   withdraw()  [0x3ccfd60b]
// Storage (14 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x5, bytes 1-20, width 20 bytes (address-sized)   [stor0x5_1_20]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => struct_256)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0xa, type: string   [from StorageOffset_Type]
//   slot 0xb, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xb_0_0]
//   slot 0xc, type: string   [from StorageOffset_Type]
// Access-guarded functions (11):
//   approve(address,uint256) guarded by 0x9
//   changeRate(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   closeIco() guarded by stor0x3_0_19 [owner/access-guarded]
//   fallback() guarded by 0x8
//   freezeAccount(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   openIco() guarded by stor0x3_0_19 [owner/access-guarded]
//   ownerUnlock(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x6
//   transferFrom(address,address,uint256) guarded by 0x7
//   unfreezeAccount(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   unlockFounder() guarded by 0x8
//   weAreClosed() guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x37f34]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x27b34: v27b34(0x37f34) = CONST 
    0x27b54: JUMPI v27b34(0x37f34), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x38934]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x28534: v28534(0x38934) = CONST 
    0x28554: JUMPI v28534(0x38934), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x39334]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x28f34: v28f34(0x39334) = CONST 
    0x28f54: JUMPI v28f34(0x39334), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x39d34]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x29934: v29934(0x39d34) = CONST 
    0x29954: JUMPI v29934(0x39d34), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x3a734]
    =================================
    0x58: v58(0x18f729da) = CONST 
    0x5d: v5d = EQ v58(0x18f729da), v35
    0x2a334: v2a334(0x3a734) = CONST 
    0x2a354: JUMPI v2a334(0x3a734), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x3b134]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x2ad34: v2ad34(0x3b134) = CONST 
    0x2ad54: JUMPI v2ad34(0x3b134), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x3bb34]
    =================================
    0x6e: v6e(0x2dc9ad7f) = CONST 
    0x73: v73 = EQ v6e(0x2dc9ad7f), v35
    0x2b734: v2b734(0x3bb34) = CONST 
    0x2b754: JUMPI v2b734(0x3bb34), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x3c534]
    =================================
    0x79: v79(0x313ce567) = CONST 
    0x7e: v7e = EQ v79(0x313ce567), v35
    0x2c134: v2c134(0x3c534) = CONST 
    0x2c154: JUMPI v2c134(0x3c534), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x3cf34]
    =================================
    0x84: v84(0x384f58eb) = CONST 
    0x89: v89 = EQ v84(0x384f58eb), v35
    0x2cb34: v2cb34(0x3cf34) = CONST 
    0x2cb54: JUMPI v2cb34(0x3cf34), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x3d934]
    =================================
    0x8f: v8f(0x3ba0b9a9) = CONST 
    0x94: v94 = EQ v8f(0x3ba0b9a9), v35
    0x2d534: v2d534(0x3d934) = CONST 
    0x2d554: JUMPI v2d534(0x3d934), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x3e334]
    =================================
    0x9a: v9a(0x3ccfd60b) = CONST 
    0x9f: v9f = EQ v9a(0x3ccfd60b), v35
    0x2df34: v2df34(0x3e334) = CONST 
    0x2df54: JUMPI v2df34(0x3e334), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3ed34]
    =================================
    0xa5: va5(0x40528f98) = CONST 
    0xaa: vaa = EQ va5(0x40528f98), v35
    0x2e934: v2e934(0x3ed34) = CONST 
    0x2e954: JUMPI v2e934(0x3ed34), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3f734]
    =================================
    0xb0: vb0(0x48546971) = CONST 
    0xb5: vb5 = EQ vb0(0x48546971), v35
    0x2f334: v2f334(0x3f734) = CONST 
    0x2f354: JUMPI v2f334(0x3f734), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x40134]
    =================================
    0xbb: vbb(0x4ee3dc91) = CONST 
    0xc0: vc0 = EQ vbb(0x4ee3dc91), v35
    0x2fd34: v2fd34(0x40134) = CONST 
    0x2fd54: JUMPI v2fd34(0x40134), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x40b34]
    =================================
    0xc6: vc6(0x70a08231) = CONST 
    0xcb: vcb = EQ vc6(0x70a08231), v35
    0x30734: v30734(0x40b34) = CONST 
    0x30754: JUMPI v30734(0x40b34), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x41534]
    =================================
    0xd1: vd1(0x74e7493b) = CONST 
    0xd6: vd6 = EQ vd1(0x74e7493b), v35
    0x31134: v31134(0x41534) = CONST 
    0x31154: JUMPI v31134(0x41534), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x41f34]
    =================================
    0xdc: vdc(0x788649ea) = CONST 
    0xe1: ve1 = EQ vdc(0x788649ea), v35
    0x31b34: v31b34(0x41f34) = CONST 
    0x31b54: JUMPI v31b34(0x41f34), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x42934]
    =================================
    0xe7: ve7(0x846786f1) = CONST 
    0xec: vec = EQ ve7(0x846786f1), v35
    0x32534: v32534(0x42934) = CONST 
    0x32554: JUMPI v32534(0x42934), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x43334]
    =================================
    0xf2: vf2(0x927a90da) = CONST 
    0xf7: vf7 = EQ vf2(0x927a90da), v35
    0x32f34: v32f34(0x43334) = CONST 
    0x32f54: JUMPI v32f34(0x43334), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x43d34]
    =================================
    0xfd: vfd(0x95d89b41) = CONST 
    0x102: v102 = EQ vfd(0x95d89b41), v35
    0x33934: v33934(0x43d34) = CONST 
    0x33954: JUMPI v33934(0x43d34), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x44734]
    =================================
    0x108: v108(0x96dfcc21) = CONST 
    0x10d: v10d = EQ v108(0x96dfcc21), v35
    0x34334: v34334(0x44734) = CONST 
    0x34354: JUMPI v34334(0x44734), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x45134]
    =================================
    0x113: v113(0xa9059cbb) = CONST 
    0x118: v118 = EQ v113(0xa9059cbb), v35
    0x34d34: v34d34(0x45134) = CONST 
    0x34d54: JUMPI v34d34(0x45134), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x45b34]
    =================================
    0x11e: v11e(0xbb389952) = CONST 
    0x123: v123 = EQ v11e(0xbb389952), v35
    0x35734: v35734(0x45b34) = CONST 
    0x35754: JUMPI v35734(0x45b34), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x46534]
    =================================
    0x129: v129(0xd5abeb01) = CONST 
    0x12e: v12e = EQ v129(0xd5abeb01), v35
    0x36134: v36134(0x46534) = CONST 
    0x36154: JUMPI v36134(0x46534), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x46f34]
    =================================
    0x134: v134(0xdd62ed3e) = CONST 
    0x139: v139 = EQ v134(0xdd62ed3e), v35
    0x36b34: v36b34(0x46f34) = CONST 
    0x36b54: JUMPI v36b34(0x46f34), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x37f34, 0x47934]
    =================================
    0x13f: v13f(0xf26c159f) = CONST 
    0x144: v144 = EQ v13f(0xf26c159f), v35
    0x37534: v37534(0x47934) = CONST 
    0x37554: JUMPI v37534(0x47934), v144

    Begin block 0x37f34
    prev=[0x0, 0x13e], succ=[]
    =================================
    0x37f54: v37f54(0x149) = CONST 
    0x37f74: CALLPRIVATE v37f54(0x149)

    Begin block 0x47934
    prev=[0x13e], succ=[]
    =================================
    0x47954: v47954(0x84b) = CONST 
    0x47974: CALLPRIVATE v47954(0x84b)

    Begin block 0x46f34
    prev=[0x133], succ=[]
    =================================
    0x46f54: v46f54(0x7df) = CONST 
    0x46f74: CALLPRIVATE v46f54(0x7df)

    Begin block 0x46534
    prev=[0x128], succ=[]
    =================================
    0x46554: v46554(0x7b6) = CONST 
    0x46574: CALLPRIVATE v46554(0x7b6)

    Begin block 0x45b34
    prev=[0x11d], succ=[]
    =================================
    0x45b54: v45b54(0x7a1) = CONST 
    0x45b74: CALLPRIVATE v45b54(0x7a1)

    Begin block 0x45134
    prev=[0x112], succ=[]
    =================================
    0x45154: v45154(0x747) = CONST 
    0x45174: CALLPRIVATE v45154(0x747)

    Begin block 0x44734
    prev=[0x107], succ=[]
    =================================
    0x44754: v44754(0x732) = CONST 
    0x44774: CALLPRIVATE v44754(0x732)

    Begin block 0x43d34
    prev=[0xfc], succ=[]
    =================================
    0x43d54: v43d54(0x6a4) = CONST 
    0x43d74: CALLPRIVATE v43d54(0x6a4)

    Begin block 0x43334
    prev=[0xf1], succ=[]
    =================================
    0x43354: v43354(0x677) = CONST 
    0x43374: CALLPRIVATE v43354(0x677)

    Begin block 0x42934
    prev=[0xe6], succ=[]
    =================================
    0x42954: v42954(0x662) = CONST 
    0x42974: CALLPRIVATE v42954(0x662)

    Begin block 0x41f34
    prev=[0xdb], succ=[]
    =================================
    0x41f54: v41f54(0x629) = CONST 
    0x41f74: CALLPRIVATE v41f54(0x629)

    Begin block 0x41534
    prev=[0xd0], succ=[]
    =================================
    0x41554: v41554(0x606) = CONST 
    0x41574: CALLPRIVATE v41554(0x606)

    Begin block 0x40b34
    prev=[0xc5], succ=[]
    =================================
    0x40b54: v40b54(0x5b9) = CONST 
    0x40b74: CALLPRIVATE v40b54(0x5b9)

    Begin block 0x40134
    prev=[0xba], succ=[]
    =================================
    0x40154: v40154(0x590) = CONST 
    0x40174: CALLPRIVATE v40154(0x590)

    Begin block 0x3f734
    prev=[0xaf], succ=[]
    =================================
    0x3f754: v3f754(0x57b) = CONST 
    0x3f774: CALLPRIVATE v3f754(0x57b)

    Begin block 0x3ed34
    prev=[0xa4], succ=[]
    =================================
    0x3ed54: v3ed54(0x539) = CONST 
    0x3ed74: CALLPRIVATE v3ed54(0x539)

    Begin block 0x3e334
    prev=[0x99], succ=[]
    =================================
    0x3e354: v3e354(0x524) = CONST 
    0x3e374: CALLPRIVATE v3e354(0x524)

    Begin block 0x3d934
    prev=[0x8e], succ=[]
    =================================
    0x3d954: v3d954(0x4fb) = CONST 
    0x3d974: CALLPRIVATE v3d954(0x4fb)

    Begin block 0x3cf34
    prev=[0x83], succ=[]
    =================================
    0x3cf54: v3cf54(0x4a6) = CONST 
    0x3cf74: CALLPRIVATE v3cf54(0x4a6)

    Begin block 0x3c534
    prev=[0x78], succ=[]
    =================================
    0x3c554: v3c554(0x477) = CONST 
    0x3c574: CALLPRIVATE v3c554(0x477)

    Begin block 0x3bb34
    prev=[0x6d], succ=[]
    =================================
    0x3bb54: v3bb54(0x414) = CONST 
    0x3bb74: CALLPRIVATE v3bb54(0x414)

    Begin block 0x3b134
    prev=[0x62], succ=[]
    =================================
    0x3b154: v3b154(0x39b) = CONST 
    0x3b174: CALLPRIVATE v3b154(0x39b)

    Begin block 0x3a734
    prev=[0x57], succ=[]
    =================================
    0x3a754: v3a754(0x332) = CONST 
    0x3a774: CALLPRIVATE v3a754(0x332)

    Begin block 0x39d34
    prev=[0x4c], succ=[]
    =================================
    0x39d54: v39d54(0x309) = CONST 
    0x39d74: CALLPRIVATE v39d54(0x309)

    Begin block 0x39334
    prev=[0x41], succ=[]
    =================================
    0x39354: v39354(0x2af) = CONST 
    0x39374: CALLPRIVATE v39354(0x2af)

    Begin block 0x38934
    prev=[0xd], succ=[]
    =================================
    0x38954: v38954(0x221) = CONST 
    0x38974: CALLPRIVATE v38954(0x221)

}

function 0x131e(v131earg0) private {
    Begin block 0x131e
    prev=[], succ=[0x136e, 0x13d0e]
    =================================
    0x131f: v131f(0xc) = CONST 
    0x1322: v1322 = SLOAD v131f(0xc)
    0x1323: v1323(0x1) = CONST 
    0x1326: v1326(0x1) = CONST 
    0x1328: v1328 = AND v1326(0x1), v1322
    0x1329: v1329 = ISZERO v1328
    0x132a: v132a(0x100) = CONST 
    0x132d: v132d = MUL v132a(0x100), v1329
    0x132e: v132e = SUB v132d, v1323(0x1)
    0x132f: v132f = AND v132e, v1322
    0x1330: v1330(0x2) = CONST 
    0x1333: v1333 = DIV v132f, v1330(0x2)
    0x1335: v1335(0x1f) = CONST 
    0x1337: v1337 = ADD v1335(0x1f), v1333
    0x1338: v1338(0x20) = CONST 
    0x133c: v133c = DIV v1337, v1338(0x20)
    0x133d: v133d = MUL v133c, v1338(0x20)
    0x133e: v133e(0x20) = CONST 
    0x1340: v1340 = ADD v133e(0x20), v133d
    0x1341: v1341(0x40) = CONST 
    0x1343: v1343 = MLOAD v1341(0x40)
    0x1346: v1346 = ADD v1343, v1340
    0x1347: v1347(0x40) = CONST 
    0x1349: MSTORE v1347(0x40), v1346
    0x1350: MSTORE v1343, v1333
    0x1351: v1351(0x20) = CONST 
    0x1353: v1353 = ADD v1351(0x20), v1343
    0x1356: v1356 = SLOAD v131f(0xc)
    0x1357: v1357(0x1) = CONST 
    0x135a: v135a(0x1) = CONST 
    0x135c: v135c = AND v135a(0x1), v1356
    0x135d: v135d = ISZERO v135c
    0x135e: v135e(0x100) = CONST 
    0x1361: v1361 = MUL v135e(0x100), v135d
    0x1362: v1362 = SUB v1361, v1357(0x1)
    0x1363: v1363 = AND v1362, v1356
    0x1364: v1364(0x2) = CONST 
    0x1367: v1367 = DIV v1363, v1364(0x2)
    0x1369: v1369 = ISZERO v1367
    0x136a: v136a(0x13d0e) = CONST 
    0x136d: JUMPI v136a(0x13d0e), v1369

    Begin block 0x136e
    prev=[0x131e], succ=[0x1376, 0x1389]
    =================================
    0x136f: v136f(0x1f) = CONST 
    0x1371: v1371 = LT v136f(0x1f), v1367
    0x1372: v1372(0x1389) = CONST 
    0x1375: JUMPI v1372(0x1389), v1371

    Begin block 0x1376
    prev=[0x136e], succ=[0x13d35]
    =================================
    0x1376: v1376(0x100) = CONST 
    0x137b: v137b = SLOAD v131f(0xc)
    0x137c: v137c = DIV v137b, v1376(0x100)
    0x137d: v137d = MUL v137c, v1376(0x100)
    0x137f: MSTORE v1353, v137d
    0x1381: v1381(0x20) = CONST 
    0x1383: v1383 = ADD v1381(0x20), v1353
    0x1385: v1385(0x13d35) = CONST 
    0x1388: JUMP v1385(0x13d35)

    Begin block 0x13d35
    prev=[0x1376], succ=[]
    =================================
    0x13d3c: RETURNPRIVATE v131earg0, v1343, v131earg0

    Begin block 0x1389
    prev=[0x136e], succ=[0x1397]
    =================================
    0x138b: v138b = ADD v1353, v1367
    0x138e: v138e(0x0) = CONST 
    0x1390: MSTORE v138e(0x0), v131f(0xc)
    0x1391: v1391(0x20) = CONST 
    0x1393: v1393(0x0) = CONST 
    0x1395: v1395 = SHA3 v1393(0x0), v1391(0x20)
    0x9430: v9430(0x1397) = CONST 
    0x9450: JUMP v9430(0x1397)

    Begin block 0x1397
    prev=[0x1389, 0x1397], succ=[0x1397, 0x13ab]
    =================================
    0x1397_0x0: v1397_0 = PHI v1353, v13a3
    0x1397_0x1: v1397_1 = PHI v1395, v139f
    0x1399: v1399 = SLOAD v1397_1
    0x139b: MSTORE v1397_0, v1399
    0x139d: v139d(0x1) = CONST 
    0x139f: v139f = ADD v139d(0x1), v1397_1
    0x13a1: v13a1(0x20) = CONST 
    0x13a3: v13a3 = ADD v13a1(0x20), v1397_0
    0x13a6: v13a6 = GT v138b, v13a3
    0x13a7: v13a7(0x1397) = CONST 
    0x13aa: JUMPI v13a7(0x1397), v13a6

    Begin block 0x13ab
    prev=[0x1397], succ=[0x13d5c]
    =================================
    0x13ad: v13ad = SUB v13a3, v138b
    0x13ae: v13ae(0x1f) = CONST 
    0x13b0: v13b0 = AND v13ae(0x1f), v13ad
    0x13b2: v13b2 = ADD v138b, v13b0
    0x9e30: v9e30(0x13d5c) = CONST 
    0x9e50: JUMP v9e30(0x13d5c)

    Begin block 0x13d5c
    prev=[0x13ab], succ=[]
    =================================
    0x13d63: RETURNPRIVATE v131earg0, v1343, v131earg0

    Begin block 0x13d0e
    prev=[0x131e], succ=[]
    =================================
    0x13d15: RETURNPRIVATE v131earg0, v1343, v131earg0

}

function fallback()() public {
    Begin block 0x149
    prev=[], succ=[0x169, 0x16d]
    =================================
    0x14a: v14a(0x0) = CONST 
    0x14c: v14c(0x1) = CONST 
    0x14e: v14e(0x0) = ISZERO v14c(0x1)
    0x14f: v14f(0x1) = ISZERO v14e(0x0)
    0x150: v150(0x5) = CONST 
    0x152: v152(0x0) = CONST 
    0x155: v155 = SLOAD v150(0x5)
    0x157: v157(0x100) = CONST 
    0x15a: v15a(0x1) = EXP v157(0x100), v152(0x0)
    0x15c: v15c = DIV v155, v15a(0x1)
    0x15d: v15d(0xff) = CONST 
    0x15f: v15f = AND v15d(0xff), v15c
    0x160: v160 = ISZERO v15f
    0x161: v161 = ISZERO v160
    0x162: v162 = EQ v161, v14f(0x1)
    0x163: v163 = ISZERO v162
    0x164: v164 = ISZERO v163
    0x165: v165(0x16d) = CONST 
    0x168: JUMPI v165(0x16d), v164

    Begin block 0x169
    prev=[0x149], succ=[]
    =================================
    0x169: v169(0x0) = CONST 
    0x16c: REVERT v169(0x0), v169(0x0)

    Begin block 0x16d
    prev=[0x149], succ=[0x180, 0x184]
    =================================
    0x16e: v16e(0xde0b6b3a7640000) = CONST 
    0x177: v177 = CALLVALUE 
    0x178: v178 = LT v177, v16e(0xde0b6b3a7640000)
    0x179: v179 = ISZERO v178
    0x17a: v17a = ISZERO v179
    0x17b: v17b = ISZERO v17a
    0x17c: v17c(0x184) = CONST 
    0x17f: JUMPI v17c(0x184), v17b

    Begin block 0x180
    prev=[0x16d], succ=[]
    =================================
    0x180: v180(0x0) = CONST 
    0x183: REVERT v180(0x0), v180(0x0)

    Begin block 0x184
    prev=[0x16d], succ=[0x1a3]
    =================================
    0x185: v185(0x1a3) = CONST 
    0x188: v188(0xde0b6b3a7640000) = CONST 
    0x191: v191(0x4) = CONST 
    0x193: v193 = SLOAD v191(0x4)
    0x194: v194 = CALLVALUE 
    0x195: v195 = MUL v194, v193
    0x196: v196(0x884) = CONST 
    0x19c: v19c(0xffffffff) = CONST 
    0x1a1: v1a1(0x884) = AND v19c(0xffffffff), v196(0x884)
    0x1a2: v1a2_0 = CALLPRIVATE v1a1(0x884), v188(0xde0b6b3a7640000), v195, v185(0x1a3)

    Begin block 0x1a3
    prev=[0x184], succ=[0x1b2, 0x1b6]
    =================================
    0x1a6: v1a6(0x1) = CONST 
    0x1a8: v1a8 = SLOAD v1a6(0x1)
    0x1aa: v1aa = GT v1a2_0, v1a8
    0x1ab: v1ab = ISZERO v1aa
    0x1ac: v1ac = ISZERO v1ab
    0x1ad: v1ad = ISZERO v1ac
    0x1ae: v1ae(0x1b6) = CONST 
    0x1b1: JUMPI v1ae(0x1b6), v1ad

    Begin block 0x1b2
    prev=[0x1a3], succ=[]
    =================================
    0x1b2: v1b2(0x0) = CONST 
    0x1b5: REVERT v1b2(0x0), v1b2(0x0)

    Begin block 0x1b6
    prev=[0x1a3], succ=[0x89f]
    =================================
    0x1b8: v1b8(0x6) = CONST 
    0x1ba: v1ba(0x0) = CONST 
    0x1bc: v1bc = CALLER 
    0x1bd: v1bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d2: v1d2 = AND v1bd(0xffffffffffffffffffffffffffffffffffffffff), v1bc
    0x1d3: v1d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e8: v1e8 = AND v1d3(0xffffffffffffffffffffffffffffffffffffffff), v1d2
    0x1ea: MSTORE v1ba(0x0), v1e8
    0x1eb: v1eb(0x20) = CONST 
    0x1ed: v1ed(0x20) = ADD v1eb(0x20), v1ba(0x0)
    0x1f0: MSTORE v1ed(0x20), v1b8(0x6)
    0x1f1: v1f1(0x20) = CONST 
    0x1f3: v1f3(0x40) = ADD v1f1(0x20), v1ed(0x20)
    0x1f4: v1f4(0x0) = CONST 
    0x1f6: v1f6 = SHA3 v1f4(0x0), v1f3(0x40)
    0x1f7: v1f7(0x0) = CONST 
    0x1fb: v1fb = SLOAD v1f6
    0x1fc: v1fc = ADD v1fb, v1a2_0
    0x202: SSTORE v1f6, v1fc
    0x204: v204(0x218) = CONST 
    0x208: v208(0x1) = CONST 
    0x20a: v20a = SLOAD v208(0x1)
    0x20b: v20b(0x89f) = CONST 
    0x211: v211(0xffffffff) = CONST 
    0x216: v216(0x89f) = AND v211(0xffffffff), v20b(0x89f)
    0x217: JUMP v216(0x89f)

    Begin block 0x89f
    prev=[0x1b6], succ=[0x8ac, 0x8ad]
    =================================
    0x8a0: v8a0(0x0) = CONST 
    0x8a4: v8a4 = GT v1a2_0, v20a
    0x8a5: v8a5 = ISZERO v8a4
    0x8a6: v8a6 = ISZERO v8a5
    0x8a7: v8a7 = ISZERO v8a6
    0x8a8: v8a8(0x8ad) = CONST 
    0x8ab: JUMPI v8a8(0x8ad), v8a7

    Begin block 0x8ac
    prev=[0x89f], succ=[]
    =================================
    0x8ac: THROW 

    Begin block 0x8ad
    prev=[0x89f], succ=[0x218]
    =================================
    0x8b0: v8b0 = SUB v20a, v1a2_0
    0x8b7: JUMP v204(0x218)

    Begin block 0x218
    prev=[0x8ad], succ=[]
    =================================
    0x219: v219(0x1) = CONST 
    0x21d: SSTORE v219(0x1), v8b0
    0x220: STOP 

}

function 0x14c2(v14c2arg0, v14c2arg1, v14c2arg2) private {
    Begin block 0x14c2
    prev=[], succ=[0x150e0x14c2, 0x15120x14c2]
    =================================
    0x14c3: v14c3(0x0) = CONST 
    0x14c6: v14c6(0x6) = CONST 
    0x14c8: v14c8(0x0) = CONST 
    0x14ca: v14ca = CALLER 
    0x14cb: v14cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e0: v14e0 = AND v14cb(0xffffffffffffffffffffffffffffffffffffffff), v14ca
    0x14e1: v14e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f6: v14f6 = AND v14e1(0xffffffffffffffffffffffffffffffffffffffff), v14e0
    0x14f8: MSTORE v14c8(0x0), v14f6
    0x14f9: v14f9(0x20) = CONST 
    0x14fb: v14fb(0x20) = ADD v14f9(0x20), v14c8(0x0)
    0x14fe: MSTORE v14fb(0x20), v14c6(0x6)
    0x14ff: v14ff(0x20) = CONST 
    0x1501: v1501(0x40) = ADD v14ff(0x20), v14fb(0x20)
    0x1502: v1502(0x0) = CONST 
    0x1504: v1504 = SHA3 v1502(0x0), v1501(0x40)
    0x1505: v1505 = SLOAD v1504
    0x1506: v1506 = LT v1505, v14c2arg0
    0x1507: v1507 = ISZERO v1506
    0x1508: v1508 = ISZERO v1507
    0x1509: v1509 = ISZERO v1508
    0x150a: v150a(0x1512) = CONST 
    0x150d: JUMPI v150a(0x1512), v1509

    Begin block 0x150e0x14c2
    prev=[0x14c2], succ=[]
    =================================
    0x150e0x14c2: v14c2150e(0x0) = CONST 
    0x15110x14c2: REVERT v14c2150e(0x0), v14c2150e(0x0)

    Begin block 0x15120x14c2
    prev=[0x14c2], succ=[0x156d0x14c2, 0x15710x14c2]
    =================================
    0x15130x14c2: v14c21513(0x0) = CONST 
    0x15150x14c2: v14c21515(0x1) = ISZERO v14c21513(0x0)
    0x15160x14c2: v14c21516(0x0) = ISZERO v14c21515(0x1)
    0x15170x14c2: v14c21517(0x9) = CONST 
    0x15190x14c2: v14c21519(0x0) = CONST 
    0x151b0x14c2: v14c2151b = CALLER 
    0x151c0x14c2: v14c2151c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15310x14c2: v14c21531 = AND v14c2151c(0xffffffffffffffffffffffffffffffffffffffff), v14c2151b
    0x15320x14c2: v14c21532(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15470x14c2: v14c21547 = AND v14c21532(0xffffffffffffffffffffffffffffffffffffffff), v14c21531
    0x15490x14c2: MSTORE v14c21519(0x0), v14c21547
    0x154a0x14c2: v14c2154a(0x20) = CONST 
    0x154c0x14c2: v14c2154c(0x20) = ADD v14c2154a(0x20), v14c21519(0x0)
    0x154f0x14c2: MSTORE v14c2154c(0x20), v14c21517(0x9)
    0x15500x14c2: v14c21550(0x20) = CONST 
    0x15520x14c2: v14c21552(0x40) = ADD v14c21550(0x20), v14c2154c(0x20)
    0x15530x14c2: v14c21553(0x0) = CONST 
    0x15550x14c2: v14c21555 = SHA3 v14c21553(0x0), v14c21552(0x40)
    0x15560x14c2: v14c21556(0x0) = CONST 
    0x15590x14c2: v14c21559 = SLOAD v14c21555
    0x155b0x14c2: v14c2155b(0x100) = CONST 
    0x155e0x14c2: v14c2155e(0x1) = EXP v14c2155b(0x100), v14c21556(0x0)
    0x15600x14c2: v14c21560 = DIV v14c21559, v14c2155e(0x1)
    0x15610x14c2: v14c21561(0xff) = CONST 
    0x15630x14c2: v14c21563 = AND v14c21561(0xff), v14c21560
    0x15640x14c2: v14c21564 = ISZERO v14c21563
    0x15650x14c2: v14c21565 = ISZERO v14c21564
    0x15660x14c2: v14c21566 = EQ v14c21565, v14c21516(0x0)
    0x15670x14c2: v14c21567 = ISZERO v14c21566
    0x15680x14c2: v14c21568 = ISZERO v14c21567
    0x15690x14c2: v14c21569(0x1571) = CONST 
    0x156c0x14c2: JUMPI v14c21569(0x1571), v14c21568

    Begin block 0x156d0x14c2
    prev=[0x15120x14c2], succ=[]
    =================================
    0x156d0x14c2: v14c2156d(0x0) = CONST 
    0x15700x14c2: REVERT v14c2156d(0x0), v14c2156d(0x0)

    Begin block 0x15710x14c2
    prev=[0x15120x14c2], succ=[]
    =================================
    0x15730x14c2: v14c21573(0x6) = CONST 
    0x15750x14c2: v14c21575(0x0) = CONST 
    0x15770x14c2: v14c21577 = CALLER 
    0x15780x14c2: v14c21578(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x158d0x14c2: v14c2158d = AND v14c21578(0xffffffffffffffffffffffffffffffffffffffff), v14c21577
    0x158e0x14c2: v14c2158e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a30x14c2: v14c215a3 = AND v14c2158e(0xffffffffffffffffffffffffffffffffffffffff), v14c2158d
    0x15a50x14c2: MSTORE v14c21575(0x0), v14c215a3
    0x15a60x14c2: v14c215a6(0x20) = CONST 
    0x15a80x14c2: v14c215a8(0x20) = ADD v14c215a6(0x20), v14c21575(0x0)
    0x15ab0x14c2: MSTORE v14c215a8(0x20), v14c21573(0x6)
    0x15ac0x14c2: v14c215ac(0x20) = CONST 
    0x15ae0x14c2: v14c215ae(0x40) = ADD v14c215ac(0x20), v14c215a8(0x20)
    0x15af0x14c2: v14c215af(0x0) = CONST 
    0x15b10x14c2: v14c215b1 = SHA3 v14c215af(0x0), v14c215ae(0x40)
    0x15b20x14c2: v14c215b2(0x0) = CONST 
    0x15b60x14c2: v14c215b6 = SLOAD v14c215b1
    0x15b70x14c2: v14c215b7 = SUB v14c215b6, v14c2arg0
    0x15bd0x14c2: SSTORE v14c215b1, v14c215b7
    0x15c00x14c2: v14c215c0(0x6) = CONST 
    0x15c20x14c2: v14c215c2(0x0) = CONST 
    0x15c50x14c2: v14c215c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15da0x14c2: v14c215da = AND v14c215c5(0xffffffffffffffffffffffffffffffffffffffff), v14c2arg1
    0x15db0x14c2: v14c215db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15f00x14c2: v14c215f0 = AND v14c215db(0xffffffffffffffffffffffffffffffffffffffff), v14c215da
    0x15f20x14c2: MSTORE v14c215c2(0x0), v14c215f0
    0x15f30x14c2: v14c215f3(0x20) = CONST 
    0x15f50x14c2: v14c215f5(0x20) = ADD v14c215f3(0x20), v14c215c2(0x0)
    0x15f80x14c2: MSTORE v14c215f5(0x20), v14c215c0(0x6)
    0x15f90x14c2: v14c215f9(0x20) = CONST 
    0x15fb0x14c2: v14c215fb(0x40) = ADD v14c215f9(0x20), v14c215f5(0x20)
    0x15fc0x14c2: v14c215fc(0x0) = CONST 
    0x15fe0x14c2: v14c215fe = SHA3 v14c215fc(0x0), v14c215fb(0x40)
    0x15ff0x14c2: v14c215ff(0x0) = CONST 
    0x16030x14c2: v14c21603 = SLOAD v14c215fe
    0x16040x14c2: v14c21604 = ADD v14c21603, v14c2arg0
    0x160a0x14c2: SSTORE v14c215fe, v14c21604
    0x160d0x14c2: v14c2160d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16220x14c2: v14c21622 = AND v14c2160d(0xffffffffffffffffffffffffffffffffffffffff), v14c2arg1
    0x16230x14c2: v14c21623 = CALLER 
    0x16240x14c2: v14c21624(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16390x14c2: v14c21639 = AND v14c21624(0xffffffffffffffffffffffffffffffffffffffff), v14c21623
    0x163a0x14c2: v14c2163a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x165c0x14c2: v14c2165c(0x40) = CONST 
    0x165e0x14c2: v14c2165e = MLOAD v14c2165c(0x40)
    0x16620x14c2: MSTORE v14c2165e, v14c2arg0
    0x16630x14c2: v14c21663(0x20) = CONST 
    0x16650x14c2: v14c21665 = ADD v14c21663(0x20), v14c2165e
    0x16690x14c2: v14c21669(0x40) = CONST 
    0x166b0x14c2: v14c2166b = MLOAD v14c21669(0x40)
    0x166e0x14c2: v14c2166e = SUB v14c21665, v14c2166b
    0x16700x14c2: LOG3 v14c2166b, v14c2166e, v14c2163a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v14c21639, v14c21622
    0x16710x14c2: v14c21671(0x1) = CONST 
    0x16790x14c2: RETURNPRIVATE v14c2arg2, v14c21671(0x1)

}

function name()() public {
    Begin block 0x221
    prev=[], succ=[0x228, 0x22c]
    =================================
    0x222: v222 = CALLVALUE 
    0x223: v223 = ISZERO v222
    0x224: v224(0x22c) = CONST 
    0x227: JUMPI v224(0x22c), v223

    Begin block 0x228
    prev=[0x221], succ=[]
    =================================
    0x228: v228(0x0) = CONST 
    0x22b: REVERT v228(0x0), v228(0x0)

    Begin block 0x22c
    prev=[0x221], succ=[0x234]
    =================================
    0x22d: v22d(0x234) = CONST 
    0x230: v230(0x8b8) = CONST 
    0x233: v233_0, v233_1 = CALLPRIVATE v230(0x8b8), v22d(0x234)

    Begin block 0x234
    prev=[0x22c], succ=[0x259]
    =================================
    0x235: v235(0x40) = CONST 
    0x237: v237 = MLOAD v235(0x40)
    0x23a: v23a(0x20) = CONST 
    0x23c: v23c = ADD v23a(0x20), v237
    0x23f: v23f = SUB v23c, v237
    0x241: MSTORE v237, v23f
    0x245: v245 = MLOAD v233_0
    0x247: MSTORE v23c, v245
    0x248: v248(0x20) = CONST 
    0x24a: v24a = ADD v248(0x20), v23c
    0x24e: v24e = MLOAD v233_0
    0x250: v250(0x20) = CONST 
    0x252: v252 = ADD v250(0x20), v233_0
    0x257: v257(0x0) = CONST 
    0x3a30: v3a30(0x259) = CONST 
    0x3a50: JUMP v3a30(0x259)

    Begin block 0x259
    prev=[0x234, 0x262], succ=[0x262, 0x274]
    =================================
    0x259_0x0: v259_0 = PHI v257(0x0), v26d
    0x25c: v25c = LT v259_0, v24e
    0x25d: v25d = ISZERO v25c
    0x25e: v25e(0x274) = CONST 
    0x261: JUMPI v25e(0x274), v25d

    Begin block 0x262
    prev=[0x259], succ=[0x259]
    =================================
    0x262_0x0: v262_0 = PHI v257(0x0), v26d
    0x264: v264 = ADD v252, v262_0
    0x265: v265 = MLOAD v264
    0x268: v268 = ADD v24a, v262_0
    0x269: MSTORE v268, v265
    0x26a: v26a(0x20) = CONST 
    0x26d: v26d = ADD v262_0, v26a(0x20)
    0x270: v270(0x259) = CONST 
    0x273: JUMP v270(0x259)

    Begin block 0x274
    prev=[0x259], succ=[0x288, 0x2a1]
    =================================
    0x27d: v27d = ADD v24e, v24a
    0x27f: v27f(0x1f) = CONST 
    0x281: v281 = AND v27f(0x1f), v24e
    0x283: v283 = ISZERO v281
    0x284: v284(0x2a1) = CONST 
    0x287: JUMPI v284(0x2a1), v283

    Begin block 0x288
    prev=[0x274], succ=[0x2a1]
    =================================
    0x28a: v28a = SUB v27d, v281
    0x28c: v28c = MLOAD v28a
    0x28d: v28d(0x1) = CONST 
    0x290: v290(0x20) = CONST 
    0x292: v292 = SUB v290(0x20), v281
    0x293: v293(0x100) = CONST 
    0x296: v296 = EXP v293(0x100), v292
    0x297: v297 = SUB v296, v28d(0x1)
    0x298: v298 = NOT v297
    0x299: v299 = AND v298, v28c
    0x29b: MSTORE v28a, v299
    0x29c: v29c(0x20) = CONST 
    0x29e: v29e = ADD v29c(0x20), v28a
    0x4430: v4430(0x2a1) = CONST 
    0x4450: JUMP v4430(0x2a1)

    Begin block 0x2a1
    prev=[0x274, 0x288], succ=[]
    =================================
    0x2a1_0x1: v2a1_1 = PHI v27d, v29e
    0x2a7: v2a7(0x40) = CONST 
    0x2a9: v2a9 = MLOAD v2a7(0x40)
    0x2ac: v2ac = SUB v2a1_1, v2a9
    0x2ae: RETURN v2a9, v2ac

}

function approve(address,uint256)() public {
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
    prev=[0x2af], succ=[0x956]
    =================================
    0x2bb: v2bb(0x2ef) = CONST 
    0x2be: v2be(0x4) = CONST 
    0x2c2: v2c2 = CALLDATALOAD v2be(0x4)
    0x2c3: v2c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d8: v2d8 = AND v2c3(0xffffffffffffffffffffffffffffffffffffffff), v2c2
    0x2da: v2da(0x20) = CONST 
    0x2dc: v2dc(0x24) = ADD v2da(0x20), v2be(0x4)
    0x2e1: v2e1 = CALLDATALOAD v2dc(0x24)
    0x2e3: v2e3(0x20) = CONST 
    0x2e5: v2e5(0x44) = ADD v2e3(0x20), v2dc(0x24)
    0x2eb: v2eb(0x956) = CONST 
    0x2ee: JUMP v2eb(0x956)

    Begin block 0x956
    prev=[0x2ba], succ=[0x9b2, 0x9b6]
    =================================
    0x957: v957(0x0) = CONST 
    0x95a: v95a(0x1) = ISZERO v957(0x0)
    0x95b: v95b(0x0) = ISZERO v95a(0x1)
    0x95c: v95c(0x9) = CONST 
    0x95e: v95e(0x0) = CONST 
    0x960: v960 = CALLER 
    0x961: v961(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x976: v976 = AND v961(0xffffffffffffffffffffffffffffffffffffffff), v960
    0x977: v977(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98c: v98c = AND v977(0xffffffffffffffffffffffffffffffffffffffff), v976
    0x98e: MSTORE v95e(0x0), v98c
    0x98f: v98f(0x20) = CONST 
    0x991: v991(0x20) = ADD v98f(0x20), v95e(0x0)
    0x994: MSTORE v991(0x20), v95c(0x9)
    0x995: v995(0x20) = CONST 
    0x997: v997(0x40) = ADD v995(0x20), v991(0x20)
    0x998: v998(0x0) = CONST 
    0x99a: v99a = SHA3 v998(0x0), v997(0x40)
    0x99b: v99b(0x0) = CONST 
    0x99e: v99e = SLOAD v99a
    0x9a0: v9a0(0x100) = CONST 
    0x9a3: v9a3(0x1) = EXP v9a0(0x100), v99b(0x0)
    0x9a5: v9a5 = DIV v99e, v9a3(0x1)
    0x9a6: v9a6(0xff) = CONST 
    0x9a8: v9a8 = AND v9a6(0xff), v9a5
    0x9a9: v9a9 = ISZERO v9a8
    0x9aa: v9aa = ISZERO v9a9
    0x9ab: v9ab = EQ v9aa, v95b(0x0)
    0x9ac: v9ac = ISZERO v9ab
    0x9ad: v9ad = ISZERO v9ac
    0x9ae: v9ae(0x9b6) = CONST 
    0x9b1: JUMPI v9ae(0x9b6), v9ad

    Begin block 0x9b2
    prev=[0x956], succ=[]
    =================================
    0x9b2: v9b2(0x0) = CONST 
    0x9b5: REVERT v9b2(0x0), v9b2(0x0)

    Begin block 0x9b6
    prev=[0x956], succ=[0x2ef]
    =================================
    0x9b8: v9b8(0x7) = CONST 
    0x9ba: v9ba(0x0) = CONST 
    0x9bc: v9bc = CALLER 
    0x9bd: v9bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d2: v9d2 = AND v9bd(0xffffffffffffffffffffffffffffffffffffffff), v9bc
    0x9d3: v9d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e8: v9e8 = AND v9d3(0xffffffffffffffffffffffffffffffffffffffff), v9d2
    0x9ea: MSTORE v9ba(0x0), v9e8
    0x9eb: v9eb(0x20) = CONST 
    0x9ed: v9ed(0x20) = ADD v9eb(0x20), v9ba(0x0)
    0x9f0: MSTORE v9ed(0x20), v9b8(0x7)
    0x9f1: v9f1(0x20) = CONST 
    0x9f3: v9f3(0x40) = ADD v9f1(0x20), v9ed(0x20)
    0x9f4: v9f4(0x0) = CONST 
    0x9f6: v9f6 = SHA3 v9f4(0x0), v9f3(0x40)
    0x9f7: v9f7(0x0) = CONST 
    0x9fa: v9fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa0f: va0f = AND v9fa(0xffffffffffffffffffffffffffffffffffffffff), v2d8
    0xa10: va10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa25: va25 = AND va10(0xffffffffffffffffffffffffffffffffffffffff), va0f
    0xa27: MSTORE v9f7(0x0), va25
    0xa28: va28(0x20) = CONST 
    0xa2a: va2a(0x20) = ADD va28(0x20), v9f7(0x0)
    0xa2d: MSTORE va2a(0x20), v9f6
    0xa2e: va2e(0x20) = CONST 
    0xa30: va30(0x40) = ADD va2e(0x20), va2a(0x20)
    0xa31: va31(0x0) = CONST 
    0xa33: va33 = SHA3 va31(0x0), va30(0x40)
    0xa36: SSTORE va33, v2e1
    0xa39: va39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4e: va4e = AND va39(0xffffffffffffffffffffffffffffffffffffffff), v2d8
    0xa4f: va4f = CALLER 
    0xa50: va50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa65: va65 = AND va50(0xffffffffffffffffffffffffffffffffffffffff), va4f
    0xa66: va66(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa88: va88(0x40) = CONST 
    0xa8a: va8a = MLOAD va88(0x40)
    0xa8e: MSTORE va8a, v2e1
    0xa8f: va8f(0x20) = CONST 
    0xa91: va91 = ADD va8f(0x20), va8a
    0xa95: va95(0x40) = CONST 
    0xa97: va97 = MLOAD va95(0x40)
    0xa9a: va9a = SUB va91, va97
    0xa9c: LOG3 va97, va9a, va66(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va65, va4e
    0xa9d: va9d(0x1) = CONST 
    0xaa5: JUMP v2bb(0x2ef)

    Begin block 0x2ef
    prev=[0x9b6], succ=[]
    =================================
    0x2f0: v2f0(0x40) = CONST 
    0x2f2: v2f2 = MLOAD v2f0(0x40)
    0x2f5: v2f5 = ISZERO va9d(0x1)
    0x2f6: v2f6 = ISZERO v2f5
    0x2f7: v2f7 = ISZERO v2f6
    0x2f8: v2f8 = ISZERO v2f7
    0x2fa: MSTORE v2f2, v2f8
    0x2fb: v2fb(0x20) = CONST 
    0x2fd: v2fd = ADD v2fb(0x20), v2f2
    0x301: v301(0x40) = CONST 
    0x303: v303 = MLOAD v301(0x40)
    0x306: v306 = SUB v2fd, v303
    0x308: RETURN v303, v306

}

function totalSupply()() public {
    Begin block 0x309
    prev=[], succ=[0x310, 0x314]
    =================================
    0x30a: v30a = CALLVALUE 
    0x30b: v30b = ISZERO v30a
    0x30c: v30c(0x314) = CONST 
    0x30f: JUMPI v30c(0x314), v30b

    Begin block 0x310
    prev=[0x309], succ=[]
    =================================
    0x310: v310(0x0) = CONST 
    0x313: REVERT v310(0x0), v310(0x0)

    Begin block 0x314
    prev=[0x309], succ=[0xaa6]
    =================================
    0x315: v315(0x31c) = CONST 
    0x318: v318(0xaa6) = CONST 
    0x31b: JUMP v318(0xaa6)

    Begin block 0xaa6
    prev=[0x314], succ=[0x31c]
    =================================
    0xaa7: vaa7(0x0) = CONST 
    0xaaa: vaaa = SLOAD vaa7(0x0)
    0xaae: JUMP v315(0x31c)

    Begin block 0x31c
    prev=[0xaa6], succ=[]
    =================================
    0x31d: v31d(0x40) = CONST 
    0x31f: v31f = MLOAD v31d(0x40)
    0x323: MSTORE v31f, vaaa
    0x324: v324(0x20) = CONST 
    0x326: v326 = ADD v324(0x20), v31f
    0x32a: v32a(0x40) = CONST 
    0x32c: v32c = MLOAD v32a(0x40)
    0x32f: v32f = SUB v326, v32c
    0x331: RETURN v32c, v32f

}

function founderLockance(address)() public {
    Begin block 0x332
    prev=[], succ=[0x339, 0x33d]
    =================================
    0x333: v333 = CALLVALUE 
    0x334: v334 = ISZERO v333
    0x335: v335(0x33d) = CONST 
    0x338: JUMPI v335(0x33d), v334

    Begin block 0x339
    prev=[0x332], succ=[]
    =================================
    0x339: v339(0x0) = CONST 
    0x33c: REVERT v339(0x0), v339(0x0)

    Begin block 0x33d
    prev=[0x332], succ=[0xaaf]
    =================================
    0x33e: v33e(0x369) = CONST 
    0x341: v341(0x4) = CONST 
    0x345: v345 = CALLDATALOAD v341(0x4)
    0x346: v346(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35b: v35b = AND v346(0xffffffffffffffffffffffffffffffffffffffff), v345
    0x35d: v35d(0x20) = CONST 
    0x35f: v35f(0x24) = ADD v35d(0x20), v341(0x4)
    0x365: v365(0xaaf) = CONST 
    0x368: JUMP v365(0xaaf)

    Begin block 0xaaf
    prev=[0x33d], succ=[0x369]
    =================================
    0xab0: vab0(0x8) = CONST 
    0xab2: vab2(0x20) = CONST 
    0xab4: MSTORE vab2(0x20), vab0(0x8)
    0xab6: vab6(0x0) = CONST 
    0xab8: MSTORE vab6(0x0), v35b
    0xab9: vab9(0x40) = CONST 
    0xabb: vabb(0x0) = CONST 
    0xabd: vabd = SHA3 vabb(0x0), vab9(0x40)
    0xabe: vabe(0x0) = CONST 
    0xac5: vac5(0x0) = CONST 
    0xac7: vac7 = ADD vac5(0x0), vabd
    0xac8: vac8 = SLOAD vac7
    0xacb: vacb(0x1) = CONST 
    0xacd: vacd = ADD vacb(0x1), vabd
    0xace: vace = SLOAD vacd
    0xad1: vad1(0x2) = CONST 
    0xad3: vad3 = ADD vad1(0x2), vabd
    0xad4: vad4 = SLOAD vad3
    0xad7: vad7(0x3) = CONST 
    0xad9: vad9 = ADD vad7(0x3), vabd
    0xada: vada = SLOAD vad9
    0xadd: vadd(0x4) = CONST 
    0xadf: vadf = ADD vadd(0x4), vabd
    0xae0: vae0 = SLOAD vadf
    0xae4: JUMP v33e(0x369)

    Begin block 0x369
    prev=[0xaaf], succ=[]
    =================================
    0x36a: v36a(0x40) = CONST 
    0x36c: v36c = MLOAD v36a(0x40)
    0x370: MSTORE v36c, vac8
    0x371: v371(0x20) = CONST 
    0x373: v373 = ADD v371(0x20), v36c
    0x376: MSTORE v373, vace
    0x377: v377(0x20) = CONST 
    0x379: v379 = ADD v377(0x20), v373
    0x37c: MSTORE v379, vad4
    0x37d: v37d(0x20) = CONST 
    0x37f: v37f = ADD v37d(0x20), v379
    0x382: MSTORE v37f, vada
    0x383: v383(0x20) = CONST 
    0x385: v385 = ADD v383(0x20), v37f
    0x388: MSTORE v385, vae0
    0x389: v389(0x20) = CONST 
    0x38b: v38b = ADD v389(0x20), v385
    0x393: v393(0x40) = CONST 
    0x395: v395 = MLOAD v393(0x40)
    0x398: v398 = SUB v38b, v395
    0x39a: RETURN v395, v398

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x39b
    prev=[], succ=[0x3a2, 0x3a6]
    =================================
    0x39c: v39c = CALLVALUE 
    0x39d: v39d = ISZERO v39c
    0x39e: v39e(0x3a6) = CONST 
    0x3a1: JUMPI v39e(0x3a6), v39d

    Begin block 0x3a2
    prev=[0x39b], succ=[]
    =================================
    0x3a2: v3a2(0x0) = CONST 
    0x3a5: REVERT v3a2(0x0), v3a2(0x0)

    Begin block 0x3a6
    prev=[0x39b], succ=[0xae5]
    =================================
    0x3a7: v3a7(0x3fa) = CONST 
    0x3aa: v3aa(0x4) = CONST 
    0x3ae: v3ae = CALLDATALOAD v3aa(0x4)
    0x3af: v3af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c4: v3c4 = AND v3af(0xffffffffffffffffffffffffffffffffffffffff), v3ae
    0x3c6: v3c6(0x20) = CONST 
    0x3c8: v3c8(0x24) = ADD v3c6(0x20), v3aa(0x4)
    0x3cd: v3cd = CALLDATALOAD v3c8(0x24)
    0x3ce: v3ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e3: v3e3 = AND v3ce(0xffffffffffffffffffffffffffffffffffffffff), v3cd
    0x3e5: v3e5(0x20) = CONST 
    0x3e7: v3e7(0x44) = ADD v3e5(0x20), v3c8(0x24)
    0x3ec: v3ec = CALLDATALOAD v3e7(0x44)
    0x3ee: v3ee(0x20) = CONST 
    0x3f0: v3f0(0x64) = ADD v3ee(0x20), v3e7(0x44)
    0x3f6: v3f6(0xae5) = CONST 
    0x3f9: JUMP v3f6(0xae5)

    Begin block 0xae5
    prev=[0x3a6], succ=[0xbb1, 0xbb6]
    =================================
    0xae6: vae6(0x0) = CONST 
    0xae9: vae9(0x7) = CONST 
    0xaeb: vaeb(0x0) = CONST 
    0xaee: vaee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb03: vb03 = AND vaee(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0xb04: vb04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb19: vb19 = AND vb04(0xffffffffffffffffffffffffffffffffffffffff), vb03
    0xb1b: MSTORE vaeb(0x0), vb19
    0xb1c: vb1c(0x20) = CONST 
    0xb1e: vb1e(0x20) = ADD vb1c(0x20), vaeb(0x0)
    0xb21: MSTORE vb1e(0x20), vae9(0x7)
    0xb22: vb22(0x20) = CONST 
    0xb24: vb24(0x40) = ADD vb22(0x20), vb1e(0x20)
    0xb25: vb25(0x0) = CONST 
    0xb27: vb27 = SHA3 vb25(0x0), vb24(0x40)
    0xb28: vb28(0x0) = CONST 
    0xb2a: vb2a = CALLER 
    0xb2b: vb2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb40: vb40 = AND vb2b(0xffffffffffffffffffffffffffffffffffffffff), vb2a
    0xb41: vb41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb56: vb56 = AND vb41(0xffffffffffffffffffffffffffffffffffffffff), vb40
    0xb58: MSTORE vb28(0x0), vb56
    0xb59: vb59(0x20) = CONST 
    0xb5b: vb5b(0x20) = ADD vb59(0x20), vb28(0x0)
    0xb5e: MSTORE vb5b(0x20), vb27
    0xb5f: vb5f(0x20) = CONST 
    0xb61: vb61(0x40) = ADD vb5f(0x20), vb5b(0x20)
    0xb62: vb62(0x0) = CONST 
    0xb64: vb64 = SHA3 vb62(0x0), vb61(0x40)
    0xb65: vb65 = SLOAD vb64
    0xb69: vb69(0x6) = CONST 
    0xb6b: vb6b(0x0) = CONST 
    0xb6e: vb6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb83: vb83 = AND vb6e(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0xb84: vb84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb99: vb99 = AND vb84(0xffffffffffffffffffffffffffffffffffffffff), vb83
    0xb9b: MSTORE vb6b(0x0), vb99
    0xb9c: vb9c(0x20) = CONST 
    0xb9e: vb9e(0x20) = ADD vb9c(0x20), vb6b(0x0)
    0xba1: MSTORE vb9e(0x20), vb69(0x6)
    0xba2: vba2(0x20) = CONST 
    0xba4: vba4(0x40) = ADD vba2(0x20), vb9e(0x20)
    0xba5: vba5(0x0) = CONST 
    0xba7: vba7 = SHA3 vba5(0x0), vba4(0x40)
    0xba8: vba8 = SLOAD vba7
    0xba9: vba9 = LT vba8, v3ec
    0xbaa: vbaa = ISZERO vba9
    0xbac: vbac = ISZERO vbaa
    0xbad: vbad(0xbb6) = CONST 
    0xbb0: JUMPI vbad(0xbb6), vbac

    Begin block 0xbb1
    prev=[0xae5], succ=[0xbb6]
    =================================
    0xbb4: vbb4 = LT vb65, v3ec
    0xbb5: vbb5 = ISZERO vbb4
    0x7630: v7630(0xbb6) = CONST 
    0x7650: JUMP v7630(0xbb6)

    Begin block 0xbb6
    prev=[0xae5, 0xbb1], succ=[0xbbd, 0xbc1]
    =================================
    0xbb6_0x0: vbb6_0 = PHI vbaa, vbb5
    0xbb7: vbb7 = ISZERO vbb6_0
    0xbb8: vbb8 = ISZERO vbb7
    0xbb9: vbb9(0xbc1) = CONST 
    0xbbc: JUMPI vbb9(0xbc1), vbb8

    Begin block 0xbbd
    prev=[0xbb6], succ=[]
    =================================
    0xbbd: vbbd(0x0) = CONST 
    0xbc0: REVERT vbbd(0x0), vbbd(0x0)

    Begin block 0xbc1
    prev=[0xbb6], succ=[0xc84, 0xd0e]
    =================================
    0xbc3: vbc3(0x6) = CONST 
    0xbc5: vbc5(0x0) = CONST 
    0xbc8: vbc8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbdd: vbdd = AND vbc8(0xffffffffffffffffffffffffffffffffffffffff), v3e3
    0xbde: vbde(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf3: vbf3 = AND vbde(0xffffffffffffffffffffffffffffffffffffffff), vbdd
    0xbf5: MSTORE vbc5(0x0), vbf3
    0xbf6: vbf6(0x20) = CONST 
    0xbf8: vbf8(0x20) = ADD vbf6(0x20), vbc5(0x0)
    0xbfb: MSTORE vbf8(0x20), vbc3(0x6)
    0xbfc: vbfc(0x20) = CONST 
    0xbfe: vbfe(0x40) = ADD vbfc(0x20), vbf8(0x20)
    0xbff: vbff(0x0) = CONST 
    0xc01: vc01 = SHA3 vbff(0x0), vbfe(0x40)
    0xc02: vc02(0x0) = CONST 
    0xc06: vc06 = SLOAD vc01
    0xc07: vc07 = ADD vc06, v3ec
    0xc0d: SSTORE vc01, vc07
    0xc10: vc10(0x6) = CONST 
    0xc12: vc12(0x0) = CONST 
    0xc15: vc15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc2a: vc2a = AND vc15(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0xc2b: vc2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc40: vc40 = AND vc2b(0xffffffffffffffffffffffffffffffffffffffff), vc2a
    0xc42: MSTORE vc12(0x0), vc40
    0xc43: vc43(0x20) = CONST 
    0xc45: vc45(0x20) = ADD vc43(0x20), vc12(0x0)
    0xc48: MSTORE vc45(0x20), vc10(0x6)
    0xc49: vc49(0x20) = CONST 
    0xc4b: vc4b(0x40) = ADD vc49(0x20), vc45(0x20)
    0xc4c: vc4c(0x0) = CONST 
    0xc4e: vc4e = SHA3 vc4c(0x0), vc4b(0x40)
    0xc4f: vc4f(0x0) = CONST 
    0xc53: vc53 = SLOAD vc4e
    0xc54: vc54 = SUB vc53, v3ec
    0xc5a: SSTORE vc4e, vc54
    0xc5c: vc5c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7e: vc7e = LT vb65, vc5c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xc7f: vc7f = ISZERO vc7e
    0xc80: vc80(0xd0e) = CONST 
    0xc83: JUMPI vc80(0xd0e), vc7f

    Begin block 0xc84
    prev=[0xbc1], succ=[0xd0e]
    =================================
    0xc85: vc85(0x7) = CONST 
    0xc87: vc87(0x0) = CONST 
    0xc8a: vc8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9f: vc9f = AND vc8a(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0xca0: vca0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb5: vcb5 = AND vca0(0xffffffffffffffffffffffffffffffffffffffff), vc9f
    0xcb7: MSTORE vc87(0x0), vcb5
    0xcb8: vcb8(0x20) = CONST 
    0xcba: vcba(0x20) = ADD vcb8(0x20), vc87(0x0)
    0xcbd: MSTORE vcba(0x20), vc85(0x7)
    0xcbe: vcbe(0x20) = CONST 
    0xcc0: vcc0(0x40) = ADD vcbe(0x20), vcba(0x20)
    0xcc1: vcc1(0x0) = CONST 
    0xcc3: vcc3 = SHA3 vcc1(0x0), vcc0(0x40)
    0xcc4: vcc4(0x0) = CONST 
    0xcc6: vcc6 = CALLER 
    0xcc7: vcc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcdc: vcdc = AND vcc7(0xffffffffffffffffffffffffffffffffffffffff), vcc6
    0xcdd: vcdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf2: vcf2 = AND vcdd(0xffffffffffffffffffffffffffffffffffffffff), vcdc
    0xcf4: MSTORE vcc4(0x0), vcf2
    0xcf5: vcf5(0x20) = CONST 
    0xcf7: vcf7(0x20) = ADD vcf5(0x20), vcc4(0x0)
    0xcfa: MSTORE vcf7(0x20), vcc3
    0xcfb: vcfb(0x20) = CONST 
    0xcfd: vcfd(0x40) = ADD vcfb(0x20), vcf7(0x20)
    0xcfe: vcfe(0x0) = CONST 
    0xd00: vd00 = SHA3 vcfe(0x0), vcfd(0x40)
    0xd01: vd01(0x0) = CONST 
    0xd05: vd05 = SLOAD vd00
    0xd06: vd06 = SUB vd05, v3ec
    0xd0c: SSTORE vd00, vd06
    0x8030: v8030(0xd0e) = CONST 
    0x8050: JUMP v8030(0xd0e)

    Begin block 0xd0e
    prev=[0xbc1, 0xc84], succ=[0x3fa]
    =================================
    0xd10: vd10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd25: vd25 = AND vd10(0xffffffffffffffffffffffffffffffffffffffff), v3e3
    0xd27: vd27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd3c: vd3c = AND vd27(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0xd3d: vd3d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xd5f: vd5f(0x40) = CONST 
    0xd61: vd61 = MLOAD vd5f(0x40)
    0xd65: MSTORE vd61, v3ec
    0xd66: vd66(0x20) = CONST 
    0xd68: vd68 = ADD vd66(0x20), vd61
    0xd6c: vd6c(0x40) = CONST 
    0xd6e: vd6e = MLOAD vd6c(0x40)
    0xd71: vd71 = SUB vd68, vd6e
    0xd73: LOG3 vd6e, vd71, vd3d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vd3c, vd25
    0xd74: vd74(0x1) = CONST 
    0xd7e: JUMP v3a7(0x3fa)

    Begin block 0x3fa
    prev=[0xd0e], succ=[]
    =================================
    0x3fb: v3fb(0x40) = CONST 
    0x3fd: v3fd = MLOAD v3fb(0x40)
    0x400: v400 = ISZERO vd74(0x1)
    0x401: v401 = ISZERO v400
    0x402: v402 = ISZERO v401
    0x403: v403 = ISZERO v402
    0x405: MSTORE v3fd, v403
    0x406: v406(0x20) = CONST 
    0x408: v408 = ADD v406(0x20), v3fd
    0x40c: v40c(0x40) = CONST 
    0x40e: v40e = MLOAD v40c(0x40)
    0x411: v411 = SUB v408, v40e
    0x413: RETURN v40e, v411

}

function multisend(address[],uint256)() public {
    Begin block 0x414
    prev=[], succ=[0x41b, 0x41f]
    =================================
    0x415: v415 = CALLVALUE 
    0x416: v416 = ISZERO v415
    0x417: v417(0x41f) = CONST 
    0x41a: JUMPI v417(0x41f), v416

    Begin block 0x41b
    prev=[0x414], succ=[]
    =================================
    0x41b: v41b(0x0) = CONST 
    0x41e: REVERT v41b(0x0), v41b(0x0)

    Begin block 0x41f
    prev=[0x414], succ=[0x475]
    =================================
    0x420: v420(0x475) = CONST 
    0x423: v423(0x4) = CONST 
    0x427: v427 = CALLDATALOAD v423(0x4)
    0x429: v429(0x20) = CONST 
    0x42b: v42b(0x24) = ADD v429(0x20), v423(0x4)
    0x42e: v42e = ADD v423(0x4), v427
    0x430: v430 = CALLDATALOAD v42e
    0x432: v432(0x20) = CONST 
    0x434: v434 = ADD v432(0x20), v42e
    0x438: v438(0x20) = CONST 
    0x43a: v43a = MUL v438(0x20), v430
    0x43b: v43b(0x20) = CONST 
    0x43d: v43d = ADD v43b(0x20), v43a
    0x43e: v43e(0x40) = CONST 
    0x440: v440 = MLOAD v43e(0x40)
    0x443: v443 = ADD v440, v43d
    0x444: v444(0x40) = CONST 
    0x446: MSTORE v444(0x40), v443
    0x44e: MSTORE v440, v430
    0x44f: v44f(0x20) = CONST 
    0x451: v451 = ADD v44f(0x20), v440
    0x454: v454(0x20) = CONST 
    0x456: v456 = MUL v454(0x20), v430
    0x45a: CALLDATACOPY v451, v434, v456
    0x45c: v45c = ADD v451, v456
    0x467: v467 = CALLDATALOAD v42b(0x24)
    0x469: v469(0x20) = CONST 
    0x46b: v46b(0x44) = ADD v469(0x20), v42b(0x24)
    0x471: v471(0xd7f) = CONST 
    0x474: CALLPRIVATE v471(0xd7f), v467, v440, v420(0x475)

    Begin block 0x475
    prev=[0x41f], succ=[]
    =================================
    0x476: STOP 

}

function decimals()() public {
    Begin block 0x477
    prev=[], succ=[0x47e, 0x482]
    =================================
    0x478: v478 = CALLVALUE 
    0x479: v479 = ISZERO v478
    0x47a: v47a(0x482) = CONST 
    0x47d: JUMPI v47a(0x482), v479

    Begin block 0x47e
    prev=[0x477], succ=[]
    =================================
    0x47e: v47e(0x0) = CONST 
    0x481: REVERT v47e(0x0), v47e(0x0)

    Begin block 0x482
    prev=[0x477], succ=[0xe18]
    =================================
    0x483: v483(0x48a) = CONST 
    0x486: v486(0xe18) = CONST 
    0x489: JUMP v486(0xe18)

    Begin block 0xe18
    prev=[0x482], succ=[0x48a]
    =================================
    0xe19: ve19(0xb) = CONST 
    0xe1b: ve1b(0x0) = CONST 
    0xe1e: ve1e = SLOAD ve19(0xb)
    0xe20: ve20(0x100) = CONST 
    0xe23: ve23(0x1) = EXP ve20(0x100), ve1b(0x0)
    0xe25: ve25 = DIV ve1e, ve23(0x1)
    0xe26: ve26(0xff) = CONST 
    0xe28: ve28 = AND ve26(0xff), ve25
    0xe2a: JUMP v483(0x48a)

    Begin block 0x48a
    prev=[0xe18], succ=[]
    =================================
    0x48b: v48b(0x40) = CONST 
    0x48d: v48d = MLOAD v48b(0x40)
    0x490: v490(0xff) = CONST 
    0x492: v492 = AND v490(0xff), ve28
    0x493: v493(0xff) = CONST 
    0x495: v495 = AND v493(0xff), v492
    0x497: MSTORE v48d, v495
    0x498: v498(0x20) = CONST 
    0x49a: v49a = ADD v498(0x20), v48d
    0x49e: v49e(0x40) = CONST 
    0x4a0: v4a0 = MLOAD v49e(0x40)
    0x4a3: v4a3 = SUB v49a, v4a0
    0x4a5: RETURN v4a0, v4a3

}

function contract_owner()() public {
    Begin block 0x4a6
    prev=[], succ=[0x4ad, 0x4b1]
    =================================
    0x4a7: v4a7 = CALLVALUE 
    0x4a8: v4a8 = ISZERO v4a7
    0x4a9: v4a9(0x4b1) = CONST 
    0x4ac: JUMPI v4a9(0x4b1), v4a8

    Begin block 0x4ad
    prev=[0x4a6], succ=[]
    =================================
    0x4ad: v4ad(0x0) = CONST 
    0x4b0: REVERT v4ad(0x0), v4ad(0x0)

    Begin block 0x4b1
    prev=[0x4a6], succ=[0xe2b]
    =================================
    0x4b2: v4b2(0x4b9) = CONST 
    0x4b5: v4b5(0xe2b) = CONST 
    0x4b8: JUMP v4b5(0xe2b)

    Begin block 0xe2b
    prev=[0x4b1], succ=[0x4b9]
    =================================
    0xe2c: ve2c(0x3) = CONST 
    0xe2e: ve2e(0x0) = CONST 
    0xe31: ve31 = SLOAD ve2c(0x3)
    0xe33: ve33(0x100) = CONST 
    0xe36: ve36(0x1) = EXP ve33(0x100), ve2e(0x0)
    0xe38: ve38 = DIV ve31, ve36(0x1)
    0xe39: ve39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4e: ve4e = AND ve39(0xffffffffffffffffffffffffffffffffffffffff), ve38
    0xe50: JUMP v4b2(0x4b9)

    Begin block 0x4b9
    prev=[0xe2b], succ=[]
    =================================
    0x4ba: v4ba(0x40) = CONST 
    0x4bc: v4bc = MLOAD v4ba(0x40)
    0x4bf: v4bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d4: v4d4 = AND v4bf(0xffffffffffffffffffffffffffffffffffffffff), ve4e
    0x4d5: v4d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ea: v4ea = AND v4d5(0xffffffffffffffffffffffffffffffffffffffff), v4d4
    0x4ec: MSTORE v4bc, v4ea
    0x4ed: v4ed(0x20) = CONST 
    0x4ef: v4ef = ADD v4ed(0x20), v4bc
    0x4f3: v4f3(0x40) = CONST 
    0x4f5: v4f5 = MLOAD v4f3(0x40)
    0x4f8: v4f8 = SUB v4ef, v4f5
    0x4fa: RETURN v4f5, v4f8

}

function exchangeRate()() public {
    Begin block 0x4fb
    prev=[], succ=[0x502, 0x506]
    =================================
    0x4fc: v4fc = CALLVALUE 
    0x4fd: v4fd = ISZERO v4fc
    0x4fe: v4fe(0x506) = CONST 
    0x501: JUMPI v4fe(0x506), v4fd

    Begin block 0x502
    prev=[0x4fb], succ=[]
    =================================
    0x502: v502(0x0) = CONST 
    0x505: REVERT v502(0x0), v502(0x0)

    Begin block 0x506
    prev=[0x4fb], succ=[0xe51]
    =================================
    0x507: v507(0x50e) = CONST 
    0x50a: v50a(0xe51) = CONST 
    0x50d: JUMP v50a(0xe51)

    Begin block 0xe51
    prev=[0x506], succ=[0x50e]
    =================================
    0xe52: ve52(0x4) = CONST 
    0xe54: ve54 = SLOAD ve52(0x4)
    0xe56: JUMP v507(0x50e)

    Begin block 0x50e
    prev=[0xe51], succ=[]
    =================================
    0x50f: v50f(0x40) = CONST 
    0x511: v511 = MLOAD v50f(0x40)
    0x515: MSTORE v511, ve54
    0x516: v516(0x20) = CONST 
    0x518: v518 = ADD v516(0x20), v511
    0x51c: v51c(0x40) = CONST 
    0x51e: v51e = MLOAD v51c(0x40)
    0x521: v521 = SUB v518, v51e
    0x523: RETURN v51e, v521

}

function withdraw()() public {
    Begin block 0x524
    prev=[], succ=[0x52b, 0x52f]
    =================================
    0x525: v525 = CALLVALUE 
    0x526: v526 = ISZERO v525
    0x527: v527(0x52f) = CONST 
    0x52a: JUMPI v527(0x52f), v526

    Begin block 0x52b
    prev=[0x524], succ=[]
    =================================
    0x52b: v52b(0x0) = CONST 
    0x52e: REVERT v52b(0x0), v52b(0x0)

    Begin block 0x52f
    prev=[0x524], succ=[0x537]
    =================================
    0x530: v530(0x537) = CONST 
    0x533: v533(0xe57) = CONST 
    0x536: CALLPRIVATE v533(0xe57), v530(0x537)

    Begin block 0x537
    prev=[0x52f], succ=[]
    =================================
    0x538: STOP 

}

function ownerUnlock(address,uint256)() public {
    Begin block 0x539
    prev=[], succ=[0x540, 0x544]
    =================================
    0x53a: v53a = CALLVALUE 
    0x53b: v53b = ISZERO v53a
    0x53c: v53c(0x544) = CONST 
    0x53f: JUMPI v53c(0x544), v53b

    Begin block 0x540
    prev=[0x539], succ=[]
    =================================
    0x540: v540(0x0) = CONST 
    0x543: REVERT v540(0x0), v540(0x0)

    Begin block 0x544
    prev=[0x539], succ=[0xf2e]
    =================================
    0x545: v545(0x579) = CONST 
    0x548: v548(0x4) = CONST 
    0x54c: v54c = CALLDATALOAD v548(0x4)
    0x54d: v54d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x562: v562 = AND v54d(0xffffffffffffffffffffffffffffffffffffffff), v54c
    0x564: v564(0x20) = CONST 
    0x566: v566(0x24) = ADD v564(0x20), v548(0x4)
    0x56b: v56b = CALLDATALOAD v566(0x24)
    0x56d: v56d(0x20) = CONST 
    0x56f: v56f(0x44) = ADD v56d(0x20), v566(0x24)
    0x575: v575(0xf2e) = CONST 
    0x578: JUMP v575(0xf2e)

    Begin block 0xf2e
    prev=[0x544], succ=[0xf86, 0xf8a]
    =================================
    0xf2f: vf2f(0x3) = CONST 
    0xf31: vf31(0x0) = CONST 
    0xf34: vf34 = SLOAD vf2f(0x3)
    0xf36: vf36(0x100) = CONST 
    0xf39: vf39(0x1) = EXP vf36(0x100), vf31(0x0)
    0xf3b: vf3b = DIV vf34, vf39(0x1)
    0xf3c: vf3c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf51: vf51 = AND vf3c(0xffffffffffffffffffffffffffffffffffffffff), vf3b
    0xf52: vf52(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf67: vf67 = AND vf52(0xffffffffffffffffffffffffffffffffffffffff), vf51
    0xf68: vf68 = CALLER 
    0xf69: vf69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf7e: vf7e = AND vf69(0xffffffffffffffffffffffffffffffffffffffff), vf68
    0xf7f: vf7f = EQ vf7e, vf67
    0xf80: vf80 = ISZERO vf7f
    0xf81: vf81 = ISZERO vf80
    0xf82: vf82(0xf8a) = CONST 
    0xf85: JUMPI vf82(0xf8a), vf81

    Begin block 0xf86
    prev=[0xf2e], succ=[]
    =================================
    0xf86: vf86(0x0) = CONST 
    0xf89: REVERT vf86(0x0), vf86(0x0)

    Begin block 0xf8a
    prev=[0xf2e], succ=[0xfd7, 0xfdb]
    =================================
    0xf8c: vf8c(0x8) = CONST 
    0xf8e: vf8e(0x0) = CONST 
    0xf91: vf91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa6: vfa6 = AND vf91(0xffffffffffffffffffffffffffffffffffffffff), v562
    0xfa7: vfa7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfbc: vfbc = AND vfa7(0xffffffffffffffffffffffffffffffffffffffff), vfa6
    0xfbe: MSTORE vf8e(0x0), vfbc
    0xfbf: vfbf(0x20) = CONST 
    0xfc1: vfc1(0x20) = ADD vfbf(0x20), vf8e(0x0)
    0xfc4: MSTORE vfc1(0x20), vf8c(0x8)
    0xfc5: vfc5(0x20) = CONST 
    0xfc7: vfc7(0x40) = ADD vfc5(0x20), vfc1(0x20)
    0xfc8: vfc8(0x0) = CONST 
    0xfca: vfca = SHA3 vfc8(0x0), vfc7(0x40)
    0xfcb: vfcb(0x0) = CONST 
    0xfcd: vfcd = ADD vfcb(0x0), vfca
    0xfce: vfce = SLOAD vfcd
    0xfcf: vfcf = LT vfce, v56b
    0xfd0: vfd0 = ISZERO vfcf
    0xfd1: vfd1 = ISZERO vfd0
    0xfd2: vfd2 = ISZERO vfd1
    0xfd3: vfd3(0xfdb) = CONST 
    0xfd6: JUMPI vfd3(0xfdb), vfd2

    Begin block 0xfd7
    prev=[0xf8a], succ=[]
    =================================
    0xfd7: vfd7(0x0) = CONST 
    0xfda: REVERT vfd7(0x0), vfd7(0x0)

    Begin block 0xfdb
    prev=[0xf8a], succ=[0x579]
    =================================
    0xfdd: vfdd(0x8) = CONST 
    0xfdf: vfdf(0x0) = CONST 
    0xfe2: vfe2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff7: vff7 = AND vfe2(0xffffffffffffffffffffffffffffffffffffffff), v562
    0xff8: vff8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x100d: v100d = AND vff8(0xffffffffffffffffffffffffffffffffffffffff), vff7
    0x100f: MSTORE vfdf(0x0), v100d
    0x1010: v1010(0x20) = CONST 
    0x1012: v1012(0x20) = ADD v1010(0x20), vfdf(0x0)
    0x1015: MSTORE v1012(0x20), vfdd(0x8)
    0x1016: v1016(0x20) = CONST 
    0x1018: v1018(0x40) = ADD v1016(0x20), v1012(0x20)
    0x1019: v1019(0x0) = CONST 
    0x101b: v101b = SHA3 v1019(0x0), v1018(0x40)
    0x101c: v101c(0x0) = CONST 
    0x101e: v101e = ADD v101c(0x0), v101b
    0x101f: v101f(0x0) = CONST 
    0x1023: v1023 = SLOAD v101e
    0x1024: v1024 = SUB v1023, v56b
    0x102a: SSTORE v101e, v1024
    0x102d: v102d(0x6) = CONST 
    0x102f: v102f(0x0) = CONST 
    0x1032: v1032(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1047: v1047 = AND v1032(0xffffffffffffffffffffffffffffffffffffffff), v562
    0x1048: v1048(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x105d: v105d = AND v1048(0xffffffffffffffffffffffffffffffffffffffff), v1047
    0x105f: MSTORE v102f(0x0), v105d
    0x1060: v1060(0x20) = CONST 
    0x1062: v1062(0x20) = ADD v1060(0x20), v102f(0x0)
    0x1065: MSTORE v1062(0x20), v102d(0x6)
    0x1066: v1066(0x20) = CONST 
    0x1068: v1068(0x40) = ADD v1066(0x20), v1062(0x20)
    0x1069: v1069(0x0) = CONST 
    0x106b: v106b = SHA3 v1069(0x0), v1068(0x40)
    0x106c: v106c(0x0) = CONST 
    0x1070: v1070 = SLOAD v106b
    0x1071: v1071 = ADD v1070, v56b
    0x1077: SSTORE v106b, v1071
    0x107a: v107a(0x0) = CONST 
    0x107f: v107f = SLOAD v107a(0x0)
    0x1080: v1080 = ADD v107f, v56b
    0x1086: SSTORE v107a(0x0), v1080
    0x108a: JUMP v545(0x579)

    Begin block 0x579
    prev=[0xfdb], succ=[]
    =================================
    0x57a: STOP 

}

function closeIco()() public {
    Begin block 0x57b
    prev=[], succ=[0x582, 0x586]
    =================================
    0x57c: v57c = CALLVALUE 
    0x57d: v57d = ISZERO v57c
    0x57e: v57e(0x586) = CONST 
    0x581: JUMPI v57e(0x586), v57d

    Begin block 0x582
    prev=[0x57b], succ=[]
    =================================
    0x582: v582(0x0) = CONST 
    0x585: REVERT v582(0x0), v582(0x0)

    Begin block 0x586
    prev=[0x57b], succ=[0x108b]
    =================================
    0x587: v587(0x58e) = CONST 
    0x58a: v58a(0x108b) = CONST 
    0x58d: JUMP v58a(0x108b)

    Begin block 0x108b
    prev=[0x586], succ=[0x10e3, 0x10e7]
    =================================
    0x108c: v108c(0x3) = CONST 
    0x108e: v108e(0x0) = CONST 
    0x1091: v1091 = SLOAD v108c(0x3)
    0x1093: v1093(0x100) = CONST 
    0x1096: v1096(0x1) = EXP v1093(0x100), v108e(0x0)
    0x1098: v1098 = DIV v1091, v1096(0x1)
    0x1099: v1099(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ae: v10ae = AND v1099(0xffffffffffffffffffffffffffffffffffffffff), v1098
    0x10af: v10af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c4: v10c4 = AND v10af(0xffffffffffffffffffffffffffffffffffffffff), v10ae
    0x10c5: v10c5 = CALLER 
    0x10c6: v10c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10db: v10db = AND v10c6(0xffffffffffffffffffffffffffffffffffffffff), v10c5
    0x10dc: v10dc = EQ v10db, v10c4
    0x10dd: v10dd = ISZERO v10dc
    0x10de: v10de = ISZERO v10dd
    0x10df: v10df(0x10e7) = CONST 
    0x10e2: JUMPI v10df(0x10e7), v10de

    Begin block 0x10e3
    prev=[0x108b], succ=[]
    =================================
    0x10e3: v10e3(0x0) = CONST 
    0x10e6: REVERT v10e3(0x0), v10e3(0x0)

    Begin block 0x10e7
    prev=[0x108b], succ=[0x1105, 0x1109]
    =================================
    0x10e8: v10e8(0x1) = CONST 
    0x10ea: v10ea(0x0) = ISZERO v10e8(0x1)
    0x10eb: v10eb(0x1) = ISZERO v10ea(0x0)
    0x10ec: v10ec(0x5) = CONST 
    0x10ee: v10ee(0x0) = CONST 
    0x10f1: v10f1 = SLOAD v10ec(0x5)
    0x10f3: v10f3(0x100) = CONST 
    0x10f6: v10f6(0x1) = EXP v10f3(0x100), v10ee(0x0)
    0x10f8: v10f8 = DIV v10f1, v10f6(0x1)
    0x10f9: v10f9(0xff) = CONST 
    0x10fb: v10fb = AND v10f9(0xff), v10f8
    0x10fc: v10fc = ISZERO v10fb
    0x10fd: v10fd = ISZERO v10fc
    0x10fe: v10fe = EQ v10fd, v10eb(0x1)
    0x10ff: v10ff = ISZERO v10fe
    0x1100: v1100 = ISZERO v10ff
    0x1101: v1101(0x1109) = CONST 
    0x1104: JUMPI v1101(0x1109), v1100

    Begin block 0x1105
    prev=[0x10e7], succ=[]
    =================================
    0x1105: v1105(0x0) = CONST 
    0x1108: REVERT v1105(0x0), v1105(0x0)

    Begin block 0x1109
    prev=[0x10e7], succ=[0x58e]
    =================================
    0x110a: v110a(0x0) = CONST 
    0x110c: v110c(0x5) = CONST 
    0x110e: v110e(0x0) = CONST 
    0x1110: v1110(0x100) = CONST 
    0x1113: v1113(0x1) = EXP v1110(0x100), v110e(0x0)
    0x1115: v1115 = SLOAD v110c(0x5)
    0x1117: v1117(0xff) = CONST 
    0x1119: v1119(0xff) = MUL v1117(0xff), v1113(0x1)
    0x111a: v111a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1119(0xff)
    0x111b: v111b = AND v111a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1115
    0x111e: v111e(0x1) = ISZERO v110a(0x0)
    0x111f: v111f(0x0) = ISZERO v111e(0x1)
    0x1120: v1120(0x0) = MUL v111f(0x0), v1113(0x1)
    0x1121: v1121 = OR v1120(0x0), v111b
    0x1123: SSTORE v110c(0x5), v1121
    0x1125: JUMP v587(0x58e)

    Begin block 0x58e
    prev=[0x1109], succ=[]
    =================================
    0x58f: STOP 

}

function publicToken()() public {
    Begin block 0x590
    prev=[], succ=[0x597, 0x59b]
    =================================
    0x591: v591 = CALLVALUE 
    0x592: v592 = ISZERO v591
    0x593: v593(0x59b) = CONST 
    0x596: JUMPI v593(0x59b), v592

    Begin block 0x597
    prev=[0x590], succ=[]
    =================================
    0x597: v597(0x0) = CONST 
    0x59a: REVERT v597(0x0), v597(0x0)

    Begin block 0x59b
    prev=[0x590], succ=[0x1126]
    =================================
    0x59c: v59c(0x5a3) = CONST 
    0x59f: v59f(0x1126) = CONST 
    0x5a2: JUMP v59f(0x1126)

    Begin block 0x1126
    prev=[0x59b], succ=[0x5a3]
    =================================
    0x1127: v1127(0x1) = CONST 
    0x1129: v1129 = SLOAD v1127(0x1)
    0x112b: JUMP v59c(0x5a3)

    Begin block 0x5a3
    prev=[0x1126], succ=[]
    =================================
    0x5a4: v5a4(0x40) = CONST 
    0x5a6: v5a6 = MLOAD v5a4(0x40)
    0x5aa: MSTORE v5a6, v1129
    0x5ab: v5ab(0x20) = CONST 
    0x5ad: v5ad = ADD v5ab(0x20), v5a6
    0x5b1: v5b1(0x40) = CONST 
    0x5b3: v5b3 = MLOAD v5b1(0x40)
    0x5b6: v5b6 = SUB v5ad, v5b3
    0x5b8: RETURN v5b3, v5b6

}

function balanceOf(address)() public {
    Begin block 0x5b9
    prev=[], succ=[0x5c0, 0x5c4]
    =================================
    0x5ba: v5ba = CALLVALUE 
    0x5bb: v5bb = ISZERO v5ba
    0x5bc: v5bc(0x5c4) = CONST 
    0x5bf: JUMPI v5bc(0x5c4), v5bb

    Begin block 0x5c0
    prev=[0x5b9], succ=[]
    =================================
    0x5c0: v5c0(0x0) = CONST 
    0x5c3: REVERT v5c0(0x0), v5c0(0x0)

    Begin block 0x5c4
    prev=[0x5b9], succ=[0x112c]
    =================================
    0x5c5: v5c5(0x5f0) = CONST 
    0x5c8: v5c8(0x4) = CONST 
    0x5cc: v5cc = CALLDATALOAD v5c8(0x4)
    0x5cd: v5cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e2: v5e2 = AND v5cd(0xffffffffffffffffffffffffffffffffffffffff), v5cc
    0x5e4: v5e4(0x20) = CONST 
    0x5e6: v5e6(0x24) = ADD v5e4(0x20), v5c8(0x4)
    0x5ec: v5ec(0x112c) = CONST 
    0x5ef: JUMP v5ec(0x112c)

    Begin block 0x112c
    prev=[0x5c4], succ=[0x5f0]
    =================================
    0x112d: v112d(0x0) = CONST 
    0x112f: v112f(0x6) = CONST 
    0x1131: v1131(0x0) = CONST 
    0x1134: v1134(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1149: v1149 = AND v1134(0xffffffffffffffffffffffffffffffffffffffff), v5e2
    0x114a: v114a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x115f: v115f = AND v114a(0xffffffffffffffffffffffffffffffffffffffff), v1149
    0x1161: MSTORE v1131(0x0), v115f
    0x1162: v1162(0x20) = CONST 
    0x1164: v1164(0x20) = ADD v1162(0x20), v1131(0x0)
    0x1167: MSTORE v1164(0x20), v112f(0x6)
    0x1168: v1168(0x20) = CONST 
    0x116a: v116a(0x40) = ADD v1168(0x20), v1164(0x20)
    0x116b: v116b(0x0) = CONST 
    0x116d: v116d = SHA3 v116b(0x0), v116a(0x40)
    0x116e: v116e = SLOAD v116d
    0x1174: JUMP v5c5(0x5f0)

    Begin block 0x5f0
    prev=[0x112c], succ=[]
    =================================
    0x5f1: v5f1(0x40) = CONST 
    0x5f3: v5f3 = MLOAD v5f1(0x40)
    0x5f7: MSTORE v5f3, v116e
    0x5f8: v5f8(0x20) = CONST 
    0x5fa: v5fa = ADD v5f8(0x20), v5f3
    0x5fe: v5fe(0x40) = CONST 
    0x600: v600 = MLOAD v5fe(0x40)
    0x603: v603 = SUB v5fa, v600
    0x605: RETURN v600, v603

}

function changeRate(uint256)() public {
    Begin block 0x606
    prev=[], succ=[0x60d, 0x611]
    =================================
    0x607: v607 = CALLVALUE 
    0x608: v608 = ISZERO v607
    0x609: v609(0x611) = CONST 
    0x60c: JUMPI v609(0x611), v608

    Begin block 0x60d
    prev=[0x606], succ=[]
    =================================
    0x60d: v60d(0x0) = CONST 
    0x610: REVERT v60d(0x0), v60d(0x0)

    Begin block 0x611
    prev=[0x606], succ=[0x1175]
    =================================
    0x612: v612(0x627) = CONST 
    0x615: v615(0x4) = CONST 
    0x619: v619 = CALLDATALOAD v615(0x4)
    0x61b: v61b(0x20) = CONST 
    0x61d: v61d(0x24) = ADD v61b(0x20), v615(0x4)
    0x623: v623(0x1175) = CONST 
    0x626: JUMP v623(0x1175)

    Begin block 0x1175
    prev=[0x611], succ=[0x11cd, 0x11d1]
    =================================
    0x1176: v1176(0x3) = CONST 
    0x1178: v1178(0x0) = CONST 
    0x117b: v117b = SLOAD v1176(0x3)
    0x117d: v117d(0x100) = CONST 
    0x1180: v1180(0x1) = EXP v117d(0x100), v1178(0x0)
    0x1182: v1182 = DIV v117b, v1180(0x1)
    0x1183: v1183(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1198: v1198 = AND v1183(0xffffffffffffffffffffffffffffffffffffffff), v1182
    0x1199: v1199(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ae: v11ae = AND v1199(0xffffffffffffffffffffffffffffffffffffffff), v1198
    0x11af: v11af = CALLER 
    0x11b0: v11b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c5: v11c5 = AND v11b0(0xffffffffffffffffffffffffffffffffffffffff), v11af
    0x11c6: v11c6 = EQ v11c5, v11ae
    0x11c7: v11c7 = ISZERO v11c6
    0x11c8: v11c8 = ISZERO v11c7
    0x11c9: v11c9(0x11d1) = CONST 
    0x11cc: JUMPI v11c9(0x11d1), v11c8

    Begin block 0x11cd
    prev=[0x1175], succ=[]
    =================================
    0x11cd: v11cd(0x0) = CONST 
    0x11d0: REVERT v11cd(0x0), v11cd(0x0)

    Begin block 0x11d1
    prev=[0x1175], succ=[0x627]
    =================================
    0x11d3: v11d3(0x4) = CONST 
    0x11d7: SSTORE v11d3(0x4), v619
    0x11da: JUMP v612(0x627)

    Begin block 0x627
    prev=[0x11d1], succ=[]
    =================================
    0x628: STOP 

}

function unfreezeAccount(address)() public {
    Begin block 0x629
    prev=[], succ=[0x630, 0x634]
    =================================
    0x62a: v62a = CALLVALUE 
    0x62b: v62b = ISZERO v62a
    0x62c: v62c(0x634) = CONST 
    0x62f: JUMPI v62c(0x634), v62b

    Begin block 0x630
    prev=[0x629], succ=[]
    =================================
    0x630: v630(0x0) = CONST 
    0x633: REVERT v630(0x0), v630(0x0)

    Begin block 0x634
    prev=[0x629], succ=[0x11db]
    =================================
    0x635: v635(0x660) = CONST 
    0x638: v638(0x4) = CONST 
    0x63c: v63c = CALLDATALOAD v638(0x4)
    0x63d: v63d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x652: v652 = AND v63d(0xffffffffffffffffffffffffffffffffffffffff), v63c
    0x654: v654(0x20) = CONST 
    0x656: v656(0x24) = ADD v654(0x20), v638(0x4)
    0x65c: v65c(0x11db) = CONST 
    0x65f: JUMP v65c(0x11db)

    Begin block 0x11db
    prev=[0x634], succ=[0x1233, 0x1237]
    =================================
    0x11dc: v11dc(0x3) = CONST 
    0x11de: v11de(0x0) = CONST 
    0x11e1: v11e1 = SLOAD v11dc(0x3)
    0x11e3: v11e3(0x100) = CONST 
    0x11e6: v11e6(0x1) = EXP v11e3(0x100), v11de(0x0)
    0x11e8: v11e8 = DIV v11e1, v11e6(0x1)
    0x11e9: v11e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11fe: v11fe = AND v11e9(0xffffffffffffffffffffffffffffffffffffffff), v11e8
    0x11ff: v11ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1214: v1214 = AND v11ff(0xffffffffffffffffffffffffffffffffffffffff), v11fe
    0x1215: v1215 = CALLER 
    0x1216: v1216(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122b: v122b = AND v1216(0xffffffffffffffffffffffffffffffffffffffff), v1215
    0x122c: v122c = EQ v122b, v1214
    0x122d: v122d = ISZERO v122c
    0x122e: v122e = ISZERO v122d
    0x122f: v122f(0x1237) = CONST 
    0x1232: JUMPI v122f(0x1237), v122e

    Begin block 0x1233
    prev=[0x11db], succ=[]
    =================================
    0x1233: v1233(0x0) = CONST 
    0x1236: REVERT v1233(0x0), v1233(0x0)

    Begin block 0x1237
    prev=[0x11db], succ=[0x660]
    =================================
    0x1238: v1238(0x0) = CONST 
    0x123a: v123a(0x9) = CONST 
    0x123c: v123c(0x0) = CONST 
    0x123f: v123f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1254: v1254 = AND v123f(0xffffffffffffffffffffffffffffffffffffffff), v652
    0x1255: v1255(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126a: v126a = AND v1255(0xffffffffffffffffffffffffffffffffffffffff), v1254
    0x126c: MSTORE v123c(0x0), v126a
    0x126d: v126d(0x20) = CONST 
    0x126f: v126f(0x20) = ADD v126d(0x20), v123c(0x0)
    0x1272: MSTORE v126f(0x20), v123a(0x9)
    0x1273: v1273(0x20) = CONST 
    0x1275: v1275(0x40) = ADD v1273(0x20), v126f(0x20)
    0x1276: v1276(0x0) = CONST 
    0x1278: v1278 = SHA3 v1276(0x0), v1275(0x40)
    0x1279: v1279(0x0) = CONST 
    0x127b: v127b(0x100) = CONST 
    0x127e: v127e(0x1) = EXP v127b(0x100), v1279(0x0)
    0x1280: v1280 = SLOAD v1278
    0x1282: v1282(0xff) = CONST 
    0x1284: v1284(0xff) = MUL v1282(0xff), v127e(0x1)
    0x1285: v1285(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1284(0xff)
    0x1286: v1286 = AND v1285(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1280
    0x1289: v1289(0x1) = ISZERO v1238(0x0)
    0x128a: v128a(0x0) = ISZERO v1289(0x1)
    0x128b: v128b(0x0) = MUL v128a(0x0), v127e(0x1)
    0x128c: v128c = OR v128b(0x0), v1286
    0x128e: SSTORE v1278, v128c
    0x1291: JUMP v635(0x660)

    Begin block 0x660
    prev=[0x1237], succ=[]
    =================================
    0x661: STOP 

}

function openIco()() public {
    Begin block 0x662
    prev=[], succ=[0x669, 0x66d]
    =================================
    0x663: v663 = CALLVALUE 
    0x664: v664 = ISZERO v663
    0x665: v665(0x66d) = CONST 
    0x668: JUMPI v665(0x66d), v664

    Begin block 0x669
    prev=[0x662], succ=[]
    =================================
    0x669: v669(0x0) = CONST 
    0x66c: REVERT v669(0x0), v669(0x0)

    Begin block 0x66d
    prev=[0x662], succ=[0x1292]
    =================================
    0x66e: v66e(0x675) = CONST 
    0x671: v671(0x1292) = CONST 
    0x674: JUMP v671(0x1292)

    Begin block 0x1292
    prev=[0x66d], succ=[0x12ea, 0x12ee]
    =================================
    0x1293: v1293(0x3) = CONST 
    0x1295: v1295(0x0) = CONST 
    0x1298: v1298 = SLOAD v1293(0x3)
    0x129a: v129a(0x100) = CONST 
    0x129d: v129d(0x1) = EXP v129a(0x100), v1295(0x0)
    0x129f: v129f = DIV v1298, v129d(0x1)
    0x12a0: v12a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b5: v12b5 = AND v12a0(0xffffffffffffffffffffffffffffffffffffffff), v129f
    0x12b6: v12b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12cb: v12cb = AND v12b6(0xffffffffffffffffffffffffffffffffffffffff), v12b5
    0x12cc: v12cc = CALLER 
    0x12cd: v12cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e2: v12e2 = AND v12cd(0xffffffffffffffffffffffffffffffffffffffff), v12cc
    0x12e3: v12e3 = EQ v12e2, v12cb
    0x12e4: v12e4 = ISZERO v12e3
    0x12e5: v12e5 = ISZERO v12e4
    0x12e6: v12e6(0x12ee) = CONST 
    0x12e9: JUMPI v12e6(0x12ee), v12e5

    Begin block 0x12ea
    prev=[0x1292], succ=[]
    =================================
    0x12ea: v12ea(0x0) = CONST 
    0x12ed: REVERT v12ea(0x0), v12ea(0x0)

    Begin block 0x12ee
    prev=[0x1292], succ=[0x675]
    =================================
    0x12ef: v12ef(0x1) = CONST 
    0x12f1: v12f1(0x5) = CONST 
    0x12f3: v12f3(0x0) = CONST 
    0x12f5: v12f5(0x100) = CONST 
    0x12f8: v12f8(0x1) = EXP v12f5(0x100), v12f3(0x0)
    0x12fa: v12fa = SLOAD v12f1(0x5)
    0x12fc: v12fc(0xff) = CONST 
    0x12fe: v12fe(0xff) = MUL v12fc(0xff), v12f8(0x1)
    0x12ff: v12ff(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v12fe(0xff)
    0x1300: v1300 = AND v12ff(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v12fa
    0x1303: v1303(0x0) = ISZERO v12ef(0x1)
    0x1304: v1304(0x1) = ISZERO v1303(0x0)
    0x1305: v1305(0x1) = MUL v1304(0x1), v12f8(0x1)
    0x1306: v1306 = OR v1305(0x1), v1300
    0x1308: SSTORE v12f1(0x5), v1306
    0x130a: JUMP v66e(0x675)

    Begin block 0x675
    prev=[0x12ee], succ=[]
    =================================
    0x676: STOP 

}

function icoOpen()() public {
    Begin block 0x677
    prev=[], succ=[0x67e, 0x682]
    =================================
    0x678: v678 = CALLVALUE 
    0x679: v679 = ISZERO v678
    0x67a: v67a(0x682) = CONST 
    0x67d: JUMPI v67a(0x682), v679

    Begin block 0x67e
    prev=[0x677], succ=[]
    =================================
    0x67e: v67e(0x0) = CONST 
    0x681: REVERT v67e(0x0), v67e(0x0)

    Begin block 0x682
    prev=[0x677], succ=[0x130b]
    =================================
    0x683: v683(0x68a) = CONST 
    0x686: v686(0x130b) = CONST 
    0x689: JUMP v686(0x130b)

    Begin block 0x130b
    prev=[0x682], succ=[0x68a]
    =================================
    0x130c: v130c(0x5) = CONST 
    0x130e: v130e(0x0) = CONST 
    0x1311: v1311 = SLOAD v130c(0x5)
    0x1313: v1313(0x100) = CONST 
    0x1316: v1316(0x1) = EXP v1313(0x100), v130e(0x0)
    0x1318: v1318 = DIV v1311, v1316(0x1)
    0x1319: v1319(0xff) = CONST 
    0x131b: v131b = AND v1319(0xff), v1318
    0x131d: JUMP v683(0x68a)

    Begin block 0x68a
    prev=[0x130b], succ=[]
    =================================
    0x68b: v68b(0x40) = CONST 
    0x68d: v68d = MLOAD v68b(0x40)
    0x690: v690 = ISZERO v131b
    0x691: v691 = ISZERO v690
    0x692: v692 = ISZERO v691
    0x693: v693 = ISZERO v692
    0x695: MSTORE v68d, v693
    0x696: v696(0x20) = CONST 
    0x698: v698 = ADD v696(0x20), v68d
    0x69c: v69c(0x40) = CONST 
    0x69e: v69e = MLOAD v69c(0x40)
    0x6a1: v6a1 = SUB v698, v69e
    0x6a3: RETURN v69e, v6a1

}

function symbol()() public {
    Begin block 0x6a4
    prev=[], succ=[0x6ab, 0x6af]
    =================================
    0x6a5: v6a5 = CALLVALUE 
    0x6a6: v6a6 = ISZERO v6a5
    0x6a7: v6a7(0x6af) = CONST 
    0x6aa: JUMPI v6a7(0x6af), v6a6

    Begin block 0x6ab
    prev=[0x6a4], succ=[]
    =================================
    0x6ab: v6ab(0x0) = CONST 
    0x6ae: REVERT v6ab(0x0), v6ab(0x0)

    Begin block 0x6af
    prev=[0x6a4], succ=[0x6b7]
    =================================
    0x6b0: v6b0(0x6b7) = CONST 
    0x6b3: v6b3(0x131e) = CONST 
    0x6b6: v6b6_0, v6b6_1 = CALLPRIVATE v6b3(0x131e), v6b0(0x6b7)

    Begin block 0x6b7
    prev=[0x6af], succ=[0x6dc]
    =================================
    0x6b8: v6b8(0x40) = CONST 
    0x6ba: v6ba = MLOAD v6b8(0x40)
    0x6bd: v6bd(0x20) = CONST 
    0x6bf: v6bf = ADD v6bd(0x20), v6ba
    0x6c2: v6c2 = SUB v6bf, v6ba
    0x6c4: MSTORE v6ba, v6c2
    0x6c8: v6c8 = MLOAD v6b6_0
    0x6ca: MSTORE v6bf, v6c8
    0x6cb: v6cb(0x20) = CONST 
    0x6cd: v6cd = ADD v6cb(0x20), v6bf
    0x6d1: v6d1 = MLOAD v6b6_0
    0x6d3: v6d3(0x20) = CONST 
    0x6d5: v6d5 = ADD v6d3(0x20), v6b6_0
    0x6da: v6da(0x0) = CONST 
    0x4e30: v4e30(0x6dc) = CONST 
    0x4e50: JUMP v4e30(0x6dc)

    Begin block 0x6dc
    prev=[0x6b7, 0x6e5], succ=[0x6e5, 0x6f7]
    =================================
    0x6dc_0x0: v6dc_0 = PHI v6da(0x0), v6f0
    0x6df: v6df = LT v6dc_0, v6d1
    0x6e0: v6e0 = ISZERO v6df
    0x6e1: v6e1(0x6f7) = CONST 
    0x6e4: JUMPI v6e1(0x6f7), v6e0

    Begin block 0x6e5
    prev=[0x6dc], succ=[0x6dc]
    =================================
    0x6e5_0x0: v6e5_0 = PHI v6da(0x0), v6f0
    0x6e7: v6e7 = ADD v6d5, v6e5_0
    0x6e8: v6e8 = MLOAD v6e7
    0x6eb: v6eb = ADD v6cd, v6e5_0
    0x6ec: MSTORE v6eb, v6e8
    0x6ed: v6ed(0x20) = CONST 
    0x6f0: v6f0 = ADD v6e5_0, v6ed(0x20)
    0x6f3: v6f3(0x6dc) = CONST 
    0x6f6: JUMP v6f3(0x6dc)

    Begin block 0x6f7
    prev=[0x6dc], succ=[0x70b, 0x724]
    =================================
    0x700: v700 = ADD v6d1, v6cd
    0x702: v702(0x1f) = CONST 
    0x704: v704 = AND v702(0x1f), v6d1
    0x706: v706 = ISZERO v704
    0x707: v707(0x724) = CONST 
    0x70a: JUMPI v707(0x724), v706

    Begin block 0x70b
    prev=[0x6f7], succ=[0x724]
    =================================
    0x70d: v70d = SUB v700, v704
    0x70f: v70f = MLOAD v70d
    0x710: v710(0x1) = CONST 
    0x713: v713(0x20) = CONST 
    0x715: v715 = SUB v713(0x20), v704
    0x716: v716(0x100) = CONST 
    0x719: v719 = EXP v716(0x100), v715
    0x71a: v71a = SUB v719, v710(0x1)
    0x71b: v71b = NOT v71a
    0x71c: v71c = AND v71b, v70f
    0x71e: MSTORE v70d, v71c
    0x71f: v71f(0x20) = CONST 
    0x721: v721 = ADD v71f(0x20), v70d
    0x5830: v5830(0x724) = CONST 
    0x5850: JUMP v5830(0x724)

    Begin block 0x724
    prev=[0x6f7, 0x70b], succ=[]
    =================================
    0x724_0x1: v724_1 = PHI v700, v721
    0x72a: v72a(0x40) = CONST 
    0x72c: v72c = MLOAD v72a(0x40)
    0x72f: v72f = SUB v724_1, v72c
    0x731: RETURN v72c, v72f

}

function weAreClosed()() public {
    Begin block 0x732
    prev=[], succ=[0x739, 0x73d]
    =================================
    0x733: v733 = CALLVALUE 
    0x734: v734 = ISZERO v733
    0x735: v735(0x73d) = CONST 
    0x738: JUMPI v735(0x73d), v734

    Begin block 0x739
    prev=[0x732], succ=[]
    =================================
    0x739: v739(0x0) = CONST 
    0x73c: REVERT v739(0x0), v739(0x0)

    Begin block 0x73d
    prev=[0x732], succ=[0x13bc]
    =================================
    0x73e: v73e(0x745) = CONST 
    0x741: v741(0x13bc) = CONST 
    0x744: JUMP v741(0x13bc)

    Begin block 0x13bc
    prev=[0x73d], succ=[0x1414, 0x1418]
    =================================
    0x13bd: v13bd(0x3) = CONST 
    0x13bf: v13bf(0x0) = CONST 
    0x13c2: v13c2 = SLOAD v13bd(0x3)
    0x13c4: v13c4(0x100) = CONST 
    0x13c7: v13c7(0x1) = EXP v13c4(0x100), v13bf(0x0)
    0x13c9: v13c9 = DIV v13c2, v13c7(0x1)
    0x13ca: v13ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13df: v13df = AND v13ca(0xffffffffffffffffffffffffffffffffffffffff), v13c9
    0x13e0: v13e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f5: v13f5 = AND v13e0(0xffffffffffffffffffffffffffffffffffffffff), v13df
    0x13f6: v13f6 = CALLER 
    0x13f7: v13f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x140c: v140c = AND v13f7(0xffffffffffffffffffffffffffffffffffffffff), v13f6
    0x140d: v140d = EQ v140c, v13f5
    0x140e: v140e = ISZERO v140d
    0x140f: v140f = ISZERO v140e
    0x1410: v1410(0x1418) = CONST 
    0x1413: JUMPI v1410(0x1418), v140f

    Begin block 0x1414
    prev=[0x13bc], succ=[]
    =================================
    0x1414: v1414(0x0) = CONST 
    0x1417: REVERT v1414(0x0), v1414(0x0)

    Begin block 0x1418
    prev=[0x13bc], succ=[0x14b7]
    =================================
    0x1419: v1419(0x1) = CONST 
    0x141b: v141b = SLOAD v1419(0x1)
    0x141c: v141c(0x6) = CONST 
    0x141e: v141e(0x0) = CONST 
    0x1420: v1420(0x3) = CONST 
    0x1422: v1422(0x0) = CONST 
    0x1425: v1425 = SLOAD v1420(0x3)
    0x1427: v1427(0x100) = CONST 
    0x142a: v142a(0x1) = EXP v1427(0x100), v1422(0x0)
    0x142c: v142c = DIV v1425, v142a(0x1)
    0x142d: v142d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1442: v1442 = AND v142d(0xffffffffffffffffffffffffffffffffffffffff), v142c
    0x1443: v1443(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1458: v1458 = AND v1443(0xffffffffffffffffffffffffffffffffffffffff), v1442
    0x1459: v1459(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146e: v146e = AND v1459(0xffffffffffffffffffffffffffffffffffffffff), v1458
    0x1470: MSTORE v141e(0x0), v146e
    0x1471: v1471(0x20) = CONST 
    0x1473: v1473(0x20) = ADD v1471(0x20), v141e(0x0)
    0x1476: MSTORE v1473(0x20), v141c(0x6)
    0x1477: v1477(0x20) = CONST 
    0x1479: v1479(0x40) = ADD v1477(0x20), v1473(0x20)
    0x147a: v147a(0x0) = CONST 
    0x147c: v147c = SHA3 v147a(0x0), v1479(0x40)
    0x147d: v147d(0x0) = CONST 
    0x1481: v1481 = SLOAD v147c
    0x1482: v1482 = ADD v1481, v141b
    0x1488: SSTORE v147c, v1482
    0x148a: v148a(0x14b7) = CONST 
    0x148d: v148d(0x5) = CONST 
    0x148f: v148f(0x1) = CONST 
    0x1492: v1492 = SLOAD v148d(0x5)
    0x1494: v1494(0x100) = CONST 
    0x1497: v1497(0x100) = EXP v1494(0x100), v148f(0x1)
    0x1499: v1499 = DIV v1492, v1497(0x100)
    0x149a: v149a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14af: v14af = AND v149a(0xffffffffffffffffffffffffffffffffffffffff), v1499
    0x14b0: v14b0(0x1) = CONST 
    0x14b2: v14b2 = SLOAD v14b0(0x1)
    0x14b3: v14b3(0x14c2) = CONST 
    0x14b6: v14b6_0 = CALLPRIVATE v14b3(0x14c2), v14b2, v14af, v148a(0x14b7)

    Begin block 0x14b7
    prev=[0x1418], succ=[0x745]
    =================================
    0x14b9: v14b9(0x0) = CONST 
    0x14bb: v14bb(0x1) = CONST 
    0x14bf: SSTORE v14bb(0x1), v14b9(0x0)
    0x14c1: JUMP v73e(0x745)

    Begin block 0x745
    prev=[0x14b7], succ=[]
    =================================
    0x746: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x747
    prev=[], succ=[0x74e, 0x752]
    =================================
    0x748: v748 = CALLVALUE 
    0x749: v749 = ISZERO v748
    0x74a: v74a(0x752) = CONST 
    0x74d: JUMPI v74a(0x752), v749

    Begin block 0x74e
    prev=[0x747], succ=[]
    =================================
    0x74e: v74e(0x0) = CONST 
    0x751: REVERT v74e(0x0), v74e(0x0)

    Begin block 0x752
    prev=[0x747], succ=[0x787]
    =================================
    0x753: v753(0x787) = CONST 
    0x756: v756(0x4) = CONST 
    0x75a: v75a = CALLDATALOAD v756(0x4)
    0x75b: v75b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x770: v770 = AND v75b(0xffffffffffffffffffffffffffffffffffffffff), v75a
    0x772: v772(0x20) = CONST 
    0x774: v774(0x24) = ADD v772(0x20), v756(0x4)
    0x779: v779 = CALLDATALOAD v774(0x24)
    0x77b: v77b(0x20) = CONST 
    0x77d: v77d(0x44) = ADD v77b(0x20), v774(0x24)
    0x783: v783(0x14c2) = CONST 
    0x786: v786_0 = CALLPRIVATE v783(0x14c2), v779, v770, v753(0x787)

    Begin block 0x787
    prev=[0x752], succ=[]
    =================================
    0x788: v788(0x40) = CONST 
    0x78a: v78a = MLOAD v788(0x40)
    0x78d: v78d = ISZERO v786_0
    0x78e: v78e = ISZERO v78d
    0x78f: v78f = ISZERO v78e
    0x790: v790 = ISZERO v78f
    0x792: MSTORE v78a, v790
    0x793: v793(0x20) = CONST 
    0x795: v795 = ADD v793(0x20), v78a
    0x799: v799(0x40) = CONST 
    0x79b: v79b = MLOAD v799(0x40)
    0x79e: v79e = SUB v795, v79b
    0x7a0: RETURN v79b, v79e

}

function unlockFounder()() public {
    Begin block 0x7a1
    prev=[], succ=[0x7a8, 0x7ac]
    =================================
    0x7a2: v7a2 = CALLVALUE 
    0x7a3: v7a3 = ISZERO v7a2
    0x7a4: v7a4(0x7ac) = CONST 
    0x7a7: JUMPI v7a4(0x7ac), v7a3

    Begin block 0x7a8
    prev=[0x7a1], succ=[]
    =================================
    0x7a8: v7a8(0x0) = CONST 
    0x7ab: REVERT v7a8(0x0), v7a8(0x0)

    Begin block 0x7ac
    prev=[0x7a1], succ=[0x167a]
    =================================
    0x7ad: v7ad(0x7b4) = CONST 
    0x7b0: v7b0(0x167a) = CONST 
    0x7b3: JUMP v7b0(0x167a)

    Begin block 0x167a
    prev=[0x7ac], succ=[0x1798, 0x179c]
    =================================
    0x167b: v167b(0x0) = CONST 
    0x167d: v167d(0x8) = CONST 
    0x167f: v167f(0x0) = CONST 
    0x1681: v1681 = CALLER 
    0x1682: v1682(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1697: v1697 = AND v1682(0xffffffffffffffffffffffffffffffffffffffff), v1681
    0x1698: v1698(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ad: v16ad = AND v1698(0xffffffffffffffffffffffffffffffffffffffff), v1697
    0x16af: MSTORE v167f(0x0), v16ad
    0x16b0: v16b0(0x20) = CONST 
    0x16b2: v16b2(0x20) = ADD v16b0(0x20), v167f(0x0)
    0x16b5: MSTORE v16b2(0x20), v167d(0x8)
    0x16b6: v16b6(0x20) = CONST 
    0x16b8: v16b8(0x40) = ADD v16b6(0x20), v16b2(0x20)
    0x16b9: v16b9(0x0) = CONST 
    0x16bb: v16bb = SHA3 v16b9(0x0), v16b8(0x40)
    0x16bc: v16bc(0x4) = CONST 
    0x16be: v16be = ADD v16bc(0x4), v16bb
    0x16bf: v16bf = SLOAD v16be
    0x16c0: v16c0(0x1) = CONST 
    0x16c2: v16c2(0x8) = CONST 
    0x16c4: v16c4(0x0) = CONST 
    0x16c6: v16c6 = CALLER 
    0x16c7: v16c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16dc: v16dc = AND v16c7(0xffffffffffffffffffffffffffffffffffffffff), v16c6
    0x16dd: v16dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16f2: v16f2 = AND v16dd(0xffffffffffffffffffffffffffffffffffffffff), v16dc
    0x16f4: MSTORE v16c4(0x0), v16f2
    0x16f5: v16f5(0x20) = CONST 
    0x16f7: v16f7(0x20) = ADD v16f5(0x20), v16c4(0x0)
    0x16fa: MSTORE v16f7(0x20), v16c2(0x8)
    0x16fb: v16fb(0x20) = CONST 
    0x16fd: v16fd(0x40) = ADD v16fb(0x20), v16f7(0x20)
    0x16fe: v16fe(0x0) = CONST 
    0x1700: v1700 = SHA3 v16fe(0x0), v16fd(0x40)
    0x1701: v1701(0x2) = CONST 
    0x1703: v1703 = ADD v1701(0x2), v1700
    0x1704: v1704 = SLOAD v1703
    0x1705: v1705(0x8) = CONST 
    0x1707: v1707(0x0) = CONST 
    0x1709: v1709 = CALLER 
    0x170a: v170a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x171f: v171f = AND v170a(0xffffffffffffffffffffffffffffffffffffffff), v1709
    0x1720: v1720(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1735: v1735 = AND v1720(0xffffffffffffffffffffffffffffffffffffffff), v171f
    0x1737: MSTORE v1707(0x0), v1735
    0x1738: v1738(0x20) = CONST 
    0x173a: v173a(0x20) = ADD v1738(0x20), v1707(0x0)
    0x173d: MSTORE v173a(0x20), v1705(0x8)
    0x173e: v173e(0x20) = CONST 
    0x1740: v1740(0x40) = ADD v173e(0x20), v173a(0x20)
    0x1741: v1741(0x0) = CONST 
    0x1743: v1743 = SHA3 v1741(0x0), v1740(0x40)
    0x1744: v1744(0x3) = CONST 
    0x1746: v1746 = ADD v1744(0x3), v1743
    0x1747: v1747 = SLOAD v1746
    0x1748: v1748 = SUB v1747, v1704
    0x1749: v1749 = ADD v1748, v16c0(0x1)
    0x174a: v174a = MUL v1749, v16bf
    0x174b: v174b(0x8) = CONST 
    0x174d: v174d(0x0) = CONST 
    0x174f: v174f = CALLER 
    0x1750: v1750(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1765: v1765 = AND v1750(0xffffffffffffffffffffffffffffffffffffffff), v174f
    0x1766: v1766(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x177b: v177b = AND v1766(0xffffffffffffffffffffffffffffffffffffffff), v1765
    0x177d: MSTORE v174d(0x0), v177b
    0x177e: v177e(0x20) = CONST 
    0x1780: v1780(0x20) = ADD v177e(0x20), v174d(0x0)
    0x1783: MSTORE v1780(0x20), v174b(0x8)
    0x1784: v1784(0x20) = CONST 
    0x1786: v1786(0x40) = ADD v1784(0x20), v1780(0x20)
    0x1787: v1787(0x0) = CONST 
    0x1789: v1789 = SHA3 v1787(0x0), v1786(0x40)
    0x178a: v178a(0x1) = CONST 
    0x178c: v178c = ADD v178a(0x1), v1789
    0x178d: v178d = SLOAD v178c
    0x178e: v178e = ADD v178d, v174a
    0x178f: v178f = TIMESTAMP 
    0x1790: v1790 = LT v178f, v178e
    0x1791: v1791 = ISZERO v1790
    0x1792: v1792 = ISZERO v1791
    0x1793: v1793 = ISZERO v1792
    0x1794: v1794(0x179c) = CONST 
    0x1797: JUMPI v1794(0x179c), v1793

    Begin block 0x1798
    prev=[0x167a], succ=[]
    =================================
    0x1798: v1798(0x0) = CONST 
    0x179b: REVERT v1798(0x0), v1798(0x0)

    Begin block 0x179c
    prev=[0x167a], succ=[0x17e9, 0x17ed]
    =================================
    0x179d: v179d(0x0) = CONST 
    0x179f: v179f(0x8) = CONST 
    0x17a1: v17a1(0x0) = CONST 
    0x17a3: v17a3 = CALLER 
    0x17a4: v17a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17b9: v17b9 = AND v17a4(0xffffffffffffffffffffffffffffffffffffffff), v17a3
    0x17ba: v17ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17cf: v17cf = AND v17ba(0xffffffffffffffffffffffffffffffffffffffff), v17b9
    0x17d1: MSTORE v17a1(0x0), v17cf
    0x17d2: v17d2(0x20) = CONST 
    0x17d4: v17d4(0x20) = ADD v17d2(0x20), v17a1(0x0)
    0x17d7: MSTORE v17d4(0x20), v179f(0x8)
    0x17d8: v17d8(0x20) = CONST 
    0x17da: v17da(0x40) = ADD v17d8(0x20), v17d4(0x20)
    0x17db: v17db(0x0) = CONST 
    0x17dd: v17dd = SHA3 v17db(0x0), v17da(0x40)
    0x17de: v17de(0x2) = CONST 
    0x17e0: v17e0 = ADD v17de(0x2), v17dd
    0x17e1: v17e1 = SLOAD v17e0
    0x17e2: v17e2 = GT v17e1, v179d(0x0)
    0x17e3: v17e3 = ISZERO v17e2
    0x17e4: v17e4 = ISZERO v17e3
    0x17e5: v17e5(0x17ed) = CONST 
    0x17e8: JUMPI v17e5(0x17ed), v17e4

    Begin block 0x17e9
    prev=[0x179c], succ=[]
    =================================
    0x17e9: v17e9(0x0) = CONST 
    0x17ec: REVERT v17e9(0x0), v17e9(0x0)

    Begin block 0x17ed
    prev=[0x179c], succ=[0x1884]
    =================================
    0x17ee: v17ee(0x1884) = CONST 
    0x17f1: v17f1(0x8) = CONST 
    0x17f3: v17f3(0x0) = CONST 
    0x17f5: v17f5 = CALLER 
    0x17f6: v17f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x180b: v180b = AND v17f6(0xffffffffffffffffffffffffffffffffffffffff), v17f5
    0x180c: v180c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1821: v1821 = AND v180c(0xffffffffffffffffffffffffffffffffffffffff), v180b
    0x1823: MSTORE v17f3(0x0), v1821
    0x1824: v1824(0x20) = CONST 
    0x1826: v1826(0x20) = ADD v1824(0x20), v17f3(0x0)
    0x1829: MSTORE v1826(0x20), v17f1(0x8)
    0x182a: v182a(0x20) = CONST 
    0x182c: v182c(0x40) = ADD v182a(0x20), v1826(0x20)
    0x182d: v182d(0x0) = CONST 
    0x182f: v182f = SHA3 v182d(0x0), v182c(0x40)
    0x1830: v1830(0x2) = CONST 
    0x1832: v1832 = ADD v1830(0x2), v182f
    0x1833: v1833 = SLOAD v1832
    0x1834: v1834(0x8) = CONST 
    0x1836: v1836(0x0) = CONST 
    0x1838: v1838 = CALLER 
    0x1839: v1839(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x184e: v184e = AND v1839(0xffffffffffffffffffffffffffffffffffffffff), v1838
    0x184f: v184f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1864: v1864 = AND v184f(0xffffffffffffffffffffffffffffffffffffffff), v184e
    0x1866: MSTORE v1836(0x0), v1864
    0x1867: v1867(0x20) = CONST 
    0x1869: v1869(0x20) = ADD v1867(0x20), v1836(0x0)
    0x186c: MSTORE v1869(0x20), v1834(0x8)
    0x186d: v186d(0x20) = CONST 
    0x186f: v186f(0x40) = ADD v186d(0x20), v1869(0x20)
    0x1870: v1870(0x0) = CONST 
    0x1872: v1872 = SHA3 v1870(0x0), v186f(0x40)
    0x1873: v1873(0x0) = CONST 
    0x1875: v1875 = ADD v1873(0x0), v1872
    0x1876: v1876 = SLOAD v1875
    0x1877: v1877(0x884) = CONST 
    0x187d: v187d(0xffffffff) = CONST 
    0x1882: v1882(0x884) = AND v187d(0xffffffff), v1877(0x884)
    0x1883: v1883_0 = CALLPRIVATE v1882(0x884), v1833, v1876, v17ee(0x1884)

    Begin block 0x1884
    prev=[0x17ed], succ=[0x7b4]
    =================================
    0x1888: v1888(0x6) = CONST 
    0x188a: v188a(0x0) = CONST 
    0x188c: v188c = CALLER 
    0x188d: v188d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a2: v18a2 = AND v188d(0xffffffffffffffffffffffffffffffffffffffff), v188c
    0x18a3: v18a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18b8: v18b8 = AND v18a3(0xffffffffffffffffffffffffffffffffffffffff), v18a2
    0x18ba: MSTORE v188a(0x0), v18b8
    0x18bb: v18bb(0x20) = CONST 
    0x18bd: v18bd(0x20) = ADD v18bb(0x20), v188a(0x0)
    0x18c0: MSTORE v18bd(0x20), v1888(0x6)
    0x18c1: v18c1(0x20) = CONST 
    0x18c3: v18c3(0x40) = ADD v18c1(0x20), v18bd(0x20)
    0x18c4: v18c4(0x0) = CONST 
    0x18c6: v18c6 = SHA3 v18c4(0x0), v18c3(0x40)
    0x18c7: v18c7(0x0) = CONST 
    0x18cb: v18cb = SLOAD v18c6
    0x18cc: v18cc = ADD v18cb, v1883_0
    0x18d2: SSTORE v18c6, v18cc
    0x18d5: v18d5(0x8) = CONST 
    0x18d7: v18d7(0x0) = CONST 
    0x18d9: v18d9 = CALLER 
    0x18da: v18da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18ef: v18ef = AND v18da(0xffffffffffffffffffffffffffffffffffffffff), v18d9
    0x18f0: v18f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1905: v1905 = AND v18f0(0xffffffffffffffffffffffffffffffffffffffff), v18ef
    0x1907: MSTORE v18d7(0x0), v1905
    0x1908: v1908(0x20) = CONST 
    0x190a: v190a(0x20) = ADD v1908(0x20), v18d7(0x0)
    0x190d: MSTORE v190a(0x20), v18d5(0x8)
    0x190e: v190e(0x20) = CONST 
    0x1910: v1910(0x40) = ADD v190e(0x20), v190a(0x20)
    0x1911: v1911(0x0) = CONST 
    0x1913: v1913 = SHA3 v1911(0x0), v1910(0x40)
    0x1914: v1914(0x0) = CONST 
    0x1916: v1916 = ADD v1914(0x0), v1913
    0x1917: v1917(0x0) = CONST 
    0x191b: v191b = SLOAD v1916
    0x191c: v191c = SUB v191b, v1883_0
    0x1922: SSTORE v1916, v191c
    0x1925: v1925(0x0) = CONST 
    0x192a: v192a = SLOAD v1925(0x0)
    0x192b: v192b = ADD v192a, v1883_0
    0x1931: SSTORE v1925(0x0), v192b
    0x1933: v1933(0x8) = CONST 
    0x1935: v1935(0x0) = CONST 
    0x1937: v1937 = CALLER 
    0x1938: v1938(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x194d: v194d = AND v1938(0xffffffffffffffffffffffffffffffffffffffff), v1937
    0x194e: v194e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1963: v1963 = AND v194e(0xffffffffffffffffffffffffffffffffffffffff), v194d
    0x1965: MSTORE v1935(0x0), v1963
    0x1966: v1966(0x20) = CONST 
    0x1968: v1968(0x20) = ADD v1966(0x20), v1935(0x0)
    0x196b: MSTORE v1968(0x20), v1933(0x8)
    0x196c: v196c(0x20) = CONST 
    0x196e: v196e(0x40) = ADD v196c(0x20), v1968(0x20)
    0x196f: v196f(0x0) = CONST 
    0x1971: v1971 = SHA3 v196f(0x0), v196e(0x40)
    0x1972: v1972(0x2) = CONST 
    0x1974: v1974 = ADD v1972(0x2), v1971
    0x1975: v1975(0x0) = CONST 
    0x1978: v1978 = SLOAD v1974
    0x197d: v197d(0x1) = CONST 
    0x1980: v1980 = SUB v1978, v197d(0x1)
    0x1984: SSTORE v1974, v1980
    0x1986: v1986(0x9d03d90545d2ed6aa0cc5365506a63d1a32a8ef263b0995364bef1661ff07f5) = CONST 
    0x19a7: v19a7 = CALLER 
    0x19a9: v19a9(0x40) = CONST 
    0x19ab: v19ab = MLOAD v19a9(0x40)
    0x19ae: v19ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19c3: v19c3 = AND v19ae(0xffffffffffffffffffffffffffffffffffffffff), v19a7
    0x19c4: v19c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d9: v19d9 = AND v19c4(0xffffffffffffffffffffffffffffffffffffffff), v19c3
    0x19db: MSTORE v19ab, v19d9
    0x19dc: v19dc(0x20) = CONST 
    0x19de: v19de = ADD v19dc(0x20), v19ab
    0x19e1: MSTORE v19de, v1883_0
    0x19e2: v19e2(0x20) = CONST 
    0x19e4: v19e4 = ADD v19e2(0x20), v19de
    0x19e9: v19e9(0x40) = CONST 
    0x19eb: v19eb = MLOAD v19e9(0x40)
    0x19ee: v19ee = SUB v19e4, v19eb
    0x19f0: LOG1 v19eb, v19ee, v1986(0x9d03d90545d2ed6aa0cc5365506a63d1a32a8ef263b0995364bef1661ff07f5)
    0x19f2: JUMP v7ad(0x7b4)

    Begin block 0x7b4
    prev=[0x1884], succ=[]
    =================================
    0x7b5: STOP 

}

function maxSupply()() public {
    Begin block 0x7b6
    prev=[], succ=[0x7bd, 0x7c1]
    =================================
    0x7b7: v7b7 = CALLVALUE 
    0x7b8: v7b8 = ISZERO v7b7
    0x7b9: v7b9(0x7c1) = CONST 
    0x7bc: JUMPI v7b9(0x7c1), v7b8

    Begin block 0x7bd
    prev=[0x7b6], succ=[]
    =================================
    0x7bd: v7bd(0x0) = CONST 
    0x7c0: REVERT v7bd(0x0), v7bd(0x0)

    Begin block 0x7c1
    prev=[0x7b6], succ=[0x19f3]
    =================================
    0x7c2: v7c2(0x7c9) = CONST 
    0x7c5: v7c5(0x19f3) = CONST 
    0x7c8: JUMP v7c5(0x19f3)

    Begin block 0x19f3
    prev=[0x7c1], succ=[0x7c9]
    =================================
    0x19f4: v19f4(0x2) = CONST 
    0x19f6: v19f6 = SLOAD v19f4(0x2)
    0x19f8: JUMP v7c2(0x7c9)

    Begin block 0x7c9
    prev=[0x19f3], succ=[]
    =================================
    0x7ca: v7ca(0x40) = CONST 
    0x7cc: v7cc = MLOAD v7ca(0x40)
    0x7d0: MSTORE v7cc, v19f6
    0x7d1: v7d1(0x20) = CONST 
    0x7d3: v7d3 = ADD v7d1(0x20), v7cc
    0x7d7: v7d7(0x40) = CONST 
    0x7d9: v7d9 = MLOAD v7d7(0x40)
    0x7dc: v7dc = SUB v7d3, v7d9
    0x7de: RETURN v7d9, v7dc

}

function allowance(address,address)() public {
    Begin block 0x7df
    prev=[], succ=[0x7e6, 0x7ea]
    =================================
    0x7e0: v7e0 = CALLVALUE 
    0x7e1: v7e1 = ISZERO v7e0
    0x7e2: v7e2(0x7ea) = CONST 
    0x7e5: JUMPI v7e2(0x7ea), v7e1

    Begin block 0x7e6
    prev=[0x7df], succ=[]
    =================================
    0x7e6: v7e6(0x0) = CONST 
    0x7e9: REVERT v7e6(0x0), v7e6(0x0)

    Begin block 0x7ea
    prev=[0x7df], succ=[0x19f9]
    =================================
    0x7eb: v7eb(0x835) = CONST 
    0x7ee: v7ee(0x4) = CONST 
    0x7f2: v7f2 = CALLDATALOAD v7ee(0x4)
    0x7f3: v7f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x808: v808 = AND v7f3(0xffffffffffffffffffffffffffffffffffffffff), v7f2
    0x80a: v80a(0x20) = CONST 
    0x80c: v80c(0x24) = ADD v80a(0x20), v7ee(0x4)
    0x811: v811 = CALLDATALOAD v80c(0x24)
    0x812: v812(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x827: v827 = AND v812(0xffffffffffffffffffffffffffffffffffffffff), v811
    0x829: v829(0x20) = CONST 
    0x82b: v82b(0x44) = ADD v829(0x20), v80c(0x24)
    0x831: v831(0x19f9) = CONST 
    0x834: JUMP v831(0x19f9)

    Begin block 0x19f9
    prev=[0x7ea], succ=[0x835]
    =================================
    0x19fa: v19fa(0x0) = CONST 
    0x19fc: v19fc(0x7) = CONST 
    0x19fe: v19fe(0x0) = CONST 
    0x1a01: v1a01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a16: v1a16 = AND v1a01(0xffffffffffffffffffffffffffffffffffffffff), v808
    0x1a17: v1a17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a2c: v1a2c = AND v1a17(0xffffffffffffffffffffffffffffffffffffffff), v1a16
    0x1a2e: MSTORE v19fe(0x0), v1a2c
    0x1a2f: v1a2f(0x20) = CONST 
    0x1a31: v1a31(0x20) = ADD v1a2f(0x20), v19fe(0x0)
    0x1a34: MSTORE v1a31(0x20), v19fc(0x7)
    0x1a35: v1a35(0x20) = CONST 
    0x1a37: v1a37(0x40) = ADD v1a35(0x20), v1a31(0x20)
    0x1a38: v1a38(0x0) = CONST 
    0x1a3a: v1a3a = SHA3 v1a38(0x0), v1a37(0x40)
    0x1a3b: v1a3b(0x0) = CONST 
    0x1a3e: v1a3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a53: v1a53 = AND v1a3e(0xffffffffffffffffffffffffffffffffffffffff), v827
    0x1a54: v1a54(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a69: v1a69 = AND v1a54(0xffffffffffffffffffffffffffffffffffffffff), v1a53
    0x1a6b: MSTORE v1a3b(0x0), v1a69
    0x1a6c: v1a6c(0x20) = CONST 
    0x1a6e: v1a6e(0x20) = ADD v1a6c(0x20), v1a3b(0x0)
    0x1a71: MSTORE v1a6e(0x20), v1a3a
    0x1a72: v1a72(0x20) = CONST 
    0x1a74: v1a74(0x40) = ADD v1a72(0x20), v1a6e(0x20)
    0x1a75: v1a75(0x0) = CONST 
    0x1a77: v1a77 = SHA3 v1a75(0x0), v1a74(0x40)
    0x1a78: v1a78 = SLOAD v1a77
    0x1a7f: JUMP v7eb(0x835)

    Begin block 0x835
    prev=[0x19f9], succ=[]
    =================================
    0x836: v836(0x40) = CONST 
    0x838: v838 = MLOAD v836(0x40)
    0x83c: MSTORE v838, v1a78
    0x83d: v83d(0x20) = CONST 
    0x83f: v83f = ADD v83d(0x20), v838
    0x843: v843(0x40) = CONST 
    0x845: v845 = MLOAD v843(0x40)
    0x848: v848 = SUB v83f, v845
    0x84a: RETURN v845, v848

}

function freezeAccount(address)() public {
    Begin block 0x84b
    prev=[], succ=[0x852, 0x856]
    =================================
    0x84c: v84c = CALLVALUE 
    0x84d: v84d = ISZERO v84c
    0x84e: v84e(0x856) = CONST 
    0x851: JUMPI v84e(0x856), v84d

    Begin block 0x852
    prev=[0x84b], succ=[]
    =================================
    0x852: v852(0x0) = CONST 
    0x855: REVERT v852(0x0), v852(0x0)

    Begin block 0x856
    prev=[0x84b], succ=[0x1a80]
    =================================
    0x857: v857(0x882) = CONST 
    0x85a: v85a(0x4) = CONST 
    0x85e: v85e = CALLDATALOAD v85a(0x4)
    0x85f: v85f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x874: v874 = AND v85f(0xffffffffffffffffffffffffffffffffffffffff), v85e
    0x876: v876(0x20) = CONST 
    0x878: v878(0x24) = ADD v876(0x20), v85a(0x4)
    0x87e: v87e(0x1a80) = CONST 
    0x881: JUMP v87e(0x1a80)

    Begin block 0x1a80
    prev=[0x856], succ=[0x1ad8, 0x1adc]
    =================================
    0x1a81: v1a81(0x3) = CONST 
    0x1a83: v1a83(0x0) = CONST 
    0x1a86: v1a86 = SLOAD v1a81(0x3)
    0x1a88: v1a88(0x100) = CONST 
    0x1a8b: v1a8b(0x1) = EXP v1a88(0x100), v1a83(0x0)
    0x1a8d: v1a8d = DIV v1a86, v1a8b(0x1)
    0x1a8e: v1a8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aa3: v1aa3 = AND v1a8e(0xffffffffffffffffffffffffffffffffffffffff), v1a8d
    0x1aa4: v1aa4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ab9: v1ab9 = AND v1aa4(0xffffffffffffffffffffffffffffffffffffffff), v1aa3
    0x1aba: v1aba = CALLER 
    0x1abb: v1abb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ad0: v1ad0 = AND v1abb(0xffffffffffffffffffffffffffffffffffffffff), v1aba
    0x1ad1: v1ad1 = EQ v1ad0, v1ab9
    0x1ad2: v1ad2 = ISZERO v1ad1
    0x1ad3: v1ad3 = ISZERO v1ad2
    0x1ad4: v1ad4(0x1adc) = CONST 
    0x1ad7: JUMPI v1ad4(0x1adc), v1ad3

    Begin block 0x1ad8
    prev=[0x1a80], succ=[]
    =================================
    0x1ad8: v1ad8(0x0) = CONST 
    0x1adb: REVERT v1ad8(0x0), v1ad8(0x0)

    Begin block 0x1adc
    prev=[0x1a80], succ=[0x882]
    =================================
    0x1add: v1add(0x1) = CONST 
    0x1adf: v1adf(0x9) = CONST 
    0x1ae1: v1ae1(0x0) = CONST 
    0x1ae4: v1ae4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1af9: v1af9 = AND v1ae4(0xffffffffffffffffffffffffffffffffffffffff), v874
    0x1afa: v1afa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b0f: v1b0f = AND v1afa(0xffffffffffffffffffffffffffffffffffffffff), v1af9
    0x1b11: MSTORE v1ae1(0x0), v1b0f
    0x1b12: v1b12(0x20) = CONST 
    0x1b14: v1b14(0x20) = ADD v1b12(0x20), v1ae1(0x0)
    0x1b17: MSTORE v1b14(0x20), v1adf(0x9)
    0x1b18: v1b18(0x20) = CONST 
    0x1b1a: v1b1a(0x40) = ADD v1b18(0x20), v1b14(0x20)
    0x1b1b: v1b1b(0x0) = CONST 
    0x1b1d: v1b1d = SHA3 v1b1b(0x0), v1b1a(0x40)
    0x1b1e: v1b1e(0x0) = CONST 
    0x1b20: v1b20(0x100) = CONST 
    0x1b23: v1b23(0x1) = EXP v1b20(0x100), v1b1e(0x0)
    0x1b25: v1b25 = SLOAD v1b1d
    0x1b27: v1b27(0xff) = CONST 
    0x1b29: v1b29(0xff) = MUL v1b27(0xff), v1b23(0x1)
    0x1b2a: v1b2a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1b29(0xff)
    0x1b2b: v1b2b = AND v1b2a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1b25
    0x1b2e: v1b2e(0x0) = ISZERO v1add(0x1)
    0x1b2f: v1b2f(0x1) = ISZERO v1b2e(0x0)
    0x1b30: v1b30(0x1) = MUL v1b2f(0x1), v1b23(0x1)
    0x1b31: v1b31 = OR v1b30(0x1), v1b2b
    0x1b33: SSTORE v1b1d, v1b31
    0x1b36: JUMP v857(0x882)

    Begin block 0x882
    prev=[0x1adc], succ=[]
    =================================
    0x883: STOP 

}

function 0x884(v884arg0, v884arg1, v884arg2) private {
    Begin block 0x884
    prev=[], succ=[0x891, 0x892]
    =================================
    0x885: v885(0x0) = CONST 
    0x88b: v88b = ISZERO v884arg0
    0x88c: v88c = ISZERO v88b
    0x88d: v88d(0x892) = CONST 
    0x890: JUMPI v88d(0x892), v88c

    Begin block 0x891
    prev=[0x884], succ=[]
    =================================
    0x891: THROW 

    Begin block 0x892
    prev=[0x884], succ=[]
    =================================
    0x893: v893 = DIV v884arg1, v884arg0
    0x89e: RETURNPRIVATE v884arg2, v893

}

function 0x8b8(v8b8arg0) private {
    Begin block 0x8b8
    prev=[], succ=[0x908, 0x13cc0]
    =================================
    0x8b9: v8b9(0xa) = CONST 
    0x8bc: v8bc = SLOAD v8b9(0xa)
    0x8bd: v8bd(0x1) = CONST 
    0x8c0: v8c0(0x1) = CONST 
    0x8c2: v8c2 = AND v8c0(0x1), v8bc
    0x8c3: v8c3 = ISZERO v8c2
    0x8c4: v8c4(0x100) = CONST 
    0x8c7: v8c7 = MUL v8c4(0x100), v8c3
    0x8c8: v8c8 = SUB v8c7, v8bd(0x1)
    0x8c9: v8c9 = AND v8c8, v8bc
    0x8ca: v8ca(0x2) = CONST 
    0x8cd: v8cd = DIV v8c9, v8ca(0x2)
    0x8cf: v8cf(0x1f) = CONST 
    0x8d1: v8d1 = ADD v8cf(0x1f), v8cd
    0x8d2: v8d2(0x20) = CONST 
    0x8d6: v8d6 = DIV v8d1, v8d2(0x20)
    0x8d7: v8d7 = MUL v8d6, v8d2(0x20)
    0x8d8: v8d8(0x20) = CONST 
    0x8da: v8da = ADD v8d8(0x20), v8d7
    0x8db: v8db(0x40) = CONST 
    0x8dd: v8dd = MLOAD v8db(0x40)
    0x8e0: v8e0 = ADD v8dd, v8da
    0x8e1: v8e1(0x40) = CONST 
    0x8e3: MSTORE v8e1(0x40), v8e0
    0x8ea: MSTORE v8dd, v8cd
    0x8eb: v8eb(0x20) = CONST 
    0x8ed: v8ed = ADD v8eb(0x20), v8dd
    0x8f0: v8f0 = SLOAD v8b9(0xa)
    0x8f1: v8f1(0x1) = CONST 
    0x8f4: v8f4(0x1) = CONST 
    0x8f6: v8f6 = AND v8f4(0x1), v8f0
    0x8f7: v8f7 = ISZERO v8f6
    0x8f8: v8f8(0x100) = CONST 
    0x8fb: v8fb = MUL v8f8(0x100), v8f7
    0x8fc: v8fc = SUB v8fb, v8f1(0x1)
    0x8fd: v8fd = AND v8fc, v8f0
    0x8fe: v8fe(0x2) = CONST 
    0x901: v901 = DIV v8fd, v8fe(0x2)
    0x903: v903 = ISZERO v901
    0x904: v904(0x13cc0) = CONST 
    0x907: JUMPI v904(0x13cc0), v903

    Begin block 0x908
    prev=[0x8b8], succ=[0x910, 0x923]
    =================================
    0x909: v909(0x1f) = CONST 
    0x90b: v90b = LT v909(0x1f), v901
    0x90c: v90c(0x923) = CONST 
    0x90f: JUMPI v90c(0x923), v90b

    Begin block 0x910
    prev=[0x908], succ=[0x13ce7]
    =================================
    0x910: v910(0x100) = CONST 
    0x915: v915 = SLOAD v8b9(0xa)
    0x916: v916 = DIV v915, v910(0x100)
    0x917: v917 = MUL v916, v910(0x100)
    0x919: MSTORE v8ed, v917
    0x91b: v91b(0x20) = CONST 
    0x91d: v91d = ADD v91b(0x20), v8ed
    0x91f: v91f(0x13ce7) = CONST 
    0x922: JUMP v91f(0x13ce7)

    Begin block 0x13ce7
    prev=[0x910], succ=[]
    =================================
    0x13cee: RETURNPRIVATE v8b8arg0, v8dd, v8b8arg0

    Begin block 0x923
    prev=[0x908], succ=[0x931]
    =================================
    0x925: v925 = ADD v8ed, v901
    0x928: v928(0x0) = CONST 
    0x92a: MSTORE v928(0x0), v8b9(0xa)
    0x92b: v92b(0x20) = CONST 
    0x92d: v92d(0x0) = CONST 
    0x92f: v92f = SHA3 v92d(0x0), v92b(0x20)
    0x6230: v6230(0x931) = CONST 
    0x6250: JUMP v6230(0x931)

    Begin block 0x931
    prev=[0x923, 0x931], succ=[0x931, 0x945]
    =================================
    0x931_0x0: v931_0 = PHI v8ed, v93d
    0x931_0x1: v931_1 = PHI v92f, v939
    0x933: v933 = SLOAD v931_1
    0x935: MSTORE v931_0, v933
    0x937: v937(0x1) = CONST 
    0x939: v939 = ADD v937(0x1), v931_1
    0x93b: v93b(0x20) = CONST 
    0x93d: v93d = ADD v93b(0x20), v931_0
    0x940: v940 = GT v925, v93d
    0x941: v941(0x931) = CONST 
    0x944: JUMPI v941(0x931), v940

    Begin block 0x945
    prev=[0x931], succ=[0x13d83]
    =================================
    0x947: v947 = SUB v93d, v925
    0x948: v948(0x1f) = CONST 
    0x94a: v94a = AND v948(0x1f), v947
    0x94c: v94c = ADD v925, v94a
    0x6c30: v6c30(0x13d83) = CONST 
    0x6c50: JUMP v6c30(0x13d83)

    Begin block 0x13d83
    prev=[0x945], succ=[]
    =================================
    0x13d8a: RETURNPRIVATE v8b8arg0, v8dd, v8b8arg0

    Begin block 0x13cc0
    prev=[0x8b8], succ=[]
    =================================
    0x13cc7: RETURNPRIVATE v8b8arg0, v8dd, v8b8arg0

}

function 0xd7f(vd7farg0, vd7farg1, vd7farg2) private {
    Begin block 0xd7f
    prev=[], succ=[0xdd2, 0xdd6]
    =================================
    0xd80: vd80(0x0) = CONST 
    0xd84: vd84 = MLOAD vd7farg1
    0xd87: vd87(0x6) = CONST 
    0xd89: vd89(0x0) = CONST 
    0xd8b: vd8b = CALLER 
    0xd8c: vd8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda1: vda1 = AND vd8c(0xffffffffffffffffffffffffffffffffffffffff), vd8b
    0xda2: vda2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb7: vdb7 = AND vda2(0xffffffffffffffffffffffffffffffffffffffff), vda1
    0xdb9: MSTORE vd89(0x0), vdb7
    0xdba: vdba(0x20) = CONST 
    0xdbc: vdbc(0x20) = ADD vdba(0x20), vd89(0x0)
    0xdbf: MSTORE vdbc(0x20), vd87(0x6)
    0xdc0: vdc0(0x20) = CONST 
    0xdc2: vdc2(0x40) = ADD vdc0(0x20), vdbc(0x20)
    0xdc3: vdc3(0x0) = CONST 
    0xdc5: vdc5 = SHA3 vdc3(0x0), vdc2(0x40)
    0xdc6: vdc6 = SLOAD vdc5
    0xdc9: vdc9 = MUL vd7farg0, vd84
    0xdca: vdca = GT vdc9, vdc6
    0xdcb: vdcb = ISZERO vdca
    0xdcc: vdcc = ISZERO vdcb
    0xdcd: vdcd = ISZERO vdcc
    0xdce: vdce(0xdd6) = CONST 
    0xdd1: JUMPI vdce(0xdd6), vdcd

    Begin block 0xdd2
    prev=[0xd7f], succ=[]
    =================================
    0xdd2: vdd2(0x0) = CONST 
    0xdd5: REVERT vdd2(0x0), vdd2(0x0)

    Begin block 0xdd6
    prev=[0xd7f], succ=[0xddb]
    =================================
    0xdd7: vdd7(0x0) = CONST 
    0x8a30: v8a30(0xddb) = CONST 
    0x8a50: JUMP v8a30(0xddb)

    Begin block 0xddb
    prev=[0xdd6, 0xe04], succ=[0xde4, 0xe12]
    =================================
    0xddb_0x0: vddb_0 = PHI vdd7(0x0), ve0a
    0xdde: vdde = LT vddb_0, vd84
    0xddf: vddf = ISZERO vdde
    0xde0: vde0(0xe12) = CONST 
    0xde3: JUMPI vde0(0xe12), vddf

    Begin block 0xde4
    prev=[0xddb], succ=[0xdf3, 0xdf4]
    =================================
    0xde4: vde4(0xe04) = CONST 
    0xde4_0x0: vde4_0 = PHI vdd7(0x0), ve0a
    0xdea: vdea = MLOAD vd7farg1
    0xdec: vdec = LT vde4_0, vdea
    0xded: vded = ISZERO vdec
    0xdee: vdee = ISZERO vded
    0xdef: vdef(0xdf4) = CONST 
    0xdf2: JUMPI vdef(0xdf4), vdee

    Begin block 0xdf3
    prev=[0xde4], succ=[]
    =================================
    0xdf3: THROW 

    Begin block 0xdf4
    prev=[0xde4], succ=[0x14c20xd7f]
    =================================
    0xdf4_0x0: vdf4_0 = PHI vdd7(0x0), ve0a
    0xdf6: vdf6(0x20) = CONST 
    0xdf8: vdf8 = ADD vdf6(0x20), vd7farg1
    0xdfa: vdfa(0x20) = CONST 
    0xdfc: vdfc = MUL vdfa(0x20), vdf4_0
    0xdfd: vdfd = ADD vdfc, vdf8
    0xdfe: vdfe = MLOAD vdfd
    0xe00: ve00(0x14c2) = CONST 
    0xe03: JUMP ve00(0x14c2)

    Begin block 0x14c20xd7f
    prev=[0xdf4], succ=[0x150e0xd7f, 0x15120xd7f]
    =================================
    0x14c30xd7f: vd7f14c3(0x0) = CONST 
    0x14c60xd7f: vd7f14c6(0x6) = CONST 
    0x14c80xd7f: vd7f14c8(0x0) = CONST 
    0x14ca0xd7f: vd7f14ca = CALLER 
    0x14cb0xd7f: vd7f14cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e00xd7f: vd7f14e0 = AND vd7f14cb(0xffffffffffffffffffffffffffffffffffffffff), vd7f14ca
    0x14e10xd7f: vd7f14e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f60xd7f: vd7f14f6 = AND vd7f14e1(0xffffffffffffffffffffffffffffffffffffffff), vd7f14e0
    0x14f80xd7f: MSTORE vd7f14c8(0x0), vd7f14f6
    0x14f90xd7f: vd7f14f9(0x20) = CONST 
    0x14fb0xd7f: vd7f14fb(0x20) = ADD vd7f14f9(0x20), vd7f14c8(0x0)
    0x14fe0xd7f: MSTORE vd7f14fb(0x20), vd7f14c6(0x6)
    0x14ff0xd7f: vd7f14ff(0x20) = CONST 
    0x15010xd7f: vd7f1501(0x40) = ADD vd7f14ff(0x20), vd7f14fb(0x20)
    0x15020xd7f: vd7f1502(0x0) = CONST 
    0x15040xd7f: vd7f1504 = SHA3 vd7f1502(0x0), vd7f1501(0x40)
    0x15050xd7f: vd7f1505 = SLOAD vd7f1504
    0x15060xd7f: vd7f1506 = LT vd7f1505, vd7farg0
    0x15070xd7f: vd7f1507 = ISZERO vd7f1506
    0x15080xd7f: vd7f1508 = ISZERO vd7f1507
    0x15090xd7f: vd7f1509 = ISZERO vd7f1508
    0x150a0xd7f: vd7f150a(0x1512) = CONST 
    0x150d0xd7f: JUMPI vd7f150a(0x1512), vd7f1509

    Begin block 0x150e0xd7f
    prev=[0x14c20xd7f], succ=[]
    =================================
    0x150e0xd7f: vd7f150e(0x0) = CONST 
    0x15110xd7f: REVERT vd7f150e(0x0), vd7f150e(0x0)

    Begin block 0x15120xd7f
    prev=[0x14c20xd7f], succ=[0x15710xd7f, 0x156d0xd7f]
    =================================
    0x15130xd7f: vd7f1513(0x0) = CONST 
    0x15150xd7f: vd7f1515(0x1) = ISZERO vd7f1513(0x0)
    0x15160xd7f: vd7f1516(0x0) = ISZERO vd7f1515(0x1)
    0x15170xd7f: vd7f1517(0x9) = CONST 
    0x15190xd7f: vd7f1519(0x0) = CONST 
    0x151b0xd7f: vd7f151b = CALLER 
    0x151c0xd7f: vd7f151c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15310xd7f: vd7f1531 = AND vd7f151c(0xffffffffffffffffffffffffffffffffffffffff), vd7f151b
    0x15320xd7f: vd7f1532(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15470xd7f: vd7f1547 = AND vd7f1532(0xffffffffffffffffffffffffffffffffffffffff), vd7f1531
    0x15490xd7f: MSTORE vd7f1519(0x0), vd7f1547
    0x154a0xd7f: vd7f154a(0x20) = CONST 
    0x154c0xd7f: vd7f154c(0x20) = ADD vd7f154a(0x20), vd7f1519(0x0)
    0x154f0xd7f: MSTORE vd7f154c(0x20), vd7f1517(0x9)
    0x15500xd7f: vd7f1550(0x20) = CONST 
    0x15520xd7f: vd7f1552(0x40) = ADD vd7f1550(0x20), vd7f154c(0x20)
    0x15530xd7f: vd7f1553(0x0) = CONST 
    0x15550xd7f: vd7f1555 = SHA3 vd7f1553(0x0), vd7f1552(0x40)
    0x15560xd7f: vd7f1556(0x0) = CONST 
    0x15590xd7f: vd7f1559 = SLOAD vd7f1555
    0x155b0xd7f: vd7f155b(0x100) = CONST 
    0x155e0xd7f: vd7f155e(0x1) = EXP vd7f155b(0x100), vd7f1556(0x0)
    0x15600xd7f: vd7f1560 = DIV vd7f1559, vd7f155e(0x1)
    0x15610xd7f: vd7f1561(0xff) = CONST 
    0x15630xd7f: vd7f1563 = AND vd7f1561(0xff), vd7f1560
    0x15640xd7f: vd7f1564 = ISZERO vd7f1563
    0x15650xd7f: vd7f1565 = ISZERO vd7f1564
    0x15660xd7f: vd7f1566 = EQ vd7f1565, vd7f1516(0x0)
    0x15670xd7f: vd7f1567 = ISZERO vd7f1566
    0x15680xd7f: vd7f1568 = ISZERO vd7f1567
    0x15690xd7f: vd7f1569(0x1571) = CONST 
    0x156c0xd7f: JUMPI vd7f1569(0x1571), vd7f1568

    Begin block 0x15710xd7f
    prev=[0x15120xd7f], succ=[0xe04]
    =================================
    0x15730xd7f: vd7f1573(0x6) = CONST 
    0x15750xd7f: vd7f1575(0x0) = CONST 
    0x15770xd7f: vd7f1577 = CALLER 
    0x15780xd7f: vd7f1578(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x158d0xd7f: vd7f158d = AND vd7f1578(0xffffffffffffffffffffffffffffffffffffffff), vd7f1577
    0x158e0xd7f: vd7f158e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a30xd7f: vd7f15a3 = AND vd7f158e(0xffffffffffffffffffffffffffffffffffffffff), vd7f158d
    0x15a50xd7f: MSTORE vd7f1575(0x0), vd7f15a3
    0x15a60xd7f: vd7f15a6(0x20) = CONST 
    0x15a80xd7f: vd7f15a8(0x20) = ADD vd7f15a6(0x20), vd7f1575(0x0)
    0x15ab0xd7f: MSTORE vd7f15a8(0x20), vd7f1573(0x6)
    0x15ac0xd7f: vd7f15ac(0x20) = CONST 
    0x15ae0xd7f: vd7f15ae(0x40) = ADD vd7f15ac(0x20), vd7f15a8(0x20)
    0x15af0xd7f: vd7f15af(0x0) = CONST 
    0x15b10xd7f: vd7f15b1 = SHA3 vd7f15af(0x0), vd7f15ae(0x40)
    0x15b20xd7f: vd7f15b2(0x0) = CONST 
    0x15b60xd7f: vd7f15b6 = SLOAD vd7f15b1
    0x15b70xd7f: vd7f15b7 = SUB vd7f15b6, vd7farg0
    0x15bd0xd7f: SSTORE vd7f15b1, vd7f15b7
    0x15c00xd7f: vd7f15c0(0x6) = CONST 
    0x15c20xd7f: vd7f15c2(0x0) = CONST 
    0x15c50xd7f: vd7f15c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15da0xd7f: vd7f15da = AND vd7f15c5(0xffffffffffffffffffffffffffffffffffffffff), vdfe
    0x15db0xd7f: vd7f15db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15f00xd7f: vd7f15f0 = AND vd7f15db(0xffffffffffffffffffffffffffffffffffffffff), vd7f15da
    0x15f20xd7f: MSTORE vd7f15c2(0x0), vd7f15f0
    0x15f30xd7f: vd7f15f3(0x20) = CONST 
    0x15f50xd7f: vd7f15f5(0x20) = ADD vd7f15f3(0x20), vd7f15c2(0x0)
    0x15f80xd7f: MSTORE vd7f15f5(0x20), vd7f15c0(0x6)
    0x15f90xd7f: vd7f15f9(0x20) = CONST 
    0x15fb0xd7f: vd7f15fb(0x40) = ADD vd7f15f9(0x20), vd7f15f5(0x20)
    0x15fc0xd7f: vd7f15fc(0x0) = CONST 
    0x15fe0xd7f: vd7f15fe = SHA3 vd7f15fc(0x0), vd7f15fb(0x40)
    0x15ff0xd7f: vd7f15ff(0x0) = CONST 
    0x16030xd7f: vd7f1603 = SLOAD vd7f15fe
    0x16040xd7f: vd7f1604 = ADD vd7f1603, vd7farg0
    0x160a0xd7f: SSTORE vd7f15fe, vd7f1604
    0x160d0xd7f: vd7f160d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16220xd7f: vd7f1622 = AND vd7f160d(0xffffffffffffffffffffffffffffffffffffffff), vdfe
    0x16230xd7f: vd7f1623 = CALLER 
    0x16240xd7f: vd7f1624(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16390xd7f: vd7f1639 = AND vd7f1624(0xffffffffffffffffffffffffffffffffffffffff), vd7f1623
    0x163a0xd7f: vd7f163a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x165c0xd7f: vd7f165c(0x40) = CONST 
    0x165e0xd7f: vd7f165e = MLOAD vd7f165c(0x40)
    0x16620xd7f: MSTORE vd7f165e, vd7farg0
    0x16630xd7f: vd7f1663(0x20) = CONST 
    0x16650xd7f: vd7f1665 = ADD vd7f1663(0x20), vd7f165e
    0x16690xd7f: vd7f1669(0x40) = CONST 
    0x166b0xd7f: vd7f166b = MLOAD vd7f1669(0x40)
    0x166e0xd7f: vd7f166e = SUB vd7f1665, vd7f166b
    0x16700xd7f: LOG3 vd7f166b, vd7f166e, vd7f163a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vd7f1639, vd7f1622
    0x16710xd7f: vd7f1671(0x1) = CONST 
    0x16790xd7f: JUMP vde4(0xe04)

    Begin block 0xe04
    prev=[0x15710xd7f], succ=[0xddb]
    =================================
    0xe04_0x1: ve04_1 = PHI vdd7(0x0), ve0a
    0xe08: ve08(0x1) = CONST 
    0xe0a: ve0a = ADD ve08(0x1), ve04_1
    0xe0e: ve0e(0xddb) = CONST 
    0xe11: JUMP ve0e(0xddb)

    Begin block 0x156d0xd7f
    prev=[0x15120xd7f], succ=[]
    =================================
    0x156d0xd7f: vd7f156d(0x0) = CONST 
    0x15700xd7f: REVERT vd7f156d(0x0), vd7f156d(0x0)

    Begin block 0xe12
    prev=[0xddb], succ=[]
    =================================
    0xe17: RETURNPRIVATE vd7farg2

}

function 0xe57(ve57arg0) private {
    Begin block 0xe57
    prev=[], succ=[0xeaf, 0xeb3]
    =================================
    0xe58: ve58(0x3) = CONST 
    0xe5a: ve5a(0x0) = CONST 
    0xe5d: ve5d = SLOAD ve58(0x3)
    0xe5f: ve5f(0x100) = CONST 
    0xe62: ve62(0x1) = EXP ve5f(0x100), ve5a(0x0)
    0xe64: ve64 = DIV ve5d, ve62(0x1)
    0xe65: ve65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7a: ve7a = AND ve65(0xffffffffffffffffffffffffffffffffffffffff), ve64
    0xe7b: ve7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe90: ve90 = AND ve7b(0xffffffffffffffffffffffffffffffffffffffff), ve7a
    0xe91: ve91 = CALLER 
    0xe92: ve92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea7: vea7 = AND ve92(0xffffffffffffffffffffffffffffffffffffffff), ve91
    0xea8: vea8 = EQ vea7, ve90
    0xea9: vea9 = ISZERO vea8
    0xeaa: veaa = ISZERO vea9
    0xeab: veab(0xeb3) = CONST 
    0xeae: JUMPI veab(0xeb3), veaa

    Begin block 0xeaf
    prev=[0xe57], succ=[]
    =================================
    0xeaf: veaf(0x0) = CONST 
    0xeb2: REVERT veaf(0x0), veaf(0x0)

    Begin block 0xeb3
    prev=[0xe57], succ=[0xf28, 0xf2c]
    =================================
    0xeb4: veb4(0x3) = CONST 
    0xeb6: veb6(0x0) = CONST 
    0xeb9: veb9 = SLOAD veb4(0x3)
    0xebb: vebb(0x100) = CONST 
    0xebe: vebe(0x1) = EXP vebb(0x100), veb6(0x0)
    0xec0: vec0 = DIV veb9, vebe(0x1)
    0xec1: vec1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed6: ved6 = AND vec1(0xffffffffffffffffffffffffffffffffffffffff), vec0
    0xed7: ved7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeec: veec = AND ved7(0xffffffffffffffffffffffffffffffffffffffff), ved6
    0xeed: veed(0x8fc) = CONST 
    0xef0: vef0 = ADDRESS 
    0xef1: vef1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf06: vf06 = AND vef1(0xffffffffffffffffffffffffffffffffffffffff), vef0
    0xf07: vf07 = BALANCE vf06
    0xf0a: vf0a = ISZERO vf07
    0xf0b: vf0b = MUL vf0a, veed(0x8fc)
    0xf0d: vf0d(0x40) = CONST 
    0xf0f: vf0f = MLOAD vf0d(0x40)
    0xf10: vf10(0x0) = CONST 
    0xf12: vf12(0x40) = CONST 
    0xf14: vf14 = MLOAD vf12(0x40)
    0xf17: vf17 = SUB vf0f, vf14
    0xf1c: vf1c = CALL vf0b, veec, vf07, vf14, vf17, vf14, vf10(0x0)
    0xf22: vf22 = ISZERO vf1c
    0xf23: vf23 = ISZERO vf22
    0xf24: vf24(0xf2c) = CONST 
    0xf27: JUMPI vf24(0xf2c), vf23

    Begin block 0xf28
    prev=[0xeb3], succ=[]
    =================================
    0xf28: vf28(0x0) = CONST 
    0xf2b: REVERT vf28(0x0), vf28(0x0)

    Begin block 0xf2c
    prev=[0xeb3], succ=[]
    =================================
    0xf2d: RETURNPRIVATE ve57arg0

}

