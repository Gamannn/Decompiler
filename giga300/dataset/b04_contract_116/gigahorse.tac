// ---- Gigahorse recovered facts ----
// Contract: b04_contract_116
// Public functions (25):
//   MAX_AMOUNT_SCALE()  [0xca0e2e20]
//   MIN_AMOUNT_SCALE()  [0x3acec15f]
//   claim(address,address,uint256)  [0x996cba68]
//   controllerNode()  [0xe2b4ce97]
//   cryptoFloat()  [0xa036ba60]
//   ensRegistry()  [0x7d73b231]
//   fallback()  [0x00000000]
//   floatLocked()  [0x940b9c3b]
//   holderLocked()  [0xf15ff455]
//   licenceAmountScaled()  [0xac904c63]
//   licenceDAO()  [0x3a7afe02]
//   licenceDAOLocked()  [0xe30c5fa8]
//   load(address,uint256)  [0x1b3c96b4]
//   lockFloat()  [0xd08b4ecc]
//   lockHolder()  [0xd1696b16]
//   lockLicenceDAO()  [0x4ac22b3c]
//   lockTKNContractAddress()  [0xbf25c91]
//   tknContractAddress()  [0x99a5e1d0]
//   tknContractAddressLocked()  [0x837c70ef]
//   tokenHolder()  [0x420a83e7]
//   updateFloat(address)  [0xd0cddd67]
//   updateHolder(address)  [0x42719faa]
//   updateLicenceAmount(uint256)  [0x68ce74e7]
//   updateLicenceDAO(address)  [0xe3d80242]
//   updateTKNContractAddress(address)  [0xd42e82f]
// Storage (12 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x6, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x6_20_20]
//   slot 0x6, bytes 21-21, width 1 byte (bool/uint8-sized)   [stor0x6_21_21]
//   slot 0x6, bytes 22-22, width 1 byte (bool/uint8-sized)   [stor0x6_22_22]
//   slot 0x6, bytes 23-23, width 1 byte (bool/uint8-sized)   [stor0x6_23_23]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
// Access-guarded functions (1):
//   updateLicenceAmount(uint256) guarded by stor0x6_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x412b6]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x174b6: v174b6(0x412b6) = CONST 
    0x174d6: JUMPI v174b6(0x412b6), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0xb6]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x996cba68) = CONST 
    0x19: v19 = GT v14(0x996cba68), v12
    0x1a: v1a(0xb6) = CONST 
    0x1d: JUMPI v1a(0xb6), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x6f]
    =================================
    0x1f: v1f(0xd0cddd67) = CONST 
    0x24: v24 = GT v1f(0xd0cddd67), v12
    0x25: v25(0x6f) = CONST 
    0x28: JUMPI v25(0x6f), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x322b6]
    =================================
    0x2a: v2a(0xd0cddd67) = CONST 
    0x2f: v2f = EQ v2a(0xd0cddd67), v12
    0x17eb6: v17eb6(0x322b6) = CONST 
    0x17ed6: JUMPI v17eb6(0x322b6), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x32cb6]
    =================================
    0x35: v35(0xd1696b16) = CONST 
    0x3a: v3a = EQ v35(0xd1696b16), v12
    0x188b6: v188b6(0x32cb6) = CONST 
    0x188d6: JUMPI v188b6(0x32cb6), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x336b6]
    =================================
    0x40: v40(0xe2b4ce97) = CONST 
    0x45: v45 = EQ v40(0xe2b4ce97), v12
    0x192b6: v192b6(0x336b6) = CONST 
    0x192d6: JUMPI v192b6(0x336b6), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x340b6]
    =================================
    0x4b: v4b(0xe30c5fa8) = CONST 
    0x50: v50 = EQ v4b(0xe30c5fa8), v12
    0x19cb6: v19cb6(0x340b6) = CONST 
    0x19cd6: JUMPI v19cb6(0x340b6), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x34ab6]
    =================================
    0x56: v56(0xe3d80242) = CONST 
    0x5b: v5b = EQ v56(0xe3d80242), v12
    0x1a6b6: v1a6b6(0x34ab6) = CONST 
    0x1a6d6: JUMPI v1a6b6(0x34ab6), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x6b, 0x354b6]
    =================================
    0x61: v61(0xf15ff455) = CONST 
    0x66: v66 = EQ v61(0xf15ff455), v12
    0x1b0b6: v1b0b6(0x354b6) = CONST 
    0x1b0d6: JUMPI v1b0b6(0x354b6), v66

    Begin block 0x6b
    prev=[0x60], succ=[0xb4c1]
    =================================
    0x6b: v6b(0xb4c1) = CONST 
    0x6e: JUMP v6b(0xb4c1)

    Begin block 0xb4c1
    prev=[0x6b], succ=[]
    =================================
    0xb4c2: STOP 

    Begin block 0x354b6
    prev=[0x60], succ=[]
    =================================
    0x354d6: v354d6(0x444) = CONST 
    0x354f6: CALLPRIVATE v354d6(0x444)

    Begin block 0x34ab6
    prev=[0x55], succ=[]
    =================================
    0x34ad6: v34ad6(0x411) = CONST 
    0x34af6: CALLPRIVATE v34ad6(0x411)

    Begin block 0x340b6
    prev=[0x4a], succ=[]
    =================================
    0x340d6: v340d6(0x3fc) = CONST 
    0x340f6: CALLPRIVATE v340d6(0x3fc)

    Begin block 0x336b6
    prev=[0x3f], succ=[]
    =================================
    0x336d6: v336d6(0x3e7) = CONST 
    0x336f6: CALLPRIVATE v336d6(0x3e7)

    Begin block 0x32cb6
    prev=[0x34], succ=[]
    =================================
    0x32cd6: v32cd6(0x3d2) = CONST 
    0x32cf6: CALLPRIVATE v32cd6(0x3d2)

    Begin block 0x322b6
    prev=[0x29], succ=[]
    =================================
    0x322d6: v322d6(0x39f) = CONST 
    0x322f6: CALLPRIVATE v322d6(0x39f)

    Begin block 0x6f
    prev=[0x1e], succ=[0x7b, 0x2e6b6]
    =================================
    0x71: v71(0x996cba68) = CONST 
    0x76: v76 = EQ v71(0x996cba68), v12
    0x1bab6: v1bab6(0x2e6b6) = CONST 
    0x1bad6: JUMPI v1bab6(0x2e6b6), v76

    Begin block 0x7b
    prev=[0x6f], succ=[0x86, 0x2f0b6]
    =================================
    0x7c: v7c(0x99a5e1d0) = CONST 
    0x81: v81 = EQ v7c(0x99a5e1d0), v12
    0x1c4b6: v1c4b6(0x2f0b6) = CONST 
    0x1c4d6: JUMPI v1c4b6(0x2f0b6), v81

    Begin block 0x86
    prev=[0x7b], succ=[0x91, 0x2fab6]
    =================================
    0x87: v87(0xa036ba60) = CONST 
    0x8c: v8c = EQ v87(0xa036ba60), v12
    0x1ceb6: v1ceb6(0x2fab6) = CONST 
    0x1ced6: JUMPI v1ceb6(0x2fab6), v8c

    Begin block 0x91
    prev=[0x86], succ=[0x9c, 0x304b6]
    =================================
    0x92: v92(0xac904c63) = CONST 
    0x97: v97 = EQ v92(0xac904c63), v12
    0x1d8b6: v1d8b6(0x304b6) = CONST 
    0x1d8d6: JUMPI v1d8b6(0x304b6), v97

    Begin block 0x9c
    prev=[0x91], succ=[0xa7, 0x30eb6]
    =================================
    0x9d: v9d(0xca0e2e20) = CONST 
    0xa2: va2 = EQ v9d(0xca0e2e20), v12
    0x1e2b6: v1e2b6(0x30eb6) = CONST 
    0x1e2d6: JUMPI v1e2b6(0x30eb6), va2

    Begin block 0xa7
    prev=[0x9c], succ=[0xb2, 0x318b6]
    =================================
    0xa8: va8(0xd08b4ecc) = CONST 
    0xad: vad = EQ va8(0xd08b4ecc), v12
    0x1ecb6: v1ecb6(0x318b6) = CONST 
    0x1ecd6: JUMPI v1ecb6(0x318b6), vad

    Begin block 0xb2
    prev=[0xa7], succ=[0xb4e2]
    =================================
    0xb2: vb2(0xb4e2) = CONST 
    0xb5: JUMP vb2(0xb4e2)

    Begin block 0xb4e2
    prev=[0xb2], succ=[]
    =================================
    0xb4e3: STOP 

    Begin block 0x318b6
    prev=[0xa7], succ=[]
    =================================
    0x318d6: v318d6(0x38a) = CONST 
    0x318f6: CALLPRIVATE v318d6(0x38a)

    Begin block 0x30eb6
    prev=[0x9c], succ=[]
    =================================
    0x30ed6: v30ed6(0x375) = CONST 
    0x30ef6: CALLPRIVATE v30ed6(0x375)

    Begin block 0x304b6
    prev=[0x91], succ=[]
    =================================
    0x304d6: v304d6(0x360) = CONST 
    0x304f6: CALLPRIVATE v304d6(0x360)

    Begin block 0x2fab6
    prev=[0x86], succ=[]
    =================================
    0x2fad6: v2fad6(0x34b) = CONST 
    0x2faf6: CALLPRIVATE v2fad6(0x34b)

    Begin block 0x2f0b6
    prev=[0x7b], succ=[]
    =================================
    0x2f0d6: v2f0d6(0x336) = CONST 
    0x2f0f6: CALLPRIVATE v2f0d6(0x336)

    Begin block 0x2e6b6
    prev=[0x6f], succ=[]
    =================================
    0x2e6d6: v2e6d6(0x2f3) = CONST 
    0x2e6f6: CALLPRIVATE v2e6d6(0x2f3)

    Begin block 0xb6
    prev=[0xd], succ=[0xc2, 0x108]
    =================================
    0xb8: vb8(0x42719faa) = CONST 
    0xbd: vbd = GT vb8(0x42719faa), v12
    0xbe: vbe(0x108) = CONST 
    0xc1: JUMPI vbe(0x108), vbd

    Begin block 0xc2
    prev=[0xb6], succ=[0xcd, 0x2aab6]
    =================================
    0xc3: vc3(0x42719faa) = CONST 
    0xc8: vc8 = EQ vc3(0x42719faa), v12
    0x1f6b6: v1f6b6(0x2aab6) = CONST 
    0x1f6d6: JUMPI v1f6b6(0x2aab6), vc8

    Begin block 0xcd
    prev=[0xc2], succ=[0xd8, 0x2b4b6]
    =================================
    0xce: vce(0x4ac22b3c) = CONST 
    0xd3: vd3 = EQ vce(0x4ac22b3c), v12
    0x200b6: v200b6(0x2b4b6) = CONST 
    0x200d6: JUMPI v200b6(0x2b4b6), vd3

    Begin block 0xd8
    prev=[0xcd], succ=[0xe3, 0x2beb6]
    =================================
    0xd9: vd9(0x68ce74e7) = CONST 
    0xde: vde = EQ vd9(0x68ce74e7), v12
    0x20ab6: v20ab6(0x2beb6) = CONST 
    0x20ad6: JUMPI v20ab6(0x2beb6), vde

    Begin block 0xe3
    prev=[0xd8], succ=[0xee, 0x2c8b6]
    =================================
    0xe4: ve4(0x7d73b231) = CONST 
    0xe9: ve9 = EQ ve4(0x7d73b231), v12
    0x214b6: v214b6(0x2c8b6) = CONST 
    0x214d6: JUMPI v214b6(0x2c8b6), ve9

    Begin block 0xee
    prev=[0xe3], succ=[0xf9, 0x2d2b6]
    =================================
    0xef: vef(0x837c70ef) = CONST 
    0xf4: vf4 = EQ vef(0x837c70ef), v12
    0x21eb6: v21eb6(0x2d2b6) = CONST 
    0x21ed6: JUMPI v21eb6(0x2d2b6), vf4

    Begin block 0xf9
    prev=[0xee], succ=[0x104, 0x2dcb6]
    =================================
    0xfa: vfa(0x940b9c3b) = CONST 
    0xff: vff = EQ vfa(0x940b9c3b), v12
    0x228b6: v228b6(0x2dcb6) = CONST 
    0x228d6: JUMPI v228b6(0x2dcb6), vff

    Begin block 0x104
    prev=[0xf9], succ=[0xb503]
    =================================
    0x104: v104(0xb503) = CONST 
    0x107: JUMP v104(0xb503)

    Begin block 0xb503
    prev=[0x104], succ=[]
    =================================
    0xb504: STOP 

    Begin block 0x2dcb6
    prev=[0xf9], succ=[]
    =================================
    0x2dcd6: v2dcd6(0x2de) = CONST 
    0x2dcf6: CALLPRIVATE v2dcd6(0x2de)

    Begin block 0x2d2b6
    prev=[0xee], succ=[]
    =================================
    0x2d2d6: v2d2d6(0x2b5) = CONST 
    0x2d2f6: CALLPRIVATE v2d2d6(0x2b5)

    Begin block 0x2c8b6
    prev=[0xe3], succ=[]
    =================================
    0x2c8d6: v2c8d6(0x2a0) = CONST 
    0x2c8f6: CALLPRIVATE v2c8d6(0x2a0)

    Begin block 0x2beb6
    prev=[0xd8], succ=[]
    =================================
    0x2bed6: v2bed6(0x276) = CONST 
    0x2bef6: CALLPRIVATE v2bed6(0x276)

    Begin block 0x2b4b6
    prev=[0xcd], succ=[]
    =================================
    0x2b4d6: v2b4d6(0x261) = CONST 
    0x2b4f6: CALLPRIVATE v2b4d6(0x261)

    Begin block 0x2aab6
    prev=[0xc2], succ=[]
    =================================
    0x2aad6: v2aad6(0x22e) = CONST 
    0x2aaf6: CALLPRIVATE v2aad6(0x22e)

    Begin block 0x108
    prev=[0xb6], succ=[0x114, 0x26eb6]
    =================================
    0x10a: v10a(0xbf25c91) = CONST 
    0x10f: v10f = EQ v10a(0xbf25c91), v12
    0x232b6: v232b6(0x26eb6) = CONST 
    0x232d6: JUMPI v232b6(0x26eb6), v10f

    Begin block 0x114
    prev=[0x108], succ=[0x11f, 0x278b6]
    =================================
    0x115: v115(0xd42e82f) = CONST 
    0x11a: v11a = EQ v115(0xd42e82f), v12
    0x23cb6: v23cb6(0x278b6) = CONST 
    0x23cd6: JUMPI v23cb6(0x278b6), v11a

    Begin block 0x11f
    prev=[0x114], succ=[0x12a, 0x282b6]
    =================================
    0x120: v120(0x1b3c96b4) = CONST 
    0x125: v125 = EQ v120(0x1b3c96b4), v12
    0x246b6: v246b6(0x282b6) = CONST 
    0x246d6: JUMPI v246b6(0x282b6), v125

    Begin block 0x12a
    prev=[0x11f], succ=[0x135, 0x28cb6]
    =================================
    0x12b: v12b(0x3a7afe02) = CONST 
    0x130: v130 = EQ v12b(0x3a7afe02), v12
    0x250b6: v250b6(0x28cb6) = CONST 
    0x250d6: JUMPI v250b6(0x28cb6), v130

    Begin block 0x135
    prev=[0x12a], succ=[0x140, 0x296b6]
    =================================
    0x136: v136(0x3acec15f) = CONST 
    0x13b: v13b = EQ v136(0x3acec15f), v12
    0x25ab6: v25ab6(0x296b6) = CONST 
    0x25ad6: JUMPI v25ab6(0x296b6), v13b

    Begin block 0x140
    prev=[0x135], succ=[0x14b, 0x2a0b6]
    =================================
    0x141: v141(0x420a83e7) = CONST 
    0x146: v146 = EQ v141(0x420a83e7), v12
    0x264b6: v264b6(0x2a0b6) = CONST 
    0x264d6: JUMPI v264b6(0x2a0b6), v146

    Begin block 0x14b
    prev=[0x140], succ=[]
    =================================
    0x14c: STOP 

    Begin block 0x2a0b6
    prev=[0x140], succ=[]
    =================================
    0x2a0d6: v2a0d6(0x219) = CONST 
    0x2a0f6: CALLPRIVATE v2a0d6(0x219)

    Begin block 0x296b6
    prev=[0x135], succ=[]
    =================================
    0x296d6: v296d6(0x1f2) = CONST 
    0x296f6: CALLPRIVATE v296d6(0x1f2)

    Begin block 0x28cb6
    prev=[0x12a], succ=[]
    =================================
    0x28cd6: v28cd6(0x1c1) = CONST 
    0x28cf6: CALLPRIVATE v28cd6(0x1c1)

    Begin block 0x282b6
    prev=[0x11f], succ=[]
    =================================
    0x282d6: v282d6(0x195) = CONST 
    0x282f6: CALLPRIVATE v282d6(0x195)

    Begin block 0x278b6
    prev=[0x114], succ=[]
    =================================
    0x278d6: v278d6(0x162) = CONST 
    0x278f6: CALLPRIVATE v278d6(0x162)

    Begin block 0x26eb6
    prev=[0x108], succ=[]
    =================================
    0x26ed6: v26ed6(0x14d) = CONST 
    0x26ef6: CALLPRIVATE v26ed6(0x14d)

    Begin block 0x412b6
    prev=[0x0], succ=[]
    =================================
    0x412d6: v412d6(0xb4a0) = CONST 
    0x412f6: CALLPRIVATE v412d6(0xb4a0)

}

function 0x1026(v1026arg0, v1026arg1, v1026arg2, v1026arg3) private {
    Begin block 0x1026
    prev=[], succ=[0x1035, 0x1070]
    =================================
    0x1027: v1027(0x1) = CONST 
    0x1029: v1029(0x1) = CONST 
    0x102b: v102b(0xa0) = CONST 
    0x102d: v102d(0x10000000000000000000000000000000000000000) = SHL v102b(0xa0), v1029(0x1)
    0x102e: v102e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v102d(0x10000000000000000000000000000000000000000), v1027(0x1)
    0x1030: v1030 = AND v1026arg1, v102e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1031: v1031(0x1070) = CONST 
    0x1034: JUMPI v1031(0x1070), v1030

    Begin block 0x1035
    prev=[0x1026], succ=[0x1061, 0x106a]
    =================================
    0x1035: v1035(0x40) = CONST 
    0x1037: v1037 = MLOAD v1035(0x40)
    0x1038: v1038(0x1) = CONST 
    0x103a: v103a(0x1) = CONST 
    0x103c: v103c(0xa0) = CONST 
    0x103e: v103e(0x10000000000000000000000000000000000000000) = SHL v103c(0xa0), v103a(0x1)
    0x103f: v103f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v103e(0x10000000000000000000000000000000000000000), v1038(0x1)
    0x1041: v1041 = AND v1026arg2, v103f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1044: v1044 = ISZERO v1026arg0
    0x1045: v1045(0x8fc) = CONST 
    0x1048: v1048 = MUL v1045(0x8fc), v1044
    0x104c: v104c(0x0) = CONST 
    0x1054: v1054 = CALL v1048, v1041, v1026arg0, v1037, v104c(0x0), v1037, v104c(0x0)
    0x105a: v105a = ISZERO v1054
    0x105c: v105c = ISZERO v105a
    0x105d: v105d(0x106a) = CONST 
    0x1060: JUMPI v105d(0x106a), v105c

    Begin block 0x1061
    prev=[0x1035], succ=[]
    =================================
    0x1061: v1061 = RETURNDATASIZE 
    0x1062: v1062(0x0) = CONST 
    0x1065: RETURNDATACOPY v1062(0x0), v1062(0x0), v1061
    0x1066: v1066 = RETURNDATASIZE 
    0x1067: v1067(0x0) = CONST 
    0x1069: REVERT v1067(0x0), v1066

    Begin block 0x106a
    prev=[0x1035], succ=[0xb990]
    =================================
    0x106c: v106c(0xb990) = CONST 
    0x106f: JUMP v106c(0xb990)

    Begin block 0xb990
    prev=[0x106a], succ=[]
    =================================
    0xb994: RETURNPRIVATE v1026arg3

    Begin block 0x1070
    prev=[0x1026], succ=[0xb9b4]
    =================================
    0x1071: v1071(0xb9b4) = CONST 
    0x1074: v1074(0x1) = CONST 
    0x1076: v1076(0x1) = CONST 
    0x1078: v1078(0xa0) = CONST 
    0x107a: v107a(0x10000000000000000000000000000000000000000) = SHL v1078(0xa0), v1076(0x1)
    0x107b: v107b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v107a(0x10000000000000000000000000000000000000000), v1074(0x1)
    0x107d: v107d = AND v1026arg1, v107b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1080: v1080(0xffffffff) = CONST 
    0x1085: v1085(0x1309) = CONST 
    0x1088: v1088(0x1309) = AND v1085(0x1309), v1080(0xffffffff)
    0x1089: CALLPRIVATE v1088(0x1309), v1026arg0, v1026arg2, v107d, v1071(0xb9b4)

    Begin block 0xb9b4
    prev=[0x1070], succ=[]
    =================================
    0xb9b8: RETURNPRIVATE v1026arg3

}

function 0x108f(v108farg0, v108farg1) private {
    Begin block 0x108f
    prev=[], succ=[0x10d8, 0x10dc]
    =================================
    0x1090: v1090(0x0) = CONST 
    0x1093: v1093 = SLOAD v1090(0x0)
    0x1094: v1094(0x40) = CONST 
    0x1097: v1097 = MLOAD v1094(0x40)
    0x1098: v1098(0x178b8bf) = CONST 
    0x109d: v109d(0xe0) = CONST 
    0x109f: v109f(0x178b8bf00000000000000000000000000000000000000000000000000000000) = SHL v109d(0xe0), v1098(0x178b8bf)
    0x10a1: MSTORE v1097, v109f(0x178b8bf00000000000000000000000000000000000000000000000000000000)
    0x10a2: v10a2(0x4) = CONST 
    0x10a5: v10a5 = ADD v1097, v10a2(0x4)
    0x10a8: MSTORE v10a5, v108farg0
    0x10aa: v10aa = MLOAD v1094(0x40)
    0x10ab: v10ab(0x1) = CONST 
    0x10ad: v10ad(0x1) = CONST 
    0x10af: v10af(0xa0) = CONST 
    0x10b1: v10b1(0x10000000000000000000000000000000000000000) = SHL v10af(0xa0), v10ad(0x1)
    0x10b2: v10b2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10b1(0x10000000000000000000000000000000000000000), v10ab(0x1)
    0x10b5: v10b5 = AND v1093, v10b2(0xffffffffffffffffffffffffffffffffffffffff)
    0x10b7: v10b7(0x178b8bf) = CONST 
    0x10bd: v10bd(0x24) = CONST 
    0x10c1: v10c1 = ADD v1097, v10bd(0x24)
    0x10c3: v10c3(0x20) = CONST 
    0x10cb: v10cb = SUB v1097, v10aa
    0x10cc: v10cc = ADD v10cb, v10bd(0x24)
    0x10d0: v10d0 = EXTCODESIZE v10b5
    0x10d1: v10d1 = ISZERO v10d0
    0x10d3: v10d3 = ISZERO v10d1
    0x10d4: v10d4(0x10dc) = CONST 
    0x10d7: JUMPI v10d4(0x10dc), v10d3

    Begin block 0x10d8
    prev=[0x108f], succ=[]
    =================================
    0x10d8: v10d8(0x0) = CONST 
    0x10db: REVERT v10d8(0x0), v10d8(0x0)

    Begin block 0x10dc
    prev=[0x108f], succ=[0x10e7, 0x10f0]
    =================================
    0x10de: v10de = GAS 
    0x10df: v10df = STATICCALL v10de, v10b5, v10aa, v10cc, v10aa, v10c3(0x20)
    0x10e0: v10e0 = ISZERO v10df
    0x10e2: v10e2 = ISZERO v10e0
    0x10e3: v10e3(0x10f0) = CONST 
    0x10e6: JUMPI v10e3(0x10f0), v10e2

    Begin block 0x10e7
    prev=[0x10dc], succ=[]
    =================================
    0x10e7: v10e7 = RETURNDATASIZE 
    0x10e8: v10e8(0x0) = CONST 
    0x10eb: RETURNDATACOPY v10e8(0x0), v10e8(0x0), v10e7
    0x10ec: v10ec = RETURNDATASIZE 
    0x10ed: v10ed(0x0) = CONST 
    0x10ef: REVERT v10ed(0x0), v10ec

    Begin block 0x10f0
    prev=[0x10dc], succ=[0x1102, 0x1106]
    =================================
    0x10f5: v10f5(0x40) = CONST 
    0x10f7: v10f7 = MLOAD v10f5(0x40)
    0x10f8: v10f8 = RETURNDATASIZE 
    0x10f9: v10f9(0x20) = CONST 
    0x10fc: v10fc = LT v10f8, v10f9(0x20)
    0x10fd: v10fd = ISZERO v10fc
    0x10fe: v10fe(0x1106) = CONST 
    0x1101: JUMPI v10fe(0x1106), v10fd

    Begin block 0x1102
    prev=[0x10f0], succ=[]
    =================================
    0x1102: v1102(0x0) = CONST 
    0x1105: REVERT v1102(0x0), v1102(0x0)

    Begin block 0x1106
    prev=[0x10f0], succ=[0x114d, 0xe6b0x108f]
    =================================
    0x1108: v1108 = MLOAD v10f7
    0x1109: v1109(0x40) = CONST 
    0x110c: v110c = MLOAD v1109(0x40)
    0x110d: v110d(0x1d9dabef) = CONST 
    0x1112: v1112(0xe1) = CONST 
    0x1114: v1114(0x3b3b57de00000000000000000000000000000000000000000000000000000000) = SHL v1112(0xe1), v110d(0x1d9dabef)
    0x1116: MSTORE v110c, v1114(0x3b3b57de00000000000000000000000000000000000000000000000000000000)
    0x1117: v1117(0x4) = CONST 
    0x111a: v111a = ADD v110c, v1117(0x4)
    0x111d: MSTORE v111a, v108farg0
    0x111f: v111f = MLOAD v1109(0x40)
    0x1120: v1120(0x1) = CONST 
    0x1122: v1122(0x1) = CONST 
    0x1124: v1124(0xa0) = CONST 
    0x1126: v1126(0x10000000000000000000000000000000000000000) = SHL v1124(0xa0), v1122(0x1)
    0x1127: v1127(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1126(0x10000000000000000000000000000000000000000), v1120(0x1)
    0x112a: v112a = AND v1108, v1127(0xffffffffffffffffffffffffffffffffffffffff)
    0x112c: v112c(0x3b3b57de) = CONST 
    0x1132: v1132(0x24) = CONST 
    0x1136: v1136 = ADD v110c, v1132(0x24)
    0x1138: v1138(0x20) = CONST 
    0x1140: v1140 = SUB v110c, v111f
    0x1141: v1141 = ADD v1140, v1132(0x24)
    0x1145: v1145 = EXTCODESIZE v112a
    0x1146: v1146 = ISZERO v1145
    0x1148: v1148 = ISZERO v1146
    0x1149: v1149(0xe6b) = CONST 
    0x114c: JUMPI v1149(0xe6b), v1148

    Begin block 0x114d
    prev=[0x1106], succ=[]
    =================================
    0x114d: v114d(0x0) = CONST 
    0x1150: REVERT v114d(0x0), v114d(0x0)

    Begin block 0xe6b0x108f
    prev=[0x1106], succ=[0xe7f0x108f, 0xe760x108f]
    =================================
    0xe6d0x108f: v108fe6d = GAS 
    0xe6e0x108f: v108fe6e = STATICCALL v108fe6d, v112a, v111f, v1141, v111f, v1138(0x20)
    0xe6f0x108f: v108fe6f = ISZERO v108fe6e
    0xe710x108f: v108fe71 = ISZERO v108fe6f
    0xe720x108f: v108fe72(0xe7f) = CONST 
    0xe750x108f: JUMPI v108fe72(0xe7f), v108fe71

    Begin block 0xe7f0x108f
    prev=[0xe6b0x108f], succ=[0xe950x108f, 0xe910x108f]
    =================================
    0xe840x108f: v108fe84(0x40) = CONST 
    0xe860x108f: v108fe86 = MLOAD v108fe84(0x40)
    0xe870x108f: v108fe87 = RETURNDATASIZE 
    0xe880x108f: v108fe88(0x20) = CONST 
    0xe8b0x108f: v108fe8b = LT v108fe87, v108fe88(0x20)
    0xe8c0x108f: v108fe8c = ISZERO v108fe8b
    0xe8d0x108f: v108fe8d(0xe95) = CONST 
    0xe900x108f: JUMPI v108fe8d(0xe95), v108fe8c

    Begin block 0xe950x108f
    prev=[0xe7f0x108f], succ=[]
    =================================
    0xe970x108f: v108fe97 = MLOAD v108fe86
    0xe9c0x108f: RETURNPRIVATE v108farg1, v108fe97

    Begin block 0xe910x108f
    prev=[0xe7f0x108f], succ=[]
    =================================
    0xe910x108f: v108fe91(0x0) = CONST 
    0xe940x108f: REVERT v108fe91(0x0), v108fe91(0x0)

    Begin block 0xe760x108f
    prev=[0xe6b0x108f], succ=[]
    =================================
    0xe760x108f: v108fe76 = RETURNDATASIZE 
    0xe770x108f: v108fe77(0x0) = CONST 
    0xe7a0x108f: RETURNDATACOPY v108fe77(0x0), v108fe77(0x0), v108fe76
    0xe7b0x108f: v108fe7b = RETURNDATASIZE 
    0xe7c0x108f: v108fe7c(0x0) = CONST 
    0xe7e0x108f: REVERT v108fe7c(0x0), v108fe7b

}

function 0x1151(v1151arg0, v1151arg1, v1151arg2) private {
    Begin block 0x1151
    prev=[], succ=[0x135b]
    =================================
    0x1152: v1152(0x1163) = CONST 
    0x1156: v1156(0x1) = CONST 
    0x1158: v1158(0x1) = CONST 
    0x115a: v115a(0xa0) = CONST 
    0x115c: v115c(0x10000000000000000000000000000000000000000) = SHL v115a(0xa0), v1158(0x1)
    0x115d: v115d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v115c(0x10000000000000000000000000000000000000000), v1156(0x1)
    0x115e: v115e = AND v115d(0xffffffffffffffffffffffffffffffffffffffff), v1151arg1
    0x115f: v115f(0x135b) = CONST 
    0x1162: JUMP v115f(0x135b)

    Begin block 0x135b
    prev=[0x1151], succ=[0x1163]
    =================================
    0x135c: v135c = EXTCODESIZE v115e
    0x135d: v135d = ISZERO v135c
    0x135e: v135e = ISZERO v135d
    0x1360: JUMP v1152(0x1163)

    Begin block 0x1163
    prev=[0x135b], succ=[0x1168, 0x11b4]
    =================================
    0x1164: v1164(0x11b4) = CONST 
    0x1167: JUMPI v1164(0x11b4), v135e

    Begin block 0x1168
    prev=[0x1163], succ=[]
    =================================
    0x1168: v1168(0x40) = CONST 
    0x116b: v116b = MLOAD v1168(0x40)
    0x116c: v116c(0x461bcd) = CONST 
    0x1170: v1170(0xe5) = CONST 
    0x1172: v1172(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v1170(0xe5), v116c(0x461bcd)
    0x1174: MSTORE v116b, v1172(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1175: v1175(0x20) = CONST 
    0x1177: v1177(0x4) = CONST 
    0x117a: v117a = ADD v116b, v1177(0x4)
    0x117b: MSTORE v117a, v1175(0x20)
    0x117c: v117c(0x1f) = CONST 
    0x117e: v117e(0x24) = CONST 
    0x1181: v1181 = ADD v116b, v117e(0x24)
    0x1182: MSTORE v1181, v117c(0x1f)
    0x1183: v1183(0x5361666545524332303a2063616c6c20746f206e6f6e2d636f6e747261637400) = CONST 
    0x11a4: v11a4(0x44) = CONST 
    0x11a7: v11a7 = ADD v116b, v11a4(0x44)
    0x11a8: MSTORE v11a7, v1183(0x5361666545524332303a2063616c6c20746f206e6f6e2d636f6e747261637400)
    0x11aa: v11aa = MLOAD v1168(0x40)
    0x11ae: v11ae = SUB v116b, v11aa
    0x11af: v11af(0x64) = CONST 
    0x11b1: v11b1 = ADD v11af(0x64), v11ae
    0x11b3: REVERT v11aa, v11b1

    Begin block 0x11b4
    prev=[0x1163], succ=[0x11d3]
    =================================
    0x11b5: v11b5(0x0) = CONST 
    0x11b7: v11b7(0x60) = CONST 
    0x11ba: v11ba(0x1) = CONST 
    0x11bc: v11bc(0x1) = CONST 
    0x11be: v11be(0xa0) = CONST 
    0x11c0: v11c0(0x10000000000000000000000000000000000000000) = SHL v11be(0xa0), v11bc(0x1)
    0x11c1: v11c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11c0(0x10000000000000000000000000000000000000000), v11ba(0x1)
    0x11c2: v11c2 = AND v11c1(0xffffffffffffffffffffffffffffffffffffffff), v1151arg1
    0x11c4: v11c4(0x40) = CONST 
    0x11c6: v11c6 = MLOAD v11c4(0x40)
    0x11ca: v11ca = MLOAD v1151arg0
    0x11cc: v11cc(0x20) = CONST 
    0x11ce: v11ce = ADD v11cc(0x20), v1151arg0
    0x5020: v5020(0x11d3) = CONST 
    0x5040: JUMP v5020(0x11d3)

    Begin block 0x11d3
    prev=[0x11b4, 0x11dc], succ=[0x11dc, 0x11f2]
    =================================
    0x11d3_0x2: v11d3_2 = PHI v11ca, v11e5
    0x11d4: v11d4(0x20) = CONST 
    0x11d7: v11d7 = LT v11d3_2, v11d4(0x20)
    0x11d8: v11d8(0x11f2) = CONST 
    0x11db: JUMPI v11d8(0x11f2), v11d7

    Begin block 0x11dc
    prev=[0x11d3], succ=[0x11d3]
    =================================
    0x11dc_0x0: v11dc_0 = PHI v11ce, v11ed
    0x11dc_0x1: v11dc_1 = PHI v11c6, v11eb
    0x11dc_0x2: v11dc_2 = PHI v11ca, v11e5
    0x11dd: v11dd = MLOAD v11dc_0
    0x11df: MSTORE v11dc_1, v11dd
    0x11e0: v11e0(0x1f) = CONST 
    0x11e2: v11e2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v11e0(0x1f)
    0x11e5: v11e5 = ADD v11dc_2, v11e2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x11e7: v11e7(0x20) = CONST 
    0x11eb: v11eb = ADD v11e7(0x20), v11dc_1
    0x11ed: v11ed = ADD v11e7(0x20), v11dc_0
    0x11ee: v11ee(0x11d3) = CONST 
    0x11f1: JUMP v11ee(0x11d3)

    Begin block 0x11f2
    prev=[0x11d3], succ=[0x1233, 0x1254]
    =================================
    0x11f2_0x0: v11f2_0 = PHI v11ce, v11ed
    0x11f2_0x1: v11f2_1 = PHI v11c6, v11eb
    0x11f2_0x2: v11f2_2 = PHI v11ca, v11e5
    0x11f3: v11f3(0x1) = CONST 
    0x11f6: v11f6(0x20) = CONST 
    0x11f8: v11f8 = SUB v11f6(0x20), v11f2_2
    0x11f9: v11f9(0x100) = CONST 
    0x11fc: v11fc = EXP v11f9(0x100), v11f8
    0x11fd: v11fd = SUB v11fc, v11f3(0x1)
    0x11ff: v11ff = NOT v11fd
    0x1201: v1201 = MLOAD v11f2_0
    0x1202: v1202 = AND v1201, v11ff
    0x1205: v1205 = MLOAD v11f2_1
    0x1206: v1206 = AND v1205, v11fd
    0x1209: v1209 = OR v1202, v1206
    0x120b: MSTORE v11f2_1, v1209
    0x1214: v1214 = ADD v11ca, v11c6
    0x1218: v1218(0x0) = CONST 
    0x121a: v121a(0x40) = CONST 
    0x121c: v121c = MLOAD v121a(0x40)
    0x121f: v121f = SUB v1214, v121c
    0x1221: v1221(0x0) = CONST 
    0x1224: v1224 = GAS 
    0x1225: v1225 = CALL v1224, v11c2, v1221(0x0), v121c, v121f, v121c, v1218(0x0)
    0x1229: v1229 = RETURNDATASIZE 
    0x122b: v122b(0x0) = CONST 
    0x122e: v122e = EQ v1229, v122b(0x0)
    0x122f: v122f(0x1254) = CONST 
    0x1232: JUMPI v122f(0x1254), v122e

    Begin block 0x1233
    prev=[0x11f2], succ=[0x1259]
    =================================
    0x1233: v1233(0x40) = CONST 
    0x1235: v1235 = MLOAD v1233(0x40)
    0x1238: v1238(0x1f) = CONST 
    0x123a: v123a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v1238(0x1f)
    0x123b: v123b(0x3f) = CONST 
    0x123d: v123d = RETURNDATASIZE 
    0x123e: v123e = ADD v123d, v123b(0x3f)
    0x123f: v123f = AND v123e, v123a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x1241: v1241 = ADD v1235, v123f
    0x1242: v1242(0x40) = CONST 
    0x1244: MSTORE v1242(0x40), v1241
    0x1245: v1245 = RETURNDATASIZE 
    0x1247: MSTORE v1235, v1245
    0x1248: v1248 = RETURNDATASIZE 
    0x1249: v1249(0x0) = CONST 
    0x124b: v124b(0x20) = CONST 
    0x124e: v124e = ADD v1235, v124b(0x20)
    0x124f: RETURNDATACOPY v124e, v1249(0x0), v1248
    0x1250: v1250(0x1259) = CONST 
    0x1253: JUMP v1250(0x1259)

    Begin block 0x1259
    prev=[0x1233, 0x1254], succ=[0x1264, 0x12b0]
    =================================
    0x1260: v1260(0x12b0) = CONST 
    0x1263: JUMPI v1260(0x12b0), v1225

    Begin block 0x1264
    prev=[0x1259], succ=[]
    =================================
    0x1264: v1264(0x40) = CONST 
    0x1267: v1267 = MLOAD v1264(0x40)
    0x1268: v1268(0x461bcd) = CONST 
    0x126c: v126c(0xe5) = CONST 
    0x126e: v126e(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v126c(0xe5), v1268(0x461bcd)
    0x1270: MSTORE v1267, v126e(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1271: v1271(0x20) = CONST 
    0x1273: v1273(0x4) = CONST 
    0x1276: v1276 = ADD v1267, v1273(0x4)
    0x1279: MSTORE v1276, v1271(0x20)
    0x127a: v127a(0x24) = CONST 
    0x127d: v127d = ADD v1267, v127a(0x24)
    0x127e: MSTORE v127d, v1271(0x20)
    0x127f: v127f(0x5361666545524332303a206c6f772d6c6576656c2063616c6c206661696c6564) = CONST 
    0x12a0: v12a0(0x44) = CONST 
    0x12a3: v12a3 = ADD v1267, v12a0(0x44)
    0x12a4: MSTORE v12a3, v127f(0x5361666545524332303a206c6f772d6c6576656c2063616c6c206661696c6564)
    0x12a6: v12a6 = MLOAD v1264(0x40)
    0x12aa: v12aa = SUB v1267, v12a6
    0x12ab: v12ab(0x64) = CONST 
    0x12ad: v12ad = ADD v12ab(0x64), v12aa
    0x12af: REVERT v12a6, v12ad

    Begin block 0x12b0
    prev=[0x1259], succ=[0x12b8, 0xb9d8]
    =================================
    0x12b0_0x0: v12b0_0 = PHI v1235, v1255(0x60)
    0x12b2: v12b2 = MLOAD v12b0_0
    0x12b3: v12b3 = ISZERO v12b2
    0x12b4: v12b4(0xb9d8) = CONST 
    0x12b7: JUMPI v12b4(0xb9d8), v12b3

    Begin block 0x12b8
    prev=[0x12b0], succ=[0x12c8, 0x12cc]
    =================================
    0x12b8_0x0: v12b8_0 = PHI v1235, v1255(0x60)
    0x12ba: v12ba(0x20) = CONST 
    0x12bc: v12bc = ADD v12ba(0x20), v12b8_0
    0x12be: v12be = MLOAD v12b8_0
    0x12bf: v12bf(0x20) = CONST 
    0x12c2: v12c2 = LT v12be, v12bf(0x20)
    0x12c3: v12c3 = ISZERO v12c2
    0x12c4: v12c4(0x12cc) = CONST 
    0x12c7: JUMPI v12c4(0x12cc), v12c3

    Begin block 0x12c8
    prev=[0x12b8], succ=[]
    =================================
    0x12c8: v12c8(0x0) = CONST 
    0x12cb: REVERT v12c8(0x0), v12c8(0x0)

    Begin block 0x12cc
    prev=[0x12b8], succ=[0x12d3, 0xb9fd]
    =================================
    0x12ce: v12ce = MLOAD v12bc
    0x12cf: v12cf(0xb9fd) = CONST 
    0x12d2: JUMPI v12cf(0xb9fd), v12ce

    Begin block 0x12d3
    prev=[0x12cc], succ=[]
    =================================
    0x12d3: v12d3(0x40) = CONST 
    0x12d5: v12d5 = MLOAD v12d3(0x40)
    0x12d6: v12d6(0x461bcd) = CONST 
    0x12da: v12da(0xe5) = CONST 
    0x12dc: v12dc(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v12da(0xe5), v12d6(0x461bcd)
    0x12de: MSTORE v12d5, v12dc(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x12df: v12df(0x4) = CONST 
    0x12e1: v12e1 = ADD v12df(0x4), v12d5
    0x12e4: v12e4(0x20) = CONST 
    0x12e6: v12e6 = ADD v12e4(0x20), v12e1
    0x12e9: v12e9 = SUB v12e6, v12e1
    0x12eb: MSTORE v12e1, v12e9
    0x12ec: v12ec(0x2a) = CONST 
    0x12ef: MSTORE v12e6, v12ec(0x2a)
    0x12f0: v12f0(0x20) = CONST 
    0x12f2: v12f2 = ADD v12f0(0x20), v12e6
    0x12f4: v12f4(0x13a3) = CONST 
    0x12f7: v12f7(0x2a) = CONST 
    0x12fa: CODECOPY v12f2, v12f4(0x13a3), v12f7(0x2a)
    0x12fb: v12fb(0x40) = CONST 
    0x12fd: v12fd = ADD v12fb(0x40), v12f2
    0x1301: v1301(0x40) = CONST 
    0x1303: v1303 = MLOAD v1301(0x40)
    0x1306: v1306 = SUB v12fd, v1303
    0x1308: REVERT v1303, v1306

    Begin block 0xb9fd
    prev=[0x12cc], succ=[]
    =================================
    0xba02: RETURNPRIVATE v1151arg2

    Begin block 0xb9d8
    prev=[0x12b0], succ=[]
    =================================
    0xb9dd: RETURNPRIVATE v1151arg2

    Begin block 0x1254
    prev=[0x11f2], succ=[0x1259]
    =================================
    0x1255: v1255(0x60) = CONST 
    0x5a20: v5a20(0x1259) = CONST 
    0x5a40: JUMP v5a20(0x1259)

}

function 0x1309(v1309arg0, v1309arg1, v1309arg2, v1309arg3) private {
    Begin block 0x1309
    prev=[], succ=[0xba22]
    =================================
    0x130a: v130a(0x40) = CONST 
    0x130d: v130d = MLOAD v130a(0x40)
    0x130e: v130e(0x1) = CONST 
    0x1310: v1310(0x1) = CONST 
    0x1312: v1312(0xa0) = CONST 
    0x1314: v1314(0x10000000000000000000000000000000000000000) = SHL v1312(0xa0), v1310(0x1)
    0x1315: v1315(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1314(0x10000000000000000000000000000000000000000), v130e(0x1)
    0x1317: v1317 = AND v1309arg1, v1315(0xffffffffffffffffffffffffffffffffffffffff)
    0x1318: v1318(0x24) = CONST 
    0x131b: v131b = ADD v130d, v1318(0x24)
    0x131c: MSTORE v131b, v1317
    0x131d: v131d(0x44) = CONST 
    0x1321: v1321 = ADD v130d, v131d(0x44)
    0x1324: MSTORE v1321, v1309arg0
    0x1326: v1326 = MLOAD v130a(0x40)
    0x1329: v1329 = SUB v130d, v1326
    0x132c: v132c = ADD v131d(0x44), v1329
    0x132e: MSTORE v1326, v132c
    0x132f: v132f(0x64) = CONST 
    0x1333: v1333 = ADD v130d, v132f(0x64)
    0x1336: MSTORE v130a(0x40), v1333
    0x1337: v1337(0x20) = CONST 
    0x133a: v133a = ADD v1326, v1337(0x20)
    0x133c: v133c = MLOAD v133a
    0x133d: v133d(0x1) = CONST 
    0x133f: v133f(0x1) = CONST 
    0x1341: v1341(0xe0) = CONST 
    0x1343: v1343(0x100000000000000000000000000000000000000000000000000000000) = SHL v1341(0xe0), v133f(0x1)
    0x1344: v1344(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v1343(0x100000000000000000000000000000000000000000000000000000000), v133d(0x1)
    0x1345: v1345 = AND v1344(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v133c
    0x1346: v1346(0xa9059cbb) = CONST 
    0x134b: v134b(0xe0) = CONST 
    0x134d: v134d(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = SHL v134b(0xe0), v1346(0xa9059cbb)
    0x134e: v134e = OR v134d(0xa9059cbb00000000000000000000000000000000000000000000000000000000), v1345
    0x1350: MSTORE v133a, v134e
    0x1351: v1351(0xba22) = CONST 
    0x1357: v1357(0x1151) = CONST 
    0x135a: CALLPRIVATE v1357(0x1151), v1326, v1309arg2, v1351(0xba22)

    Begin block 0xba22
    prev=[0x1309], succ=[]
    =================================
    0xba26: RETURNPRIVATE v1309arg3

}

function lockTKNContractAddress()() public {
    Begin block 0x14d
    prev=[], succ=[0x155, 0x159]
    =================================
    0x14e: v14e = CALLVALUE 
    0x150: v150 = ISZERO v14e
    0x151: v151(0x159) = CONST 
    0x154: JUMPI v151(0x159), v150

    Begin block 0x155
    prev=[0x14d], succ=[]
    =================================
    0x155: v155(0x0) = CONST 
    0x158: REVERT v155(0x0), v155(0x0)

    Begin block 0x159
    prev=[0x14d], succ=[0x459]
    =================================
    0x15b: v15b(0xb524) = CONST 
    0x15e: v15e(0x459) = CONST 
    0x161: JUMP v15e(0x459)

    Begin block 0x459
    prev=[0x159], succ=[0x462]
    =================================
    0x45a: v45a(0x462) = CONST 
    0x45d: v45d = CALLER 
    0x45e: v45e(0xe09) = CONST 
    0x461: v461_0 = CALLPRIVATE v45e(0xe09), v45d, v45a(0x462)

    Begin block 0x462
    prev=[0x459], succ=[0x467, 0x4a1]
    =================================
    0x463: v463(0x4a1) = CONST 
    0x466: JUMPI v463(0x4a1), v461_0

    Begin block 0x467
    prev=[0x462], succ=[]
    =================================
    0x467: v467(0x40) = CONST 
    0x46a: v46a = MLOAD v467(0x40)
    0x46b: v46b(0x461bcd) = CONST 
    0x46f: v46f(0xe5) = CONST 
    0x471: v471(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v46f(0xe5), v46b(0x461bcd)
    0x473: MSTORE v46a, v471(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x474: v474(0x20) = CONST 
    0x476: v476(0x4) = CONST 
    0x479: v479 = ADD v46a, v476(0x4)
    0x47a: MSTORE v479, v474(0x20)
    0x47b: v47b(0x16) = CONST 
    0x47d: v47d(0x24) = CONST 
    0x480: v480 = ADD v46a, v47d(0x24)
    0x481: MSTORE v480, v47b(0x16)
    0x482: v482(0x0) = CONST 
    0x485: v485 = MLOAD v482(0x0)
    0x486: v486(0x20) = CONST 
    0x488: v488(0x1362) = CONST 
    0x490: MSTORE v482(0x0), v485
    0x491: v491(0x44) = CONST 
    0x494: v494 = ADD v46a, v491(0x44)
    0x495: MSTORE v494, v368d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000)
    0x497: v497 = MLOAD v467(0x40)
    0x49b: v49b = SUB v46a, v497
    0x49c: v49c(0x64) = CONST 
    0x49e: v49e = ADD v49c(0x64), v49b
    0x4a0: REVERT v497, v49e
    0x368d6: v368d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000) = CONST 

    Begin block 0x4a1
    prev=[0x462], succ=[0xb524]
    =================================
    0x4a2: v4a2(0x6) = CONST 
    0x4a5: v4a5 = SLOAD v4a2(0x6)
    0x4a6: v4a6(0xff) = CONST 
    0x4a8: v4a8(0xb8) = CONST 
    0x4aa: v4aa(0xff0000000000000000000000000000000000000000000000) = SHL v4a8(0xb8), v4a6(0xff)
    0x4ab: v4ab(0xffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffffffff) = NOT v4aa(0xff0000000000000000000000000000000000000000000000)
    0x4ac: v4ac = AND v4ab(0xffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffffffff), v4a5
    0x4ad: v4ad(0x1) = CONST 
    0x4af: v4af(0xb8) = CONST 
    0x4b1: v4b1(0x10000000000000000000000000000000000000000000000) = SHL v4af(0xb8), v4ad(0x1)
    0x4b2: v4b2 = OR v4b1(0x10000000000000000000000000000000000000000000000), v4ac
    0x4b4: SSTORE v4a2(0x6), v4b2
    0x4b5: JUMP v15b(0xb524)

    Begin block 0xb524
    prev=[0x4a1], succ=[]
    =================================
    0xb525: STOP 

}

function updateTKNContractAddress(address)() public {
    Begin block 0x162
    prev=[], succ=[0x16a, 0x16e]
    =================================
    0x163: v163 = CALLVALUE 
    0x165: v165 = ISZERO v163
    0x166: v166(0x16e) = CONST 
    0x169: JUMPI v166(0x16e), v165

    Begin block 0x16a
    prev=[0x162], succ=[]
    =================================
    0x16a: v16a(0x0) = CONST 
    0x16d: REVERT v16a(0x0), v16a(0x0)

    Begin block 0x16e
    prev=[0x162], succ=[0x181, 0x185]
    =================================
    0x170: v170(0xb545) = CONST 
    0x173: v173(0x4) = CONST 
    0x176: v176 = CALLDATASIZE 
    0x177: v177 = SUB v176, v173(0x4)
    0x178: v178(0x20) = CONST 
    0x17b: v17b = LT v177, v178(0x20)
    0x17c: v17c = ISZERO v17b
    0x17d: v17d(0x185) = CONST 
    0x180: JUMPI v17d(0x185), v17c

    Begin block 0x181
    prev=[0x16e], succ=[]
    =================================
    0x181: v181(0x0) = CONST 
    0x184: REVERT v181(0x0), v181(0x0)

    Begin block 0x185
    prev=[0x16e], succ=[0x4b6]
    =================================
    0x187: v187 = CALLDATALOAD v173(0x4)
    0x188: v188(0x1) = CONST 
    0x18a: v18a(0x1) = CONST 
    0x18c: v18c(0xa0) = CONST 
    0x18e: v18e(0x10000000000000000000000000000000000000000) = SHL v18c(0xa0), v18a(0x1)
    0x18f: v18f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18e(0x10000000000000000000000000000000000000000), v188(0x1)
    0x190: v190 = AND v18f(0xffffffffffffffffffffffffffffffffffffffff), v187
    0x191: v191(0x4b6) = CONST 
    0x194: JUMP v191(0x4b6)

    Begin block 0x4b6
    prev=[0x185], succ=[0x4bf]
    =================================
    0x4b7: v4b7(0x4bf) = CONST 
    0x4ba: v4ba = CALLER 
    0x4bb: v4bb(0xe09) = CONST 
    0x4be: v4be_0 = CALLPRIVATE v4bb(0xe09), v4ba, v4b7(0x4bf)

    Begin block 0x4bf
    prev=[0x4b6], succ=[0x4c4, 0x4fe]
    =================================
    0x4c0: v4c0(0x4fe) = CONST 
    0x4c3: JUMPI v4c0(0x4fe), v4be_0

    Begin block 0x4c4
    prev=[0x4bf], succ=[]
    =================================
    0x4c4: v4c4(0x40) = CONST 
    0x4c7: v4c7 = MLOAD v4c4(0x40)
    0x4c8: v4c8(0x461bcd) = CONST 
    0x4cc: v4cc(0xe5) = CONST 
    0x4ce: v4ce(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v4cc(0xe5), v4c8(0x461bcd)
    0x4d0: MSTORE v4c7, v4ce(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x4d1: v4d1(0x20) = CONST 
    0x4d3: v4d3(0x4) = CONST 
    0x4d6: v4d6 = ADD v4c7, v4d3(0x4)
    0x4d7: MSTORE v4d6, v4d1(0x20)
    0x4d8: v4d8(0x16) = CONST 
    0x4da: v4da(0x24) = CONST 
    0x4dd: v4dd = ADD v4c7, v4da(0x24)
    0x4de: MSTORE v4dd, v4d8(0x16)
    0x4df: v4df(0x0) = CONST 
    0x4e2: v4e2 = MLOAD v4df(0x0)
    0x4e3: v4e3(0x20) = CONST 
    0x4e5: v4e5(0x1362) = CONST 
    0x4ed: MSTORE v4df(0x0), v4e2
    0x4ee: v4ee(0x44) = CONST 
    0x4f1: v4f1 = ADD v4c7, v4ee(0x44)
    0x4f2: MSTORE v4f1, v37cd6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000)
    0x4f4: v4f4 = MLOAD v4c4(0x40)
    0x4f8: v4f8 = SUB v4c7, v4f4
    0x4f9: v4f9(0x64) = CONST 
    0x4fb: v4fb = ADD v4f9(0x64), v4f8
    0x4fd: REVERT v4f4, v4fb
    0x37cd6: v37cd6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000) = CONST 

    Begin block 0x4fe
    prev=[0x4bf], succ=[0x506]
    =================================
    0x4ff: v4ff(0x506) = CONST 
    0x502: v502(0xa6f) = CONST 
    0x505: v505_0 = CALLPRIVATE v502(0xa6f), v4ff(0x506)

    Begin block 0x506
    prev=[0x4fe], succ=[0x50c, 0x548]
    =================================
    0x507: v507 = ISZERO v505_0
    0x508: v508(0x548) = CONST 
    0x50b: JUMPI v508(0x548), v507

    Begin block 0x50c
    prev=[0x506], succ=[]
    =================================
    0x50c: v50c(0x40) = CONST 
    0x50f: v50f = MLOAD v50c(0x40)
    0x510: v510(0x461bcd) = CONST 
    0x514: v514(0xe5) = CONST 
    0x516: v516(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v514(0xe5), v510(0x461bcd)
    0x518: MSTORE v50f, v516(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x519: v519(0x20) = CONST 
    0x51b: v51b(0x4) = CONST 
    0x51e: v51e = ADD v50f, v51b(0x4)
    0x51f: MSTORE v51e, v519(0x20)
    0x520: v520(0xd) = CONST 
    0x522: v522(0x24) = CONST 
    0x525: v525 = ADD v50f, v522(0x24)
    0x526: MSTORE v525, v520(0xd)
    0x527: v527(0x1512d3881a5cc81b1bd8dad959) = CONST 
    0x535: v535(0x9a) = CONST 
    0x537: v537(0x544b4e206973206c6f636b656400000000000000000000000000000000000000) = SHL v535(0x9a), v527(0x1512d3881a5cc81b1bd8dad959)
    0x538: v538(0x44) = CONST 
    0x53b: v53b = ADD v50f, v538(0x44)
    0x53c: MSTORE v53b, v537(0x544b4e206973206c6f636b656400000000000000000000000000000000000000)
    0x53e: v53e = MLOAD v50c(0x40)
    0x542: v542 = SUB v50f, v53e
    0x543: v543(0x64) = CONST 
    0x545: v545 = ADD v543(0x64), v542
    0x547: REVERT v53e, v545

    Begin block 0x548
    prev=[0x506], succ=[0xb545]
    =================================
    0x549: v549(0x3) = CONST 
    0x54c: v54c = SLOAD v549(0x3)
    0x54d: v54d(0x1) = CONST 
    0x54f: v54f(0x1) = CONST 
    0x551: v551(0xa0) = CONST 
    0x553: v553(0x10000000000000000000000000000000000000000) = SHL v551(0xa0), v54f(0x1)
    0x554: v554(0xffffffffffffffffffffffffffffffffffffffff) = SUB v553(0x10000000000000000000000000000000000000000), v54d(0x1)
    0x556: v556 = AND v190, v554(0xffffffffffffffffffffffffffffffffffffffff)
    0x557: v557(0x1) = CONST 
    0x559: v559(0x1) = CONST 
    0x55b: v55b(0xa0) = CONST 
    0x55d: v55d(0x10000000000000000000000000000000000000000) = SHL v55b(0xa0), v559(0x1)
    0x55e: v55e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55d(0x10000000000000000000000000000000000000000), v557(0x1)
    0x55f: v55f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v55e(0xffffffffffffffffffffffffffffffffffffffff)
    0x562: v562 = AND v54c, v55f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x564: v564 = OR v556, v562
    0x567: SSTORE v549(0x3), v564
    0x568: v568(0x40) = CONST 
    0x56b: v56b = MLOAD v568(0x40)
    0x56e: MSTORE v56b, v556
    0x56f: v56f = MLOAD v568(0x40)
    0x570: v570(0x2aeed92123e61fe64748a447c2ba122c4bfc0201d1ed5149e9ce9ede5adda545) = CONST 
    0x594: v594 = SUB v56b, v56f
    0x595: v595(0x20) = CONST 
    0x597: v597 = ADD v595(0x20), v594
    0x599: LOG1 v56f, v597, v570(0x2aeed92123e61fe64748a447c2ba122c4bfc0201d1ed5149e9ce9ede5adda545)
    0x59b: JUMP v170(0xb545)

    Begin block 0xb545
    prev=[0x548], succ=[]
    =================================
    0xb546: STOP 

}

function load(address,uint256)() public {
    Begin block 0x195
    prev=[], succ=[0x1a7, 0x1ab]
    =================================
    0x196: v196(0xb566) = CONST 
    0x199: v199(0x4) = CONST 
    0x19c: v19c = CALLDATASIZE 
    0x19d: v19d = SUB v19c, v199(0x4)
    0x19e: v19e(0x40) = CONST 
    0x1a1: v1a1 = LT v19d, v19e(0x40)
    0x1a2: v1a2 = ISZERO v1a1
    0x1a3: v1a3(0x1ab) = CONST 
    0x1a6: JUMPI v1a3(0x1ab), v1a2

    Begin block 0x1a7
    prev=[0x195], succ=[]
    =================================
    0x1a7: v1a7(0x0) = CONST 
    0x1aa: REVERT v1a7(0x0), v1a7(0x0)

    Begin block 0x1ab
    prev=[0x195], succ=[0x59c]
    =================================
    0x1ad: v1ad(0x1) = CONST 
    0x1af: v1af(0x1) = CONST 
    0x1b1: v1b1(0xa0) = CONST 
    0x1b3: v1b3(0x10000000000000000000000000000000000000000) = SHL v1b1(0xa0), v1af(0x1)
    0x1b4: v1b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b3(0x10000000000000000000000000000000000000000), v1ad(0x1)
    0x1b6: v1b6 = CALLDATALOAD v199(0x4)
    0x1b7: v1b7 = AND v1b6, v1b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b9: v1b9(0x20) = CONST 
    0x1bb: v1bb = ADD v1b9(0x20), v199(0x4)
    0x1bc: v1bc = CALLDATALOAD v1bb
    0x1bd: v1bd(0x59c) = CONST 
    0x1c0: JUMP v1bd(0x59c)

    Begin block 0x59c
    prev=[0x1ab], succ=[0x5b5, 0x5db]
    =================================
    0x59d: v59d(0x3) = CONST 
    0x59f: v59f = SLOAD v59d(0x3)
    0x5a2: v5a2(0x1) = CONST 
    0x5a4: v5a4(0x1) = CONST 
    0x5a6: v5a6(0xa0) = CONST 
    0x5a8: v5a8(0x10000000000000000000000000000000000000000) = SHL v5a6(0xa0), v5a4(0x1)
    0x5a9: v5a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5a8(0x10000000000000000000000000000000000000000), v5a2(0x1)
    0x5ac: v5ac = AND v5a9(0xffffffffffffffffffffffffffffffffffffffff), v1b7
    0x5ae: v5ae = AND v59f, v5a9(0xffffffffffffffffffffffffffffffffffffffff)
    0x5af: v5af = EQ v5ae, v5ac
    0x5b0: v5b0 = ISZERO v5af
    0x5b1: v5b1(0x5db) = CONST 
    0x5b4: JUMPI v5b1(0x5db), v5b0

    Begin block 0x5b5
    prev=[0x59c], succ=[0x5d6]
    =================================
    0x5b5: v5b5(0x4) = CONST 
    0x5b7: v5b7 = SLOAD v5b5(0x4)
    0x5b8: v5b8(0x5d6) = CONST 
    0x5bc: v5bc(0x1) = CONST 
    0x5be: v5be(0x1) = CONST 
    0x5c0: v5c0(0xa0) = CONST 
    0x5c2: v5c2(0x10000000000000000000000000000000000000000) = SHL v5c0(0xa0), v5be(0x1)
    0x5c3: v5c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c2(0x10000000000000000000000000000000000000000), v5bc(0x1)
    0x5c6: v5c6 = AND v5c3(0xffffffffffffffffffffffffffffffffffffffff), v1b7
    0x5c8: v5c8 = CALLER 
    0x5ca: v5ca = AND v5c3(0xffffffffffffffffffffffffffffffffffffffff), v5b7
    0x5cc: v5cc(0xffffffff) = CONST 
    0x5d1: v5d1(0xe9d) = CONST 
    0x5d4: v5d4(0xe9d) = AND v5d1(0xe9d), v5cc(0xffffffff)
    0x5d5: CALLPRIVATE v5d4(0xe9d), v1bc, v5ca, v5c8, v5c6, v5b8(0x5d6)

    Begin block 0x5d6
    prev=[0x5b5], succ=[0x794]
    =================================
    0x5d7: v5d7(0x794) = CONST 
    0x5da: JUMP v5d7(0x794)

    Begin block 0x794
    prev=[0x5d6, 0x73f], succ=[0xb566]
    =================================
    0x794_0x0: v794_0 = PHI v1bc, vfc1
    0x795: v795(0x4) = CONST 
    0x797: v797 = SLOAD v795(0x4)
    0x798: v798(0x40) = CONST 
    0x79b: v79b = MLOAD v798(0x40)
    0x79c: v79c = CALLER 
    0x79e: MSTORE v79b, v79c
    0x79f: v79f(0x1) = CONST 
    0x7a1: v7a1(0x1) = CONST 
    0x7a3: v7a3(0xa0) = CONST 
    0x7a5: v7a5(0x10000000000000000000000000000000000000000) = SHL v7a3(0xa0), v7a1(0x1)
    0x7a6: v7a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7a5(0x10000000000000000000000000000000000000000), v79f(0x1)
    0x7a9: v7a9 = AND v7a6(0xffffffffffffffffffffffffffffffffffffffff), v797
    0x7aa: v7aa(0x20) = CONST 
    0x7ad: v7ad = ADD v79b, v7aa(0x20)
    0x7ae: MSTORE v7ad, v7a9
    0x7b1: v7b1 = AND v1b7, v7a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b4: v7b4 = ADD v798(0x40), v79b
    0x7b5: MSTORE v7b4, v7b1
    0x7b6: v7b6(0x60) = CONST 
    0x7b9: v7b9 = ADD v79b, v7b6(0x60)
    0x7bc: MSTORE v7b9, v794_0
    0x7bd: v7bd = MLOAD v798(0x40)
    0x7be: v7be(0xc8a7b0bd71097b47b2cad75e4e939d2aeb7fae88110e68f93b83fed08e9d3c38) = CONST 
    0x7e2: v7e2 = SUB v79b, v7bd
    0x7e3: v7e3(0x80) = CONST 
    0x7e5: v7e5 = ADD v7e3(0x80), v7e2
    0x7e7: LOG1 v7bd, v7e5, v7be(0xc8a7b0bd71097b47b2cad75e4e939d2aeb7fae88110e68f93b83fed08e9d3c38)
    0x7eb: JUMP v196(0xb566)

    Begin block 0xb566
    prev=[0x794], succ=[]
    =================================
    0xb567: STOP 

    Begin block 0x5db
    prev=[0x59c], succ=[0x5fa]
    =================================
    0x5dc: v5dc(0x606) = CONST 
    0x5df: v5df(0x3e8) = CONST 
    0x5e2: v5e2(0x7) = CONST 
    0x5e4: v5e4 = SLOAD v5e2(0x7)
    0x5e5: v5e5 = ADD v5e4, v5df(0x3e8)
    0x5e6: v5e6(0x5fa) = CONST 
    0x5e9: v5e9(0x3e8) = CONST 
    0x5ed: v5ed(0xefd) = CONST 
    0x5f3: v5f3(0xffffffff) = CONST 
    0x5f8: v5f8(0xefd) = AND v5f3(0xffffffff), v5ed(0xefd)
    0x5f9: v5f9_0 = CALLPRIVATE v5f8(0xefd), v5e9(0x3e8), v1bc, v5e6(0x5fa)

    Begin block 0x5fa
    prev=[0x5db], succ=[0xf5f]
    =================================
    0x5fc: v5fc(0xffffffff) = CONST 
    0x601: v601(0xf5f) = CONST 
    0x604: v604(0xf5f) = AND v601(0xf5f), v5fc(0xffffffff)
    0x605: JUMP v604(0xf5f)

    Begin block 0xf5f
    prev=[0x5fa], succ=[0xf69, 0xfb5]
    =================================
    0xf60: vf60(0x0) = CONST 
    0xf64: vf64 = GT v5e5, vf60(0x0)
    0xf65: vf65(0xfb5) = CONST 
    0xf68: JUMPI vf65(0xfb5), vf64

    Begin block 0xf69
    prev=[0xf5f], succ=[]
    =================================
    0xf69: vf69(0x40) = CONST 
    0xf6c: vf6c = MLOAD vf69(0x40)
    0xf6d: vf6d(0x461bcd) = CONST 
    0xf71: vf71(0xe5) = CONST 
    0xf73: vf73(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vf71(0xe5), vf6d(0x461bcd)
    0xf75: MSTORE vf6c, vf73(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xf76: vf76(0x20) = CONST 
    0xf78: vf78(0x4) = CONST 
    0xf7b: vf7b = ADD vf6c, vf78(0x4)
    0xf7c: MSTORE vf7b, vf76(0x20)
    0xf7d: vf7d(0x1a) = CONST 
    0xf7f: vf7f(0x24) = CONST 
    0xf82: vf82 = ADD vf6c, vf7f(0x24)
    0xf83: MSTORE vf82, vf7d(0x1a)
    0xf84: vf84(0x536166654d6174683a206469766973696f6e206279207a65726f000000000000) = CONST 
    0xfa5: vfa5(0x44) = CONST 
    0xfa8: vfa8 = ADD vf6c, vfa5(0x44)
    0xfa9: MSTORE vfa8, vf84(0x536166654d6174683a206469766973696f6e206279207a65726f000000000000)
    0xfab: vfab = MLOAD vf69(0x40)
    0xfaf: vfaf = SUB vf6c, vfab
    0xfb0: vfb0(0x64) = CONST 
    0xfb2: vfb2 = ADD vfb0(0x64), vfaf
    0xfb4: REVERT vfab, vfb2

    Begin block 0xfb5
    prev=[0xf5f], succ=[0xfbf, 0xfc0]
    =================================
    0xfb6: vfb6(0x0) = CONST 
    0xfbb: vfbb(0xfc0) = CONST 
    0xfbe: JUMPI vfbb(0xfc0), v5e5

    Begin block 0xfbf
    prev=[0xfb5], succ=[]
    =================================
    0xfbf: THROW 

    Begin block 0xfc0
    prev=[0xfb5], succ=[0x606]
    =================================
    0xfc1: vfc1 = DIV v5f9_0, v5e5
    0xfc8: JUMP v5dc(0x606)

    Begin block 0x606
    prev=[0xfc0], succ=[0xfc9]
    =================================
    0x609: v609(0x0) = CONST 
    0x60b: v60b(0x61a) = CONST 
    0x610: v610(0xffffffff) = CONST 
    0x615: v615(0xfc9) = CONST 
    0x618: v618(0xfc9) = AND v615(0xfc9), v610(0xffffffff)
    0x619: JUMP v618(0xfc9)

    Begin block 0xfc9
    prev=[0x606], succ=[0xfd4, 0x1020]
    =================================
    0xfca: vfca(0x0) = CONST 
    0xfce: vfce = GT vfc1, v1bc
    0xfcf: vfcf = ISZERO vfce
    0xfd0: vfd0(0x1020) = CONST 
    0xfd3: JUMPI vfd0(0x1020), vfcf

    Begin block 0xfd4
    prev=[0xfc9], succ=[]
    =================================
    0xfd4: vfd4(0x40) = CONST 
    0xfd7: vfd7 = MLOAD vfd4(0x40)
    0xfd8: vfd8(0x461bcd) = CONST 
    0xfdc: vfdc(0xe5) = CONST 
    0xfde: vfde(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vfdc(0xe5), vfd8(0x461bcd)
    0xfe0: MSTORE vfd7, vfde(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xfe1: vfe1(0x20) = CONST 
    0xfe3: vfe3(0x4) = CONST 
    0xfe6: vfe6 = ADD vfd7, vfe3(0x4)
    0xfe7: MSTORE vfe6, vfe1(0x20)
    0xfe8: vfe8(0x1e) = CONST 
    0xfea: vfea(0x24) = CONST 
    0xfed: vfed = ADD vfd7, vfea(0x24)
    0xfee: MSTORE vfed, vfe8(0x1e)
    0xfef: vfef(0x536166654d6174683a207375627472616374696f6e206f766572666c6f770000) = CONST 
    0x1010: v1010(0x44) = CONST 
    0x1013: v1013 = ADD vfd7, v1010(0x44)
    0x1014: MSTORE v1013, vfef(0x536166654d6174683a207375627472616374696f6e206f766572666c6f770000)
    0x1016: v1016 = MLOAD vfd4(0x40)
    0x101a: v101a = SUB vfd7, v1016
    0x101b: v101b(0x64) = CONST 
    0x101d: v101d = ADD v101b(0x64), v101a
    0x101f: REVERT v1016, v101d

    Begin block 0x1020
    prev=[0xfc9], succ=[0x61a]
    =================================
    0x1023: v1023 = SUB v1bc, vfc1
    0x1025: JUMP v60b(0x61a)

    Begin block 0x61a
    prev=[0x1020], succ=[0x62c, 0x674]
    =================================
    0x61d: v61d(0x1) = CONST 
    0x61f: v61f(0x1) = CONST 
    0x621: v621(0xa0) = CONST 
    0x623: v623(0x10000000000000000000000000000000000000000) = SHL v621(0xa0), v61f(0x1)
    0x624: v624(0xffffffffffffffffffffffffffffffffffffffff) = SUB v623(0x10000000000000000000000000000000000000000), v61d(0x1)
    0x626: v626 = AND v1b7, v624(0xffffffffffffffffffffffffffffffffffffffff)
    0x627: v627 = ISZERO v626
    0x628: v628(0x674) = CONST 
    0x62b: JUMPI v628(0x674), v627

    Begin block 0x62c
    prev=[0x61a], succ=[0x64d]
    =================================
    0x62c: v62c(0x5) = CONST 
    0x62e: v62e = SLOAD v62c(0x5)
    0x62f: v62f(0x64d) = CONST 
    0x633: v633(0x1) = CONST 
    0x635: v635(0x1) = CONST 
    0x637: v637(0xa0) = CONST 
    0x639: v639(0x10000000000000000000000000000000000000000) = SHL v637(0xa0), v635(0x1)
    0x63a: v63a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v639(0x10000000000000000000000000000000000000000), v633(0x1)
    0x63d: v63d = AND v63a(0xffffffffffffffffffffffffffffffffffffffff), v1b7
    0x63f: v63f = CALLER 
    0x641: v641 = AND v63a(0xffffffffffffffffffffffffffffffffffffffff), v62e
    0x643: v643(0xffffffff) = CONST 
    0x648: v648(0xe9d) = CONST 
    0x64b: v64b(0xe9d) = AND v648(0xe9d), v643(0xffffffff)
    0x64c: CALLPRIVATE v64b(0xe9d), v1023, v641, v63f, v63d, v62f(0x64d)

    Begin block 0x64d
    prev=[0x62c], succ=[0x66f]
    =================================
    0x64e: v64e(0x4) = CONST 
    0x650: v650 = SLOAD v64e(0x4)
    0x651: v651(0x66f) = CONST 
    0x655: v655(0x1) = CONST 
    0x657: v657(0x1) = CONST 
    0x659: v659(0xa0) = CONST 
    0x65b: v65b(0x10000000000000000000000000000000000000000) = SHL v659(0xa0), v657(0x1)
    0x65c: v65c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v65b(0x10000000000000000000000000000000000000000), v655(0x1)
    0x65f: v65f = AND v65c(0xffffffffffffffffffffffffffffffffffffffff), v1b7
    0x661: v661 = CALLER 
    0x663: v663 = AND v65c(0xffffffffffffffffffffffffffffffffffffffff), v650
    0x665: v665(0xffffffff) = CONST 
    0x66a: v66a(0xe9d) = CONST 
    0x66d: v66d(0xe9d) = AND v66a(0xe9d), v665(0xffffffff)
    0x66e: CALLPRIVATE v66d(0xe9d), vfc1, v663, v661, v65f, v651(0x66f)

    Begin block 0x66f
    prev=[0x64d], succ=[0x73f]
    =================================
    0x670: v670(0x73f) = CONST 
    0x673: JUMP v670(0x73f)

    Begin block 0x73f
    prev=[0x66f, 0x73d], succ=[0x794]
    =================================
    0x740: v740(0x5) = CONST 
    0x742: v742 = SLOAD v740(0x5)
    0x743: v743(0x40) = CONST 
    0x746: v746 = MLOAD v743(0x40)
    0x747: v747 = CALLER 
    0x749: MSTORE v746, v747
    0x74a: v74a(0x1) = CONST 
    0x74c: v74c(0x1) = CONST 
    0x74e: v74e(0xa0) = CONST 
    0x750: v750(0x10000000000000000000000000000000000000000) = SHL v74e(0xa0), v74c(0x1)
    0x751: v751(0xffffffffffffffffffffffffffffffffffffffff) = SUB v750(0x10000000000000000000000000000000000000000), v74a(0x1)
    0x754: v754 = AND v751(0xffffffffffffffffffffffffffffffffffffffff), v742
    0x755: v755(0x20) = CONST 
    0x758: v758 = ADD v746, v755(0x20)
    0x759: MSTORE v758, v754
    0x75c: v75c = AND v1b7, v751(0xffffffffffffffffffffffffffffffffffffffff)
    0x75f: v75f = ADD v743(0x40), v746
    0x760: MSTORE v75f, v75c
    0x761: v761(0x60) = CONST 
    0x764: v764 = ADD v746, v761(0x60)
    0x767: MSTORE v764, v1023
    0x768: v768 = MLOAD v743(0x40)
    0x769: v769(0xdd9dfad7b30d6b224e235f89565871419d3dec3b563a4e231f12d2cc97f9acfc) = CONST 
    0x78d: v78d = SUB v746, v768
    0x78e: v78e(0x80) = CONST 
    0x790: v790 = ADD v78e(0x80), v78d
    0x792: LOG1 v768, v790, v769(0xdd9dfad7b30d6b224e235f89565871419d3dec3b563a4e231f12d2cc97f9acfc)
    0x3220: v3220(0x794) = CONST 
    0x3240: JUMP v3220(0x794)

    Begin block 0x674
    prev=[0x61a], succ=[0x67c, 0x6c8]
    =================================
    0x676: v676 = CALLVALUE 
    0x677: v677 = EQ v676, v1bc
    0x678: v678(0x6c8) = CONST 
    0x67b: JUMPI v678(0x6c8), v677

    Begin block 0x67c
    prev=[0x674], succ=[]
    =================================
    0x67c: v67c(0x40) = CONST 
    0x67f: v67f = MLOAD v67c(0x40)
    0x680: v680(0x461bcd) = CONST 
    0x684: v684(0xe5) = CONST 
    0x686: v686(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v684(0xe5), v680(0x461bcd)
    0x688: MSTORE v67f, v686(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x689: v689(0x20) = CONST 
    0x68b: v68b(0x4) = CONST 
    0x68e: v68e = ADD v67f, v68b(0x4)
    0x68f: MSTORE v68e, v689(0x20)
    0x690: v690(0x1f) = CONST 
    0x692: v692(0x24) = CONST 
    0x695: v695 = ADD v67f, v692(0x24)
    0x696: MSTORE v695, v690(0x1f)
    0x697: v697(0x4554482073656e74206973206e6f7420657175616c20746f20616d6f756e7400) = CONST 
    0x6b8: v6b8(0x44) = CONST 
    0x6bb: v6bb = ADD v67f, v6b8(0x44)
    0x6bc: MSTORE v6bb, v697(0x4554482073656e74206973206e6f7420657175616c20746f20616d6f756e7400)
    0x6be: v6be = MLOAD v67c(0x40)
    0x6c2: v6c2 = SUB v67f, v6be
    0x6c3: v6c3(0x64) = CONST 
    0x6c5: v6c5 = ADD v6c3(0x64), v6c2
    0x6c7: REVERT v6be, v6c5

    Begin block 0x6c8
    prev=[0x674], succ=[0x6f9, 0x702]
    =================================
    0x6c9: v6c9(0x5) = CONST 
    0x6cb: v6cb = SLOAD v6c9(0x5)
    0x6cc: v6cc(0x40) = CONST 
    0x6ce: v6ce = MLOAD v6cc(0x40)
    0x6cf: v6cf(0x1) = CONST 
    0x6d1: v6d1(0x1) = CONST 
    0x6d3: v6d3(0xa0) = CONST 
    0x6d5: v6d5(0x10000000000000000000000000000000000000000) = SHL v6d3(0xa0), v6d1(0x1)
    0x6d6: v6d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d5(0x10000000000000000000000000000000000000000), v6cf(0x1)
    0x6d9: v6d9 = AND v6cb, v6d6(0xffffffffffffffffffffffffffffffffffffffff)
    0x6dc: v6dc = ISZERO v1023
    0x6dd: v6dd(0x8fc) = CONST 
    0x6e0: v6e0 = MUL v6dd(0x8fc), v6dc
    0x6e4: v6e4(0x0) = CONST 
    0x6ec: v6ec = CALL v6e0, v6d9, v1023, v6ce, v6e4(0x0), v6ce, v6e4(0x0)
    0x6f2: v6f2 = ISZERO v6ec
    0x6f4: v6f4 = ISZERO v6f2
    0x6f5: v6f5(0x702) = CONST 
    0x6f8: JUMPI v6f5(0x702), v6f4

    Begin block 0x6f9
    prev=[0x6c8], succ=[]
    =================================
    0x6f9: v6f9 = RETURNDATASIZE 
    0x6fa: v6fa(0x0) = CONST 
    0x6fd: RETURNDATACOPY v6fa(0x0), v6fa(0x0), v6f9
    0x6fe: v6fe = RETURNDATASIZE 
    0x6ff: v6ff(0x0) = CONST 
    0x701: REVERT v6ff(0x0), v6fe

    Begin block 0x702
    prev=[0x6c8], succ=[0x734, 0x73d]
    =================================
    0x704: v704(0x4) = CONST 
    0x706: v706 = SLOAD v704(0x4)
    0x707: v707(0x40) = CONST 
    0x709: v709 = MLOAD v707(0x40)
    0x70a: v70a(0x1) = CONST 
    0x70c: v70c(0x1) = CONST 
    0x70e: v70e(0xa0) = CONST 
    0x710: v710(0x10000000000000000000000000000000000000000) = SHL v70e(0xa0), v70c(0x1)
    0x711: v711(0xffffffffffffffffffffffffffffffffffffffff) = SUB v710(0x10000000000000000000000000000000000000000), v70a(0x1)
    0x714: v714 = AND v706, v711(0xffffffffffffffffffffffffffffffffffffffff)
    0x717: v717 = ISZERO vfc1
    0x718: v718(0x8fc) = CONST 
    0x71b: v71b = MUL v718(0x8fc), v717
    0x71f: v71f(0x0) = CONST 
    0x727: v727 = CALL v71b, v714, vfc1, v709, v71f(0x0), v709, v71f(0x0)
    0x72d: v72d = ISZERO v727
    0x72f: v72f = ISZERO v72d
    0x730: v730(0x73d) = CONST 
    0x733: JUMPI v730(0x73d), v72f

    Begin block 0x734
    prev=[0x702], succ=[]
    =================================
    0x734: v734 = RETURNDATASIZE 
    0x735: v735(0x0) = CONST 
    0x738: RETURNDATACOPY v735(0x0), v735(0x0), v734
    0x739: v739 = RETURNDATASIZE 
    0x73a: v73a(0x0) = CONST 
    0x73c: REVERT v73a(0x0), v739

    Begin block 0x73d
    prev=[0x702], succ=[0x73f]
    =================================
    0x2820: v2820(0x73f) = CONST 
    0x2840: JUMP v2820(0x73f)

}

function licenceDAO()() public {
    Begin block 0x1c1
    prev=[], succ=[0x1c9, 0x1cd]
    =================================
    0x1c2: v1c2 = CALLVALUE 
    0x1c4: v1c4 = ISZERO v1c2
    0x1c5: v1c5(0x1cd) = CONST 
    0x1c8: JUMPI v1c5(0x1cd), v1c4

    Begin block 0x1c9
    prev=[0x1c1], succ=[]
    =================================
    0x1c9: v1c9(0x0) = CONST 
    0x1cc: REVERT v1c9(0x0), v1c9(0x0)

    Begin block 0x1cd
    prev=[0x1c1], succ=[0x7ec]
    =================================
    0x1cf: v1cf(0xb587) = CONST 
    0x1d2: v1d2(0x7ec) = CONST 
    0x1d5: JUMP v1d2(0x7ec)

    Begin block 0x7ec
    prev=[0x1cd], succ=[0xb587]
    =================================
    0x7ed: v7ed(0x6) = CONST 
    0x7ef: v7ef = SLOAD v7ed(0x6)
    0x7f0: v7f0(0x1) = CONST 
    0x7f2: v7f2(0x1) = CONST 
    0x7f4: v7f4(0xa0) = CONST 
    0x7f6: v7f6(0x10000000000000000000000000000000000000000) = SHL v7f4(0xa0), v7f2(0x1)
    0x7f7: v7f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f6(0x10000000000000000000000000000000000000000), v7f0(0x1)
    0x7f8: v7f8 = AND v7f7(0xffffffffffffffffffffffffffffffffffffffff), v7ef
    0x7fa: JUMP v1cf(0xb587)

    Begin block 0xb587
    prev=[0x7ec], succ=[]
    =================================
    0xb588: vb588(0x40) = CONST 
    0xb58b: vb58b = MLOAD vb588(0x40)
    0xb58c: vb58c(0x1) = CONST 
    0xb58e: vb58e(0x1) = CONST 
    0xb590: vb590(0xa0) = CONST 
    0xb592: vb592(0x10000000000000000000000000000000000000000) = SHL vb590(0xa0), vb58e(0x1)
    0xb593: vb593(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb592(0x10000000000000000000000000000000000000000), vb58c(0x1)
    0xb596: vb596 = AND v7f8, vb593(0xffffffffffffffffffffffffffffffffffffffff)
    0xb598: MSTORE vb58b, vb596
    0xb599: vb599 = MLOAD vb588(0x40)
    0xb59d: vb59d = SUB vb58b, vb599
    0xb59e: vb59e(0x20) = CONST 
    0xb5a0: vb5a0 = ADD vb59e(0x20), vb59d
    0xb5a2: RETURN vb599, vb5a0

}

function MIN_AMOUNT_SCALE()() public {
    Begin block 0x1f2
    prev=[], succ=[0x1fa, 0x1fe]
    =================================
    0x1f3: v1f3 = CALLVALUE 
    0x1f5: v1f5 = ISZERO v1f3
    0x1f6: v1f6(0x1fe) = CONST 
    0x1f9: JUMPI v1f6(0x1fe), v1f5

    Begin block 0x1fa
    prev=[0x1f2], succ=[]
    =================================
    0x1fa: v1fa(0x0) = CONST 
    0x1fd: REVERT v1fa(0x0), v1fa(0x0)

    Begin block 0x1fe
    prev=[0x1f2], succ=[0x7fb]
    =================================
    0x200: v200(0xb5c2) = CONST 
    0x203: v203(0x7fb) = CONST 
    0x206: JUMP v203(0x7fb)

    Begin block 0x7fb
    prev=[0x1fe], succ=[0xb5c2]
    =================================
    0x7fc: v7fc(0x1) = CONST 
    0x7ff: JUMP v200(0xb5c2)

    Begin block 0xb5c2
    prev=[0x7fb], succ=[]
    =================================
    0xb5c3: vb5c3(0x40) = CONST 
    0xb5c6: vb5c6 = MLOAD vb5c3(0x40)
    0xb5c9: MSTORE vb5c6, v7fc(0x1)
    0xb5ca: vb5ca = MLOAD vb5c3(0x40)
    0xb5ce: vb5ce = SUB vb5c6, vb5ca
    0xb5cf: vb5cf(0x20) = CONST 
    0xb5d1: vb5d1 = ADD vb5cf(0x20), vb5ce
    0xb5d3: RETURN vb5ca, vb5d1

}

function tokenHolder()() public {
    Begin block 0x219
    prev=[], succ=[0x221, 0x225]
    =================================
    0x21a: v21a = CALLVALUE 
    0x21c: v21c = ISZERO v21a
    0x21d: v21d(0x225) = CONST 
    0x220: JUMPI v21d(0x225), v21c

    Begin block 0x221
    prev=[0x219], succ=[]
    =================================
    0x221: v221(0x0) = CONST 
    0x224: REVERT v221(0x0), v221(0x0)

    Begin block 0x225
    prev=[0x219], succ=[0x800]
    =================================
    0x227: v227(0xb5f3) = CONST 
    0x22a: v22a(0x800) = CONST 
    0x22d: JUMP v22a(0x800)

    Begin block 0x800
    prev=[0x225], succ=[0xb5f3]
    =================================
    0x801: v801(0x5) = CONST 
    0x803: v803 = SLOAD v801(0x5)
    0x804: v804(0x1) = CONST 
    0x806: v806(0x1) = CONST 
    0x808: v808(0xa0) = CONST 
    0x80a: v80a(0x10000000000000000000000000000000000000000) = SHL v808(0xa0), v806(0x1)
    0x80b: v80b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v80a(0x10000000000000000000000000000000000000000), v804(0x1)
    0x80c: v80c = AND v80b(0xffffffffffffffffffffffffffffffffffffffff), v803
    0x80e: JUMP v227(0xb5f3)

    Begin block 0xb5f3
    prev=[0x800], succ=[]
    =================================
    0xb5f4: vb5f4(0x40) = CONST 
    0xb5f7: vb5f7 = MLOAD vb5f4(0x40)
    0xb5f8: vb5f8(0x1) = CONST 
    0xb5fa: vb5fa(0x1) = CONST 
    0xb5fc: vb5fc(0xa0) = CONST 
    0xb5fe: vb5fe(0x10000000000000000000000000000000000000000) = SHL vb5fc(0xa0), vb5fa(0x1)
    0xb5ff: vb5ff(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb5fe(0x10000000000000000000000000000000000000000), vb5f8(0x1)
    0xb602: vb602 = AND v80c, vb5ff(0xffffffffffffffffffffffffffffffffffffffff)
    0xb604: MSTORE vb5f7, vb602
    0xb605: vb605 = MLOAD vb5f4(0x40)
    0xb609: vb609 = SUB vb5f7, vb605
    0xb60a: vb60a(0x20) = CONST 
    0xb60c: vb60c = ADD vb60a(0x20), vb609
    0xb60e: RETURN vb605, vb60c

}

function updateHolder(address)() public {
    Begin block 0x22e
    prev=[], succ=[0x236, 0x23a]
    =================================
    0x22f: v22f = CALLVALUE 
    0x231: v231 = ISZERO v22f
    0x232: v232(0x23a) = CONST 
    0x235: JUMPI v232(0x23a), v231

    Begin block 0x236
    prev=[0x22e], succ=[]
    =================================
    0x236: v236(0x0) = CONST 
    0x239: REVERT v236(0x0), v236(0x0)

    Begin block 0x23a
    prev=[0x22e], succ=[0x24d, 0x251]
    =================================
    0x23c: v23c(0xb62e) = CONST 
    0x23f: v23f(0x4) = CONST 
    0x242: v242 = CALLDATASIZE 
    0x243: v243 = SUB v242, v23f(0x4)
    0x244: v244(0x20) = CONST 
    0x247: v247 = LT v243, v244(0x20)
    0x248: v248 = ISZERO v247
    0x249: v249(0x251) = CONST 
    0x24c: JUMPI v249(0x251), v248

    Begin block 0x24d
    prev=[0x23a], succ=[]
    =================================
    0x24d: v24d(0x0) = CONST 
    0x250: REVERT v24d(0x0), v24d(0x0)

    Begin block 0x251
    prev=[0x23a], succ=[0x80f]
    =================================
    0x253: v253 = CALLDATALOAD v23f(0x4)
    0x254: v254(0x1) = CONST 
    0x256: v256(0x1) = CONST 
    0x258: v258(0xa0) = CONST 
    0x25a: v25a(0x10000000000000000000000000000000000000000) = SHL v258(0xa0), v256(0x1)
    0x25b: v25b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v25a(0x10000000000000000000000000000000000000000), v254(0x1)
    0x25c: v25c = AND v25b(0xffffffffffffffffffffffffffffffffffffffff), v253
    0x25d: v25d(0x80f) = CONST 
    0x260: JUMP v25d(0x80f)

    Begin block 0x80f
    prev=[0x251], succ=[0x818]
    =================================
    0x810: v810(0x818) = CONST 
    0x813: v813 = CALLER 
    0x814: v814(0xe09) = CONST 
    0x817: v817_0 = CALLPRIVATE v814(0xe09), v813, v810(0x818)

    Begin block 0x818
    prev=[0x80f], succ=[0x81d, 0x857]
    =================================
    0x819: v819(0x857) = CONST 
    0x81c: JUMPI v819(0x857), v817_0

    Begin block 0x81d
    prev=[0x818], succ=[]
    =================================
    0x81d: v81d(0x40) = CONST 
    0x820: v820 = MLOAD v81d(0x40)
    0x821: v821(0x461bcd) = CONST 
    0x825: v825(0xe5) = CONST 
    0x827: v827(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v825(0xe5), v821(0x461bcd)
    0x829: MSTORE v820, v827(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x82a: v82a(0x20) = CONST 
    0x82c: v82c(0x4) = CONST 
    0x82f: v82f = ADD v820, v82c(0x4)
    0x830: MSTORE v82f, v82a(0x20)
    0x831: v831(0x16) = CONST 
    0x833: v833(0x24) = CONST 
    0x836: v836 = ADD v820, v833(0x24)
    0x837: MSTORE v836, v831(0x16)
    0x838: v838(0x0) = CONST 
    0x83b: v83b = MLOAD v838(0x0)
    0x83c: v83c(0x20) = CONST 
    0x83e: v83e(0x1362) = CONST 
    0x846: MSTORE v838(0x0), v83b
    0x847: v847(0x44) = CONST 
    0x84a: v84a = ADD v820, v847(0x44)
    0x84b: MSTORE v84a, v390d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000)
    0x84d: v84d = MLOAD v81d(0x40)
    0x851: v851 = SUB v820, v84d
    0x852: v852(0x64) = CONST 
    0x854: v854 = ADD v852(0x64), v851
    0x856: REVERT v84d, v854
    0x390d6: v390d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000) = CONST 

    Begin block 0x857
    prev=[0x818], succ=[0x85f]
    =================================
    0x858: v858(0x85f) = CONST 
    0x85b: v85b(0xdf9) = CONST 
    0x85e: v85e_0 = CALLPRIVATE v85b(0xdf9), v858(0x85f)

    Begin block 0x85f
    prev=[0x857], succ=[0x865, 0x8b1]
    =================================
    0x860: v860 = ISZERO v85e_0
    0x861: v861(0x8b1) = CONST 
    0x864: JUMPI v861(0x8b1), v860

    Begin block 0x865
    prev=[0x85f], succ=[]
    =================================
    0x865: v865(0x40) = CONST 
    0x868: v868 = MLOAD v865(0x40)
    0x869: v869(0x461bcd) = CONST 
    0x86d: v86d(0xe5) = CONST 
    0x86f: v86f(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v86d(0xe5), v869(0x461bcd)
    0x871: MSTORE v868, v86f(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x872: v872(0x20) = CONST 
    0x874: v874(0x4) = CONST 
    0x877: v877 = ADD v868, v874(0x4)
    0x878: MSTORE v877, v872(0x20)
    0x879: v879(0x19) = CONST 
    0x87b: v87b(0x24) = CONST 
    0x87e: v87e = ADD v868, v87b(0x24)
    0x87f: MSTORE v87e, v879(0x19)
    0x880: v880(0x686f6c64657220636f6e7472616374206973206c6f636b656400000000000000) = CONST 
    0x8a1: v8a1(0x44) = CONST 
    0x8a4: v8a4 = ADD v868, v8a1(0x44)
    0x8a5: MSTORE v8a4, v880(0x686f6c64657220636f6e7472616374206973206c6f636b656400000000000000)
    0x8a7: v8a7 = MLOAD v865(0x40)
    0x8ab: v8ab = SUB v868, v8a7
    0x8ac: v8ac(0x64) = CONST 
    0x8ae: v8ae = ADD v8ac(0x64), v8ab
    0x8b0: REVERT v8a7, v8ae

    Begin block 0x8b1
    prev=[0x85f], succ=[0xb62e]
    =================================
    0x8b2: v8b2(0x5) = CONST 
    0x8b5: v8b5 = SLOAD v8b2(0x5)
    0x8b6: v8b6(0x1) = CONST 
    0x8b8: v8b8(0x1) = CONST 
    0x8ba: v8ba(0xa0) = CONST 
    0x8bc: v8bc(0x10000000000000000000000000000000000000000) = SHL v8ba(0xa0), v8b8(0x1)
    0x8bd: v8bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8bc(0x10000000000000000000000000000000000000000), v8b6(0x1)
    0x8bf: v8bf = AND v25c, v8bd(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c0: v8c0(0x1) = CONST 
    0x8c2: v8c2(0x1) = CONST 
    0x8c4: v8c4(0xa0) = CONST 
    0x8c6: v8c6(0x10000000000000000000000000000000000000000) = SHL v8c4(0xa0), v8c2(0x1)
    0x8c7: v8c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c6(0x10000000000000000000000000000000000000000), v8c0(0x1)
    0x8c8: v8c8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v8c7(0xffffffffffffffffffffffffffffffffffffffff)
    0x8cb: v8cb = AND v8b5, v8c8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x8cd: v8cd = OR v8bf, v8cb
    0x8d0: SSTORE v8b2(0x5), v8cd
    0x8d1: v8d1(0x40) = CONST 
    0x8d4: v8d4 = MLOAD v8d1(0x40)
    0x8d7: MSTORE v8d4, v8bf
    0x8d8: v8d8 = MLOAD v8d1(0x40)
    0x8d9: v8d9(0xfa6bae0f250db86534a013b1c7a6c4076aa8f8d1ac248771a1c73f4ba366922a) = CONST 
    0x8fd: v8fd = SUB v8d4, v8d8
    0x8fe: v8fe(0x20) = CONST 
    0x900: v900 = ADD v8fe(0x20), v8fd
    0x902: LOG1 v8d8, v900, v8d9(0xfa6bae0f250db86534a013b1c7a6c4076aa8f8d1ac248771a1c73f4ba366922a)
    0x904: JUMP v23c(0xb62e)

    Begin block 0xb62e
    prev=[0x8b1], succ=[]
    =================================
    0xb62f: STOP 

}

function lockLicenceDAO()() public {
    Begin block 0x261
    prev=[], succ=[0x269, 0x26d]
    =================================
    0x262: v262 = CALLVALUE 
    0x264: v264 = ISZERO v262
    0x265: v265(0x26d) = CONST 
    0x268: JUMPI v265(0x26d), v264

    Begin block 0x269
    prev=[0x261], succ=[]
    =================================
    0x269: v269(0x0) = CONST 
    0x26c: REVERT v269(0x0), v269(0x0)

    Begin block 0x26d
    prev=[0x261], succ=[0x905]
    =================================
    0x26f: v26f(0xb64f) = CONST 
    0x272: v272(0x905) = CONST 
    0x275: JUMP v272(0x905)

    Begin block 0x905
    prev=[0x26d], succ=[0x90e]
    =================================
    0x906: v906(0x90e) = CONST 
    0x909: v909 = CALLER 
    0x90a: v90a(0xe09) = CONST 
    0x90d: v90d_0 = CALLPRIVATE v90a(0xe09), v909, v906(0x90e)

    Begin block 0x90e
    prev=[0x905], succ=[0x913, 0x94d]
    =================================
    0x90f: v90f(0x94d) = CONST 
    0x912: JUMPI v90f(0x94d), v90d_0

    Begin block 0x913
    prev=[0x90e], succ=[]
    =================================
    0x913: v913(0x40) = CONST 
    0x916: v916 = MLOAD v913(0x40)
    0x917: v917(0x461bcd) = CONST 
    0x91b: v91b(0xe5) = CONST 
    0x91d: v91d(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v91b(0xe5), v917(0x461bcd)
    0x91f: MSTORE v916, v91d(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x920: v920(0x20) = CONST 
    0x922: v922(0x4) = CONST 
    0x925: v925 = ADD v916, v922(0x4)
    0x926: MSTORE v925, v920(0x20)
    0x927: v927(0x16) = CONST 
    0x929: v929(0x24) = CONST 
    0x92c: v92c = ADD v916, v929(0x24)
    0x92d: MSTORE v92c, v927(0x16)
    0x92e: v92e(0x0) = CONST 
    0x931: v931 = MLOAD v92e(0x0)
    0x932: v932(0x20) = CONST 
    0x934: v934(0x1362) = CONST 
    0x93c: MSTORE v92e(0x0), v931
    0x93d: v93d(0x44) = CONST 
    0x940: v940 = ADD v916, v93d(0x44)
    0x941: MSTORE v940, v3a4d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000)
    0x943: v943 = MLOAD v913(0x40)
    0x947: v947 = SUB v916, v943
    0x948: v948(0x64) = CONST 
    0x94a: v94a = ADD v948(0x64), v947
    0x94c: REVERT v943, v94a
    0x3a4d6: v3a4d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000) = CONST 

    Begin block 0x94d
    prev=[0x90e], succ=[0xb64f]
    =================================
    0x94e: v94e(0x6) = CONST 
    0x951: v951 = SLOAD v94e(0x6)
    0x952: v952(0xff) = CONST 
    0x954: v954(0xb0) = CONST 
    0x956: v956(0xff00000000000000000000000000000000000000000000) = SHL v954(0xb0), v952(0xff)
    0x957: v957(0xffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffffff) = NOT v956(0xff00000000000000000000000000000000000000000000)
    0x958: v958 = AND v957(0xffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffffff), v951
    0x959: v959(0x1) = CONST 
    0x95b: v95b(0xb0) = CONST 
    0x95d: v95d(0x100000000000000000000000000000000000000000000) = SHL v95b(0xb0), v959(0x1)
    0x95e: v95e = OR v95d(0x100000000000000000000000000000000000000000000), v958
    0x960: SSTORE v94e(0x6), v95e
    0x961: JUMP v26f(0xb64f)

    Begin block 0xb64f
    prev=[0x94d], succ=[]
    =================================
    0xb650: STOP 

}

function updateLicenceAmount(uint256)() public {
    Begin block 0x276
    prev=[], succ=[0x27e, 0x282]
    =================================
    0x277: v277 = CALLVALUE 
    0x279: v279 = ISZERO v277
    0x27a: v27a(0x282) = CONST 
    0x27d: JUMPI v27a(0x282), v279

    Begin block 0x27e
    prev=[0x276], succ=[]
    =================================
    0x27e: v27e(0x0) = CONST 
    0x281: REVERT v27e(0x0), v27e(0x0)

    Begin block 0x282
    prev=[0x276], succ=[0x295, 0x299]
    =================================
    0x284: v284(0xb670) = CONST 
    0x287: v287(0x4) = CONST 
    0x28a: v28a = CALLDATASIZE 
    0x28b: v28b = SUB v28a, v287(0x4)
    0x28c: v28c(0x20) = CONST 
    0x28f: v28f = LT v28b, v28c(0x20)
    0x290: v290 = ISZERO v28f
    0x291: v291(0x299) = CONST 
    0x294: JUMPI v291(0x299), v290

    Begin block 0x295
    prev=[0x282], succ=[]
    =================================
    0x295: v295(0x0) = CONST 
    0x298: REVERT v295(0x0), v295(0x0)

    Begin block 0x299
    prev=[0x282], succ=[0x962]
    =================================
    0x29b: v29b = CALLDATALOAD v287(0x4)
    0x29c: v29c(0x962) = CONST 
    0x29f: JUMP v29c(0x962)

    Begin block 0x962
    prev=[0x299], succ=[0x975, 0x9c1]
    =================================
    0x963: v963(0x6) = CONST 
    0x965: v965 = SLOAD v963(0x6)
    0x966: v966(0x1) = CONST 
    0x968: v968(0x1) = CONST 
    0x96a: v96a(0xa0) = CONST 
    0x96c: v96c(0x10000000000000000000000000000000000000000) = SHL v96a(0xa0), v968(0x1)
    0x96d: v96d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v96c(0x10000000000000000000000000000000000000000), v966(0x1)
    0x96e: v96e = AND v96d(0xffffffffffffffffffffffffffffffffffffffff), v965
    0x96f: v96f = CALLER 
    0x970: v970 = EQ v96f, v96e
    0x971: v971(0x9c1) = CONST 
    0x974: JUMPI v971(0x9c1), v970

    Begin block 0x975
    prev=[0x962], succ=[]
    =================================
    0x975: v975(0x40) = CONST 
    0x978: v978 = MLOAD v975(0x40)
    0x979: v979(0x461bcd) = CONST 
    0x97d: v97d(0xe5) = CONST 
    0x97f: v97f(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v97d(0xe5), v979(0x461bcd)
    0x981: MSTORE v978, v97f(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x982: v982(0x20) = CONST 
    0x984: v984(0x4) = CONST 
    0x987: v987 = ADD v978, v984(0x4)
    0x988: MSTORE v987, v982(0x20)
    0x989: v989(0x18) = CONST 
    0x98b: v98b(0x24) = CONST 
    0x98e: v98e = ADD v978, v98b(0x24)
    0x98f: MSTORE v98e, v989(0x18)
    0x990: v990(0x7468652073656e6465722069736e2774207468652044414f0000000000000000) = CONST 
    0x9b1: v9b1(0x44) = CONST 
    0x9b4: v9b4 = ADD v978, v9b1(0x44)
    0x9b5: MSTORE v9b4, v990(0x7468652073656e6465722069736e2774207468652044414f0000000000000000)
    0x9b7: v9b7 = MLOAD v975(0x40)
    0x9bb: v9bb = SUB v978, v9b7
    0x9bc: v9bc(0x64) = CONST 
    0x9be: v9be = ADD v9bc(0x64), v9bb
    0x9c0: REVERT v9b7, v9be

    Begin block 0x9c1
    prev=[0x962], succ=[0x9cd, 0x9d4]
    =================================
    0x9c3: v9c3(0x1) = CONST 
    0x9c5: v9c5 = GT v9c3(0x1), v29b
    0x9c6: v9c6 = ISZERO v9c5
    0x9c8: v9c8 = ISZERO v9c6
    0x9c9: v9c9(0x9d4) = CONST 
    0x9cc: JUMPI v9c9(0x9d4), v9c8

    Begin block 0x9cd
    prev=[0x9c1], succ=[0x9d4]
    =================================
    0x9ce: v9ce(0x3e8) = CONST 
    0x9d2: v9d2 = GT v29b, v9ce(0x3e8)
    0x9d3: v9d3 = ISZERO v9d2
    0x3c20: v3c20(0x9d4) = CONST 
    0x3c40: JUMP v3c20(0x9d4)

    Begin block 0x9d4
    prev=[0x9c1, 0x9cd], succ=[0x9d9, 0xa25]
    =================================
    0x9d4_0x0: v9d4_0 = PHI v9c6, v9d3
    0x9d5: v9d5(0xa25) = CONST 
    0x9d8: JUMPI v9d5(0xa25), v9d4_0

    Begin block 0x9d9
    prev=[0x9d4], succ=[]
    =================================
    0x9d9: v9d9(0x40) = CONST 
    0x9dc: v9dc = MLOAD v9d9(0x40)
    0x9dd: v9dd(0x461bcd) = CONST 
    0x9e1: v9e1(0xe5) = CONST 
    0x9e3: v9e3(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL v9e1(0xe5), v9dd(0x461bcd)
    0x9e5: MSTORE v9dc, v9e3(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x9e6: v9e6(0x20) = CONST 
    0x9e8: v9e8(0x4) = CONST 
    0x9eb: v9eb = ADD v9dc, v9e8(0x4)
    0x9ec: MSTORE v9eb, v9e6(0x20)
    0x9ed: v9ed(0x1b) = CONST 
    0x9ef: v9ef(0x24) = CONST 
    0x9f2: v9f2 = ADD v9dc, v9ef(0x24)
    0x9f3: MSTORE v9f2, v9ed(0x1b)
    0x9f4: v9f4(0x6c6963656e636520616d6f756e74206f7574206f662072616e67650000000000) = CONST 
    0xa15: va15(0x44) = CONST 
    0xa18: va18 = ADD v9dc, va15(0x44)
    0xa19: MSTORE va18, v9f4(0x6c6963656e636520616d6f756e74206f7574206f662072616e67650000000000)
    0xa1b: va1b = MLOAD v9d9(0x40)
    0xa1f: va1f = SUB v9dc, va1b
    0xa20: va20(0x64) = CONST 
    0xa22: va22 = ADD va20(0x64), va1f
    0xa24: REVERT va1b, va22

    Begin block 0xa25
    prev=[0x9d4], succ=[0xb670]
    =================================
    0xa26: va26(0x7) = CONST 
    0xa2a: SSTORE va26(0x7), v29b
    0xa2b: va2b(0x40) = CONST 
    0xa2e: va2e = MLOAD va2b(0x40)
    0xa31: MSTORE va2e, v29b
    0xa33: va33 = MLOAD va2b(0x40)
    0xa34: va34(0x587b6068be8c555e2cddc6ad8a56df5e8dfb1533cc063d6703f79c791de15148) = CONST 
    0xa58: va58 = SUB va2e, va33
    0xa59: va59(0x20) = CONST 
    0xa5b: va5b = ADD va59(0x20), va58
    0xa5d: LOG1 va33, va5b, va34(0x587b6068be8c555e2cddc6ad8a56df5e8dfb1533cc063d6703f79c791de15148)
    0xa5f: JUMP v284(0xb670)

    Begin block 0xb670
    prev=[0xa25], succ=[]
    =================================
    0xb671: STOP 

}

function ensRegistry()() public {
    Begin block 0x2a0
    prev=[], succ=[0x2a8, 0x2ac]
    =================================
    0x2a1: v2a1 = CALLVALUE 
    0x2a3: v2a3 = ISZERO v2a1
    0x2a4: v2a4(0x2ac) = CONST 
    0x2a7: JUMPI v2a4(0x2ac), v2a3

    Begin block 0x2a8
    prev=[0x2a0], succ=[]
    =================================
    0x2a8: v2a8(0x0) = CONST 
    0x2ab: REVERT v2a8(0x0), v2a8(0x0)

    Begin block 0x2ac
    prev=[0x2a0], succ=[0xa60]
    =================================
    0x2ae: v2ae(0xb691) = CONST 
    0x2b1: v2b1(0xa60) = CONST 
    0x2b4: JUMP v2b1(0xa60)

    Begin block 0xa60
    prev=[0x2ac], succ=[0xb691]
    =================================
    0xa61: va61(0x1) = CONST 
    0xa63: va63 = SLOAD va61(0x1)
    0xa64: va64(0x1) = CONST 
    0xa66: va66(0x1) = CONST 
    0xa68: va68(0xa0) = CONST 
    0xa6a: va6a(0x10000000000000000000000000000000000000000) = SHL va68(0xa0), va66(0x1)
    0xa6b: va6b(0xffffffffffffffffffffffffffffffffffffffff) = SUB va6a(0x10000000000000000000000000000000000000000), va64(0x1)
    0xa6c: va6c = AND va6b(0xffffffffffffffffffffffffffffffffffffffff), va63
    0xa6e: JUMP v2ae(0xb691)

    Begin block 0xb691
    prev=[0xa60], succ=[]
    =================================
    0xb692: vb692(0x40) = CONST 
    0xb695: vb695 = MLOAD vb692(0x40)
    0xb696: vb696(0x1) = CONST 
    0xb698: vb698(0x1) = CONST 
    0xb69a: vb69a(0xa0) = CONST 
    0xb69c: vb69c(0x10000000000000000000000000000000000000000) = SHL vb69a(0xa0), vb698(0x1)
    0xb69d: vb69d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb69c(0x10000000000000000000000000000000000000000), vb696(0x1)
    0xb6a0: vb6a0 = AND va6c, vb69d(0xffffffffffffffffffffffffffffffffffffffff)
    0xb6a2: MSTORE vb695, vb6a0
    0xb6a3: vb6a3 = MLOAD vb692(0x40)
    0xb6a7: vb6a7 = SUB vb695, vb6a3
    0xb6a8: vb6a8(0x20) = CONST 
    0xb6aa: vb6aa = ADD vb6a8(0x20), vb6a7
    0xb6ac: RETURN vb6a3, vb6aa

}

function tknContractAddressLocked()() public {
    Begin block 0x2b5
    prev=[], succ=[0x2bd, 0x2c1]
    =================================
    0x2b6: v2b6 = CALLVALUE 
    0x2b8: v2b8 = ISZERO v2b6
    0x2b9: v2b9(0x2c1) = CONST 
    0x2bc: JUMPI v2b9(0x2c1), v2b8

    Begin block 0x2bd
    prev=[0x2b5], succ=[]
    =================================
    0x2bd: v2bd(0x0) = CONST 
    0x2c0: REVERT v2bd(0x0), v2bd(0x0)

    Begin block 0x2c1
    prev=[0x2b5], succ=[0xb6cc]
    =================================
    0x2c3: v2c3(0xb6cc) = CONST 
    0x2c6: v2c6(0xa6f) = CONST 
    0x2c9: v2c9_0 = CALLPRIVATE v2c6(0xa6f), v2c3(0xb6cc)

    Begin block 0xb6cc
    prev=[0x2c1], succ=[]
    =================================
    0xb6cd: vb6cd(0x40) = CONST 
    0xb6d0: vb6d0 = MLOAD vb6cd(0x40)
    0xb6d2: vb6d2 = ISZERO v2c9_0
    0xb6d3: vb6d3 = ISZERO vb6d2
    0xb6d5: MSTORE vb6d0, vb6d3
    0xb6d6: vb6d6 = MLOAD vb6cd(0x40)
    0xb6da: vb6da = SUB vb6d0, vb6d6
    0xb6db: vb6db(0x20) = CONST 
    0xb6dd: vb6dd = ADD vb6db(0x20), vb6da
    0xb6df: RETURN vb6d6, vb6dd

}

function floatLocked()() public {
    Begin block 0x2de
    prev=[], succ=[0x2e6, 0x2ea]
    =================================
    0x2df: v2df = CALLVALUE 
    0x2e1: v2e1 = ISZERO v2df
    0x2e2: v2e2(0x2ea) = CONST 
    0x2e5: JUMPI v2e2(0x2ea), v2e1

    Begin block 0x2e6
    prev=[0x2de], succ=[]
    =================================
    0x2e6: v2e6(0x0) = CONST 
    0x2e9: REVERT v2e6(0x0), v2e6(0x0)

    Begin block 0x2ea
    prev=[0x2de], succ=[0xb6ff]
    =================================
    0x2ec: v2ec(0xb6ff) = CONST 
    0x2ef: v2ef(0xa7f) = CONST 
    0x2f2: v2f2_0 = CALLPRIVATE v2ef(0xa7f), v2ec(0xb6ff)

    Begin block 0xb6ff
    prev=[0x2ea], succ=[]
    =================================
    0xb700: vb700(0x40) = CONST 
    0xb703: vb703 = MLOAD vb700(0x40)
    0xb705: vb705 = ISZERO v2f2_0
    0xb706: vb706 = ISZERO vb705
    0xb708: MSTORE vb703, vb706
    0xb709: vb709 = MLOAD vb700(0x40)
    0xb70d: vb70d = SUB vb703, vb709
    0xb70e: vb70e(0x20) = CONST 
    0xb710: vb710 = ADD vb70e(0x20), vb70d
    0xb712: RETURN vb709, vb710

}

function claim(address,address,uint256)() public {
    Begin block 0x2f3
    prev=[], succ=[0x2fb, 0x2ff]
    =================================
    0x2f4: v2f4 = CALLVALUE 
    0x2f6: v2f6 = ISZERO v2f4
    0x2f7: v2f7(0x2ff) = CONST 
    0x2fa: JUMPI v2f7(0x2ff), v2f6

    Begin block 0x2fb
    prev=[0x2f3], succ=[]
    =================================
    0x2fb: v2fb(0x0) = CONST 
    0x2fe: REVERT v2fb(0x0), v2fb(0x0)

    Begin block 0x2ff
    prev=[0x2f3], succ=[0x312, 0x316]
    =================================
    0x301: v301(0xb732) = CONST 
    0x304: v304(0x4) = CONST 
    0x307: v307 = CALLDATASIZE 
    0x308: v308 = SUB v307, v304(0x4)
    0x309: v309(0x60) = CONST 
    0x30c: v30c = LT v308, v309(0x60)
    0x30d: v30d = ISZERO v30c
    0x30e: v30e(0x316) = CONST 
    0x311: JUMPI v30e(0x316), v30d

    Begin block 0x312
    prev=[0x2ff], succ=[]
    =================================
    0x312: v312(0x0) = CONST 
    0x315: REVERT v312(0x0), v312(0x0)

    Begin block 0x316
    prev=[0x2ff], succ=[0xa8f]
    =================================
    0x318: v318(0x1) = CONST 
    0x31a: v31a(0x1) = CONST 
    0x31c: v31c(0xa0) = CONST 
    0x31e: v31e(0x10000000000000000000000000000000000000000) = SHL v31c(0xa0), v31a(0x1)
    0x31f: v31f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v31e(0x10000000000000000000000000000000000000000), v318(0x1)
    0x321: v321 = CALLDATALOAD v304(0x4)
    0x323: v323 = AND v31f(0xffffffffffffffffffffffffffffffffffffffff), v321
    0x325: v325(0x20) = CONST 
    0x328: v328 = ADD v304(0x4), v325(0x20)
    0x329: v329 = CALLDATALOAD v328
    0x32c: v32c = AND v31f(0xffffffffffffffffffffffffffffffffffffffff), v329
    0x32e: v32e(0x40) = CONST 
    0x330: v330 = ADD v32e(0x40), v304(0x4)
    0x331: v331 = CALLDATALOAD v330
    0x332: v332(0xa8f) = CONST 
    0x335: JUMP v332(0xa8f)

    Begin block 0xa8f
    prev=[0x316], succ=[0xa98]
    =================================
    0xa90: va90(0xa98) = CONST 
    0xa93: va93 = CALLER 
    0xa94: va94(0xe09) = CONST 
    0xa97: va97_0 = CALLPRIVATE va94(0xe09), va93, va90(0xa98)

    Begin block 0xa98
    prev=[0xa8f], succ=[0xa9d, 0xad7]
    =================================
    0xa99: va99(0xad7) = CONST 
    0xa9c: JUMPI va99(0xad7), va97_0

    Begin block 0xa9d
    prev=[0xa98], succ=[]
    =================================
    0xa9d: va9d(0x40) = CONST 
    0xaa0: vaa0 = MLOAD va9d(0x40)
    0xaa1: vaa1(0x461bcd) = CONST 
    0xaa5: vaa5(0xe5) = CONST 
    0xaa7: vaa7(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vaa5(0xe5), vaa1(0x461bcd)
    0xaa9: MSTORE vaa0, vaa7(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xaaa: vaaa(0x20) = CONST 
    0xaac: vaac(0x4) = CONST 
    0xaaf: vaaf = ADD vaa0, vaac(0x4)
    0xab0: MSTORE vaaf, vaaa(0x20)
    0xab1: vab1(0x16) = CONST 
    0xab3: vab3(0x24) = CONST 
    0xab6: vab6 = ADD vaa0, vab3(0x24)
    0xab7: MSTORE vab6, vab1(0x16)
    0xab8: vab8(0x0) = CONST 
    0xabb: vabb = MLOAD vab8(0x0)
    0xabc: vabc(0x20) = CONST 
    0xabe: vabe(0x1362) = CONST 
    0xac6: MSTORE vab8(0x0), vabb
    0xac7: vac7(0x44) = CONST 
    0xaca: vaca = ADD vaa0, vac7(0x44)
    0xacb: MSTORE vaca, v3b8d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000)
    0xacd: vacd = MLOAD va9d(0x40)
    0xad1: vad1 = SUB vaa0, vacd
    0xad2: vad2(0x64) = CONST 
    0xad4: vad4 = ADD vad2(0x64), vad1
    0xad6: REVERT vacd, vad4
    0x3b8d6: v3b8d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000) = CONST 

    Begin block 0xad7
    prev=[0xa98], succ=[0xae2]
    =================================
    0xad8: vad8(0xae2) = CONST 
    0xade: vade(0x1026) = CONST 
    0xae1: CALLPRIVATE vade(0x1026), v331, v32c, v323, vad8(0xae2)

    Begin block 0xae2
    prev=[0xad7], succ=[0xb732]
    =================================
    0xae3: vae3(0x40) = CONST 
    0xae6: vae6 = MLOAD vae3(0x40)
    0xae7: vae7(0x1) = CONST 
    0xae9: vae9(0x1) = CONST 
    0xaeb: vaeb(0xa0) = CONST 
    0xaed: vaed(0x10000000000000000000000000000000000000000) = SHL vaeb(0xa0), vae9(0x1)
    0xaee: vaee(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaed(0x10000000000000000000000000000000000000000), vae7(0x1)
    0xaf1: vaf1 = AND v323, vaee(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf3: MSTORE vae6, vaf1
    0xaf5: vaf5 = AND v32c, vaee(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf6: vaf6(0x20) = CONST 
    0xaf9: vaf9 = ADD vae6, vaf6(0x20)
    0xafa: MSTORE vaf9, vaf5
    0xafd: vafd = ADD vae3(0x40), vae6
    0xb00: MSTORE vafd, v331
    0xb02: vb02 = MLOAD vae3(0x40)
    0xb03: vb03(0xf7a40077ff7a04c7e61f6f26fb13774259ddf1b6bce9ecf26a8276cdd3992683) = CONST 
    0xb27: vb27 = SUB vae6, vb02
    0xb28: vb28(0x60) = CONST 
    0xb2a: vb2a = ADD vb28(0x60), vb27
    0xb2c: LOG1 vb02, vb2a, vb03(0xf7a40077ff7a04c7e61f6f26fb13774259ddf1b6bce9ecf26a8276cdd3992683)
    0xb30: JUMP v301(0xb732)

    Begin block 0xb732
    prev=[0xae2], succ=[]
    =================================
    0xb733: STOP 

}

function tknContractAddress()() public {
    Begin block 0x336
    prev=[], succ=[0x33e, 0x342]
    =================================
    0x337: v337 = CALLVALUE 
    0x339: v339 = ISZERO v337
    0x33a: v33a(0x342) = CONST 
    0x33d: JUMPI v33a(0x342), v339

    Begin block 0x33e
    prev=[0x336], succ=[]
    =================================
    0x33e: v33e(0x0) = CONST 
    0x341: REVERT v33e(0x0), v33e(0x0)

    Begin block 0x342
    prev=[0x336], succ=[0xb31]
    =================================
    0x344: v344(0xb753) = CONST 
    0x347: v347(0xb31) = CONST 
    0x34a: JUMP v347(0xb31)

    Begin block 0xb31
    prev=[0x342], succ=[0xb753]
    =================================
    0xb32: vb32(0x3) = CONST 
    0xb34: vb34 = SLOAD vb32(0x3)
    0xb35: vb35(0x1) = CONST 
    0xb37: vb37(0x1) = CONST 
    0xb39: vb39(0xa0) = CONST 
    0xb3b: vb3b(0x10000000000000000000000000000000000000000) = SHL vb39(0xa0), vb37(0x1)
    0xb3c: vb3c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb3b(0x10000000000000000000000000000000000000000), vb35(0x1)
    0xb3d: vb3d = AND vb3c(0xffffffffffffffffffffffffffffffffffffffff), vb34
    0xb3f: JUMP v344(0xb753)

    Begin block 0xb753
    prev=[0xb31], succ=[]
    =================================
    0xb754: vb754(0x40) = CONST 
    0xb757: vb757 = MLOAD vb754(0x40)
    0xb758: vb758(0x1) = CONST 
    0xb75a: vb75a(0x1) = CONST 
    0xb75c: vb75c(0xa0) = CONST 
    0xb75e: vb75e(0x10000000000000000000000000000000000000000) = SHL vb75c(0xa0), vb75a(0x1)
    0xb75f: vb75f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb75e(0x10000000000000000000000000000000000000000), vb758(0x1)
    0xb762: vb762 = AND vb3d, vb75f(0xffffffffffffffffffffffffffffffffffffffff)
    0xb764: MSTORE vb757, vb762
    0xb765: vb765 = MLOAD vb754(0x40)
    0xb769: vb769 = SUB vb757, vb765
    0xb76a: vb76a(0x20) = CONST 
    0xb76c: vb76c = ADD vb76a(0x20), vb769
    0xb76e: RETURN vb765, vb76c

}

function cryptoFloat()() public {
    Begin block 0x34b
    prev=[], succ=[0x353, 0x357]
    =================================
    0x34c: v34c = CALLVALUE 
    0x34e: v34e = ISZERO v34c
    0x34f: v34f(0x357) = CONST 
    0x352: JUMPI v34f(0x357), v34e

    Begin block 0x353
    prev=[0x34b], succ=[]
    =================================
    0x353: v353(0x0) = CONST 
    0x356: REVERT v353(0x0), v353(0x0)

    Begin block 0x357
    prev=[0x34b], succ=[0xb40]
    =================================
    0x359: v359(0xb78e) = CONST 
    0x35c: v35c(0xb40) = CONST 
    0x35f: JUMP v35c(0xb40)

    Begin block 0xb40
    prev=[0x357], succ=[0xb78e]
    =================================
    0xb41: vb41(0x4) = CONST 
    0xb43: vb43 = SLOAD vb41(0x4)
    0xb44: vb44(0x1) = CONST 
    0xb46: vb46(0x1) = CONST 
    0xb48: vb48(0xa0) = CONST 
    0xb4a: vb4a(0x10000000000000000000000000000000000000000) = SHL vb48(0xa0), vb46(0x1)
    0xb4b: vb4b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb4a(0x10000000000000000000000000000000000000000), vb44(0x1)
    0xb4c: vb4c = AND vb4b(0xffffffffffffffffffffffffffffffffffffffff), vb43
    0xb4e: JUMP v359(0xb78e)

    Begin block 0xb78e
    prev=[0xb40], succ=[]
    =================================
    0xb78f: vb78f(0x40) = CONST 
    0xb792: vb792 = MLOAD vb78f(0x40)
    0xb793: vb793(0x1) = CONST 
    0xb795: vb795(0x1) = CONST 
    0xb797: vb797(0xa0) = CONST 
    0xb799: vb799(0x10000000000000000000000000000000000000000) = SHL vb797(0xa0), vb795(0x1)
    0xb79a: vb79a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb799(0x10000000000000000000000000000000000000000), vb793(0x1)
    0xb79d: vb79d = AND vb4c, vb79a(0xffffffffffffffffffffffffffffffffffffffff)
    0xb79f: MSTORE vb792, vb79d
    0xb7a0: vb7a0 = MLOAD vb78f(0x40)
    0xb7a4: vb7a4 = SUB vb792, vb7a0
    0xb7a5: vb7a5(0x20) = CONST 
    0xb7a7: vb7a7 = ADD vb7a5(0x20), vb7a4
    0xb7a9: RETURN vb7a0, vb7a7

}

function licenceAmountScaled()() public {
    Begin block 0x360
    prev=[], succ=[0x368, 0x36c]
    =================================
    0x361: v361 = CALLVALUE 
    0x363: v363 = ISZERO v361
    0x364: v364(0x36c) = CONST 
    0x367: JUMPI v364(0x36c), v363

    Begin block 0x368
    prev=[0x360], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: REVERT v368(0x0), v368(0x0)

    Begin block 0x36c
    prev=[0x360], succ=[0xb4f]
    =================================
    0x36e: v36e(0xb7c9) = CONST 
    0x371: v371(0xb4f) = CONST 
    0x374: JUMP v371(0xb4f)

    Begin block 0xb4f
    prev=[0x36c], succ=[0xb7c9]
    =================================
    0xb50: vb50(0x7) = CONST 
    0xb52: vb52 = SLOAD vb50(0x7)
    0xb54: JUMP v36e(0xb7c9)

    Begin block 0xb7c9
    prev=[0xb4f], succ=[]
    =================================
    0xb7ca: vb7ca(0x40) = CONST 
    0xb7cd: vb7cd = MLOAD vb7ca(0x40)
    0xb7d0: MSTORE vb7cd, vb52
    0xb7d1: vb7d1 = MLOAD vb7ca(0x40)
    0xb7d5: vb7d5 = SUB vb7cd, vb7d1
    0xb7d6: vb7d6(0x20) = CONST 
    0xb7d8: vb7d8 = ADD vb7d6(0x20), vb7d5
    0xb7da: RETURN vb7d1, vb7d8

}

function MAX_AMOUNT_SCALE()() public {
    Begin block 0x375
    prev=[], succ=[0x37d, 0x381]
    =================================
    0x376: v376 = CALLVALUE 
    0x378: v378 = ISZERO v376
    0x379: v379(0x381) = CONST 
    0x37c: JUMPI v379(0x381), v378

    Begin block 0x37d
    prev=[0x375], succ=[]
    =================================
    0x37d: v37d(0x0) = CONST 
    0x380: REVERT v37d(0x0), v37d(0x0)

    Begin block 0x381
    prev=[0x375], succ=[0xb55]
    =================================
    0x383: v383(0xb7fa) = CONST 
    0x386: v386(0xb55) = CONST 
    0x389: JUMP v386(0xb55)

    Begin block 0xb55
    prev=[0x381], succ=[0xb7fa]
    =================================
    0xb56: vb56(0x3e8) = CONST 
    0xb5a: JUMP v383(0xb7fa)

    Begin block 0xb7fa
    prev=[0xb55], succ=[]
    =================================
    0xb7fb: vb7fb(0x40) = CONST 
    0xb7fe: vb7fe = MLOAD vb7fb(0x40)
    0xb801: MSTORE vb7fe, vb56(0x3e8)
    0xb802: vb802 = MLOAD vb7fb(0x40)
    0xb806: vb806 = SUB vb7fe, vb802
    0xb807: vb807(0x20) = CONST 
    0xb809: vb809 = ADD vb807(0x20), vb806
    0xb80b: RETURN vb802, vb809

}

function lockFloat()() public {
    Begin block 0x38a
    prev=[], succ=[0x392, 0x396]
    =================================
    0x38b: v38b = CALLVALUE 
    0x38d: v38d = ISZERO v38b
    0x38e: v38e(0x396) = CONST 
    0x391: JUMPI v38e(0x396), v38d

    Begin block 0x392
    prev=[0x38a], succ=[]
    =================================
    0x392: v392(0x0) = CONST 
    0x395: REVERT v392(0x0), v392(0x0)

    Begin block 0x396
    prev=[0x38a], succ=[0xb5b]
    =================================
    0x398: v398(0xb82b) = CONST 
    0x39b: v39b(0xb5b) = CONST 
    0x39e: JUMP v39b(0xb5b)

    Begin block 0xb5b
    prev=[0x396], succ=[0xb64]
    =================================
    0xb5c: vb5c(0xb64) = CONST 
    0xb5f: vb5f = CALLER 
    0xb60: vb60(0xe09) = CONST 
    0xb63: vb63_0 = CALLPRIVATE vb60(0xe09), vb5f, vb5c(0xb64)

    Begin block 0xb64
    prev=[0xb5b], succ=[0xb69, 0xba3]
    =================================
    0xb65: vb65(0xba3) = CONST 
    0xb68: JUMPI vb65(0xba3), vb63_0

    Begin block 0xb69
    prev=[0xb64], succ=[]
    =================================
    0xb69: vb69(0x40) = CONST 
    0xb6c: vb6c = MLOAD vb69(0x40)
    0xb6d: vb6d(0x461bcd) = CONST 
    0xb71: vb71(0xe5) = CONST 
    0xb73: vb73(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vb71(0xe5), vb6d(0x461bcd)
    0xb75: MSTORE vb6c, vb73(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xb76: vb76(0x20) = CONST 
    0xb78: vb78(0x4) = CONST 
    0xb7b: vb7b = ADD vb6c, vb78(0x4)
    0xb7c: MSTORE vb7b, vb76(0x20)
    0xb7d: vb7d(0x16) = CONST 
    0xb7f: vb7f(0x24) = CONST 
    0xb82: vb82 = ADD vb6c, vb7f(0x24)
    0xb83: MSTORE vb82, vb7d(0x16)
    0xb84: vb84(0x0) = CONST 
    0xb87: vb87 = MLOAD vb84(0x0)
    0xb88: vb88(0x20) = CONST 
    0xb8a: vb8a(0x1362) = CONST 
    0xb92: MSTORE vb84(0x0), vb87
    0xb93: vb93(0x44) = CONST 
    0xb96: vb96 = ADD vb6c, vb93(0x44)
    0xb97: MSTORE vb96, v3ccd6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000)
    0xb99: vb99 = MLOAD vb69(0x40)
    0xb9d: vb9d = SUB vb6c, vb99
    0xb9e: vb9e(0x64) = CONST 
    0xba0: vba0 = ADD vb9e(0x64), vb9d
    0xba2: REVERT vb99, vba0
    0x3ccd6: v3ccd6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000) = CONST 

    Begin block 0xba3
    prev=[0xb64], succ=[0xb82b]
    =================================
    0xba4: vba4(0x6) = CONST 
    0xba7: vba7 = SLOAD vba4(0x6)
    0xba8: vba8(0xff) = CONST 
    0xbaa: vbaa(0xa0) = CONST 
    0xbac: vbac(0xff0000000000000000000000000000000000000000) = SHL vbaa(0xa0), vba8(0xff)
    0xbad: vbad(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT vbac(0xff0000000000000000000000000000000000000000)
    0xbae: vbae = AND vbad(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), vba7
    0xbaf: vbaf(0x1) = CONST 
    0xbb1: vbb1(0xa0) = CONST 
    0xbb3: vbb3(0x10000000000000000000000000000000000000000) = SHL vbb1(0xa0), vbaf(0x1)
    0xbb4: vbb4 = OR vbb3(0x10000000000000000000000000000000000000000), vbae
    0xbb6: SSTORE vba4(0x6), vbb4
    0xbb7: JUMP v398(0xb82b)

    Begin block 0xb82b
    prev=[0xba3], succ=[]
    =================================
    0xb82c: STOP 

}

function updateFloat(address)() public {
    Begin block 0x39f
    prev=[], succ=[0x3a7, 0x3ab]
    =================================
    0x3a0: v3a0 = CALLVALUE 
    0x3a2: v3a2 = ISZERO v3a0
    0x3a3: v3a3(0x3ab) = CONST 
    0x3a6: JUMPI v3a3(0x3ab), v3a2

    Begin block 0x3a7
    prev=[0x39f], succ=[]
    =================================
    0x3a7: v3a7(0x0) = CONST 
    0x3aa: REVERT v3a7(0x0), v3a7(0x0)

    Begin block 0x3ab
    prev=[0x39f], succ=[0x3be, 0x3c2]
    =================================
    0x3ad: v3ad(0xb84c) = CONST 
    0x3b0: v3b0(0x4) = CONST 
    0x3b3: v3b3 = CALLDATASIZE 
    0x3b4: v3b4 = SUB v3b3, v3b0(0x4)
    0x3b5: v3b5(0x20) = CONST 
    0x3b8: v3b8 = LT v3b4, v3b5(0x20)
    0x3b9: v3b9 = ISZERO v3b8
    0x3ba: v3ba(0x3c2) = CONST 
    0x3bd: JUMPI v3ba(0x3c2), v3b9

    Begin block 0x3be
    prev=[0x3ab], succ=[]
    =================================
    0x3be: v3be(0x0) = CONST 
    0x3c1: REVERT v3be(0x0), v3be(0x0)

    Begin block 0x3c2
    prev=[0x3ab], succ=[0xbb8]
    =================================
    0x3c4: v3c4 = CALLDATALOAD v3b0(0x4)
    0x3c5: v3c5(0x1) = CONST 
    0x3c7: v3c7(0x1) = CONST 
    0x3c9: v3c9(0xa0) = CONST 
    0x3cb: v3cb(0x10000000000000000000000000000000000000000) = SHL v3c9(0xa0), v3c7(0x1)
    0x3cc: v3cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cb(0x10000000000000000000000000000000000000000), v3c5(0x1)
    0x3cd: v3cd = AND v3cc(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0x3ce: v3ce(0xbb8) = CONST 
    0x3d1: JUMP v3ce(0xbb8)

    Begin block 0xbb8
    prev=[0x3c2], succ=[0xbc1]
    =================================
    0xbb9: vbb9(0xbc1) = CONST 
    0xbbc: vbbc = CALLER 
    0xbbd: vbbd(0xe09) = CONST 
    0xbc0: vbc0_0 = CALLPRIVATE vbbd(0xe09), vbbc, vbb9(0xbc1)

    Begin block 0xbc1
    prev=[0xbb8], succ=[0xbc6, 0xc00]
    =================================
    0xbc2: vbc2(0xc00) = CONST 
    0xbc5: JUMPI vbc2(0xc00), vbc0_0

    Begin block 0xbc6
    prev=[0xbc1], succ=[]
    =================================
    0xbc6: vbc6(0x40) = CONST 
    0xbc9: vbc9 = MLOAD vbc6(0x40)
    0xbca: vbca(0x461bcd) = CONST 
    0xbce: vbce(0xe5) = CONST 
    0xbd0: vbd0(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vbce(0xe5), vbca(0x461bcd)
    0xbd2: MSTORE vbc9, vbd0(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xbd3: vbd3(0x20) = CONST 
    0xbd5: vbd5(0x4) = CONST 
    0xbd8: vbd8 = ADD vbc9, vbd5(0x4)
    0xbd9: MSTORE vbd8, vbd3(0x20)
    0xbda: vbda(0x16) = CONST 
    0xbdc: vbdc(0x24) = CONST 
    0xbdf: vbdf = ADD vbc9, vbdc(0x24)
    0xbe0: MSTORE vbdf, vbda(0x16)
    0xbe1: vbe1(0x0) = CONST 
    0xbe4: vbe4 = MLOAD vbe1(0x0)
    0xbe5: vbe5(0x20) = CONST 
    0xbe7: vbe7(0x1362) = CONST 
    0xbef: MSTORE vbe1(0x0), vbe4
    0xbf0: vbf0(0x44) = CONST 
    0xbf3: vbf3 = ADD vbc9, vbf0(0x44)
    0xbf4: MSTORE vbf3, v3e0d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000)
    0xbf6: vbf6 = MLOAD vbc6(0x40)
    0xbfa: vbfa = SUB vbc9, vbf6
    0xbfb: vbfb(0x64) = CONST 
    0xbfd: vbfd = ADD vbfb(0x64), vbfa
    0xbff: REVERT vbf6, vbfd
    0x3e0d6: v3e0d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000) = CONST 

    Begin block 0xc00
    prev=[0xbc1], succ=[0xc08]
    =================================
    0xc01: vc01(0xc08) = CONST 
    0xc04: vc04(0xa7f) = CONST 
    0xc07: vc07_0 = CALLPRIVATE vc04(0xa7f), vc01(0xc08)

    Begin block 0xc08
    prev=[0xc00], succ=[0xc0e, 0xc4c]
    =================================
    0xc09: vc09 = ISZERO vc07_0
    0xc0a: vc0a(0xc4c) = CONST 
    0xc0d: JUMPI vc0a(0xc4c), vc09

    Begin block 0xc0e
    prev=[0xc08], succ=[]
    =================================
    0xc0e: vc0e(0x40) = CONST 
    0xc11: vc11 = MLOAD vc0e(0x40)
    0xc12: vc12(0x461bcd) = CONST 
    0xc16: vc16(0xe5) = CONST 
    0xc18: vc18(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vc16(0xe5), vc12(0x461bcd)
    0xc1a: MSTORE vc11, vc18(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xc1b: vc1b(0x20) = CONST 
    0xc1d: vc1d(0x4) = CONST 
    0xc20: vc20 = ADD vc11, vc1d(0x4)
    0xc21: MSTORE vc20, vc1b(0x20)
    0xc22: vc22(0xf) = CONST 
    0xc24: vc24(0x24) = CONST 
    0xc27: vc27 = ADD vc11, vc24(0x24)
    0xc28: MSTORE vc27, vc22(0xf)
    0xc29: vc29(0x199b1bd85d081a5cc81b1bd8dad959) = CONST 
    0xc39: vc39(0x8a) = CONST 
    0xc3b: vc3b(0x666c6f6174206973206c6f636b65640000000000000000000000000000000000) = SHL vc39(0x8a), vc29(0x199b1bd85d081a5cc81b1bd8dad959)
    0xc3c: vc3c(0x44) = CONST 
    0xc3f: vc3f = ADD vc11, vc3c(0x44)
    0xc40: MSTORE vc3f, vc3b(0x666c6f6174206973206c6f636b65640000000000000000000000000000000000)
    0xc42: vc42 = MLOAD vc0e(0x40)
    0xc46: vc46 = SUB vc11, vc42
    0xc47: vc47(0x64) = CONST 
    0xc49: vc49 = ADD vc47(0x64), vc46
    0xc4b: REVERT vc42, vc49

    Begin block 0xc4c
    prev=[0xc08], succ=[0xb84c]
    =================================
    0xc4d: vc4d(0x4) = CONST 
    0xc50: vc50 = SLOAD vc4d(0x4)
    0xc51: vc51(0x1) = CONST 
    0xc53: vc53(0x1) = CONST 
    0xc55: vc55(0xa0) = CONST 
    0xc57: vc57(0x10000000000000000000000000000000000000000) = SHL vc55(0xa0), vc53(0x1)
    0xc58: vc58(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc57(0x10000000000000000000000000000000000000000), vc51(0x1)
    0xc5a: vc5a = AND v3cd, vc58(0xffffffffffffffffffffffffffffffffffffffff)
    0xc5b: vc5b(0x1) = CONST 
    0xc5d: vc5d(0x1) = CONST 
    0xc5f: vc5f(0xa0) = CONST 
    0xc61: vc61(0x10000000000000000000000000000000000000000) = SHL vc5f(0xa0), vc5d(0x1)
    0xc62: vc62(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc61(0x10000000000000000000000000000000000000000), vc5b(0x1)
    0xc63: vc63(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc62(0xffffffffffffffffffffffffffffffffffffffff)
    0xc66: vc66 = AND vc50, vc63(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xc68: vc68 = OR vc5a, vc66
    0xc6b: SSTORE vc4d(0x4), vc68
    0xc6c: vc6c(0x40) = CONST 
    0xc6f: vc6f = MLOAD vc6c(0x40)
    0xc72: MSTORE vc6f, vc5a
    0xc73: vc73 = MLOAD vc6c(0x40)
    0xc74: vc74(0x9af2841b0db134bda87280e2a9cababb156f95023c87023d708a677d61b4b6d8) = CONST 
    0xc98: vc98 = SUB vc6f, vc73
    0xc99: vc99(0x20) = CONST 
    0xc9b: vc9b = ADD vc99(0x20), vc98
    0xc9d: LOG1 vc73, vc9b, vc74(0x9af2841b0db134bda87280e2a9cababb156f95023c87023d708a677d61b4b6d8)
    0xc9f: JUMP v3ad(0xb84c)

    Begin block 0xb84c
    prev=[0xc4c], succ=[]
    =================================
    0xb84d: STOP 

}

function lockHolder()() public {
    Begin block 0x3d2
    prev=[], succ=[0x3da, 0x3de]
    =================================
    0x3d3: v3d3 = CALLVALUE 
    0x3d5: v3d5 = ISZERO v3d3
    0x3d6: v3d6(0x3de) = CONST 
    0x3d9: JUMPI v3d6(0x3de), v3d5

    Begin block 0x3da
    prev=[0x3d2], succ=[]
    =================================
    0x3da: v3da(0x0) = CONST 
    0x3dd: REVERT v3da(0x0), v3da(0x0)

    Begin block 0x3de
    prev=[0x3d2], succ=[0xca0]
    =================================
    0x3e0: v3e0(0xb86d) = CONST 
    0x3e3: v3e3(0xca0) = CONST 
    0x3e6: JUMP v3e3(0xca0)

    Begin block 0xca0
    prev=[0x3de], succ=[0xca9]
    =================================
    0xca1: vca1(0xca9) = CONST 
    0xca4: vca4 = CALLER 
    0xca5: vca5(0xe09) = CONST 
    0xca8: vca8_0 = CALLPRIVATE vca5(0xe09), vca4, vca1(0xca9)

    Begin block 0xca9
    prev=[0xca0], succ=[0xcae, 0xce8]
    =================================
    0xcaa: vcaa(0xce8) = CONST 
    0xcad: JUMPI vcaa(0xce8), vca8_0

    Begin block 0xcae
    prev=[0xca9], succ=[]
    =================================
    0xcae: vcae(0x40) = CONST 
    0xcb1: vcb1 = MLOAD vcae(0x40)
    0xcb2: vcb2(0x461bcd) = CONST 
    0xcb6: vcb6(0xe5) = CONST 
    0xcb8: vcb8(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vcb6(0xe5), vcb2(0x461bcd)
    0xcba: MSTORE vcb1, vcb8(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xcbb: vcbb(0x20) = CONST 
    0xcbd: vcbd(0x4) = CONST 
    0xcc0: vcc0 = ADD vcb1, vcbd(0x4)
    0xcc1: MSTORE vcc0, vcbb(0x20)
    0xcc2: vcc2(0x16) = CONST 
    0xcc4: vcc4(0x24) = CONST 
    0xcc7: vcc7 = ADD vcb1, vcc4(0x24)
    0xcc8: MSTORE vcc7, vcc2(0x16)
    0xcc9: vcc9(0x0) = CONST 
    0xccc: vccc = MLOAD vcc9(0x0)
    0xccd: vccd(0x20) = CONST 
    0xccf: vccf(0x1362) = CONST 
    0xcd7: MSTORE vcc9(0x0), vccc
    0xcd8: vcd8(0x44) = CONST 
    0xcdb: vcdb = ADD vcb1, vcd8(0x44)
    0xcdc: MSTORE vcdb, v3f4d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000)
    0xcde: vcde = MLOAD vcae(0x40)
    0xce2: vce2 = SUB vcb1, vcde
    0xce3: vce3(0x64) = CONST 
    0xce5: vce5 = ADD vce3(0x64), vce2
    0xce7: REVERT vcde, vce5
    0x3f4d6: v3f4d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000) = CONST 

    Begin block 0xce8
    prev=[0xca9], succ=[0xb86d]
    =================================
    0xce9: vce9(0x6) = CONST 
    0xcec: vcec = SLOAD vce9(0x6)
    0xced: vced(0xff) = CONST 
    0xcef: vcef(0xa8) = CONST 
    0xcf1: vcf1(0xff000000000000000000000000000000000000000000) = SHL vcef(0xa8), vced(0xff)
    0xcf2: vcf2(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff) = NOT vcf1(0xff000000000000000000000000000000000000000000)
    0xcf3: vcf3 = AND vcf2(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff), vcec
    0xcf4: vcf4(0x1) = CONST 
    0xcf6: vcf6(0xa8) = CONST 
    0xcf8: vcf8(0x1000000000000000000000000000000000000000000) = SHL vcf6(0xa8), vcf4(0x1)
    0xcf9: vcf9 = OR vcf8(0x1000000000000000000000000000000000000000000), vcf3
    0xcfb: SSTORE vce9(0x6), vcf9
    0xcfc: JUMP v3e0(0xb86d)

    Begin block 0xb86d
    prev=[0xce8], succ=[]
    =================================
    0xb86e: STOP 

}

function controllerNode()() public {
    Begin block 0x3e7
    prev=[], succ=[0x3ef, 0x3f3]
    =================================
    0x3e8: v3e8 = CALLVALUE 
    0x3ea: v3ea = ISZERO v3e8
    0x3eb: v3eb(0x3f3) = CONST 
    0x3ee: JUMPI v3eb(0x3f3), v3ea

    Begin block 0x3ef
    prev=[0x3e7], succ=[]
    =================================
    0x3ef: v3ef(0x0) = CONST 
    0x3f2: REVERT v3ef(0x0), v3ef(0x0)

    Begin block 0x3f3
    prev=[0x3e7], succ=[0xcfd]
    =================================
    0x3f5: v3f5(0xb88e) = CONST 
    0x3f8: v3f8(0xcfd) = CONST 
    0x3fb: JUMP v3f8(0xcfd)

    Begin block 0xcfd
    prev=[0x3f3], succ=[0xb88e]
    =================================
    0xcfe: vcfe(0x2) = CONST 
    0xd00: vd00 = SLOAD vcfe(0x2)
    0xd02: JUMP v3f5(0xb88e)

    Begin block 0xb88e
    prev=[0xcfd], succ=[]
    =================================
    0xb88f: vb88f(0x40) = CONST 
    0xb892: vb892 = MLOAD vb88f(0x40)
    0xb895: MSTORE vb892, vd00
    0xb896: vb896 = MLOAD vb88f(0x40)
    0xb89a: vb89a = SUB vb892, vb896
    0xb89b: vb89b(0x20) = CONST 
    0xb89d: vb89d = ADD vb89b(0x20), vb89a
    0xb89f: RETURN vb896, vb89d

}

function licenceDAOLocked()() public {
    Begin block 0x3fc
    prev=[], succ=[0x404, 0x408]
    =================================
    0x3fd: v3fd = CALLVALUE 
    0x3ff: v3ff = ISZERO v3fd
    0x400: v400(0x408) = CONST 
    0x403: JUMPI v400(0x408), v3ff

    Begin block 0x404
    prev=[0x3fc], succ=[]
    =================================
    0x404: v404(0x0) = CONST 
    0x407: REVERT v404(0x0), v404(0x0)

    Begin block 0x408
    prev=[0x3fc], succ=[0xb8bf]
    =================================
    0x40a: v40a(0xb8bf) = CONST 
    0x40d: v40d(0xd03) = CONST 
    0x410: v410_0 = CALLPRIVATE v40d(0xd03), v40a(0xb8bf)

    Begin block 0xb8bf
    prev=[0x408], succ=[]
    =================================
    0xb8c0: vb8c0(0x40) = CONST 
    0xb8c3: vb8c3 = MLOAD vb8c0(0x40)
    0xb8c5: vb8c5 = ISZERO v410_0
    0xb8c6: vb8c6 = ISZERO vb8c5
    0xb8c8: MSTORE vb8c3, vb8c6
    0xb8c9: vb8c9 = MLOAD vb8c0(0x40)
    0xb8cd: vb8cd = SUB vb8c3, vb8c9
    0xb8ce: vb8ce(0x20) = CONST 
    0xb8d0: vb8d0 = ADD vb8ce(0x20), vb8cd
    0xb8d2: RETURN vb8c9, vb8d0

}

function updateLicenceDAO(address)() public {
    Begin block 0x411
    prev=[], succ=[0x419, 0x41d]
    =================================
    0x412: v412 = CALLVALUE 
    0x414: v414 = ISZERO v412
    0x415: v415(0x41d) = CONST 
    0x418: JUMPI v415(0x41d), v414

    Begin block 0x419
    prev=[0x411], succ=[]
    =================================
    0x419: v419(0x0) = CONST 
    0x41c: REVERT v419(0x0), v419(0x0)

    Begin block 0x41d
    prev=[0x411], succ=[0x430, 0x434]
    =================================
    0x41f: v41f(0xb8f2) = CONST 
    0x422: v422(0x4) = CONST 
    0x425: v425 = CALLDATASIZE 
    0x426: v426 = SUB v425, v422(0x4)
    0x427: v427(0x20) = CONST 
    0x42a: v42a = LT v426, v427(0x20)
    0x42b: v42b = ISZERO v42a
    0x42c: v42c(0x434) = CONST 
    0x42f: JUMPI v42c(0x434), v42b

    Begin block 0x430
    prev=[0x41d], succ=[]
    =================================
    0x430: v430(0x0) = CONST 
    0x433: REVERT v430(0x0), v430(0x0)

    Begin block 0x434
    prev=[0x41d], succ=[0xd13]
    =================================
    0x436: v436 = CALLDATALOAD v422(0x4)
    0x437: v437(0x1) = CONST 
    0x439: v439(0x1) = CONST 
    0x43b: v43b(0xa0) = CONST 
    0x43d: v43d(0x10000000000000000000000000000000000000000) = SHL v43b(0xa0), v439(0x1)
    0x43e: v43e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v43d(0x10000000000000000000000000000000000000000), v437(0x1)
    0x43f: v43f = AND v43e(0xffffffffffffffffffffffffffffffffffffffff), v436
    0x440: v440(0xd13) = CONST 
    0x443: JUMP v440(0xd13)

    Begin block 0xd13
    prev=[0x434], succ=[0xd1c]
    =================================
    0xd14: vd14(0xd1c) = CONST 
    0xd17: vd17 = CALLER 
    0xd18: vd18(0xe09) = CONST 
    0xd1b: vd1b_0 = CALLPRIVATE vd18(0xe09), vd17, vd14(0xd1c)

    Begin block 0xd1c
    prev=[0xd13], succ=[0xd21, 0xd5b]
    =================================
    0xd1d: vd1d(0xd5b) = CONST 
    0xd20: JUMPI vd1d(0xd5b), vd1b_0

    Begin block 0xd21
    prev=[0xd1c], succ=[]
    =================================
    0xd21: vd21(0x40) = CONST 
    0xd24: vd24 = MLOAD vd21(0x40)
    0xd25: vd25(0x461bcd) = CONST 
    0xd29: vd29(0xe5) = CONST 
    0xd2b: vd2b(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vd29(0xe5), vd25(0x461bcd)
    0xd2d: MSTORE vd24, vd2b(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xd2e: vd2e(0x20) = CONST 
    0xd30: vd30(0x4) = CONST 
    0xd33: vd33 = ADD vd24, vd30(0x4)
    0xd34: MSTORE vd33, vd2e(0x20)
    0xd35: vd35(0x16) = CONST 
    0xd37: vd37(0x24) = CONST 
    0xd3a: vd3a = ADD vd24, vd37(0x24)
    0xd3b: MSTORE vd3a, vd35(0x16)
    0xd3c: vd3c(0x0) = CONST 
    0xd3f: vd3f = MLOAD vd3c(0x0)
    0xd40: vd40(0x20) = CONST 
    0xd42: vd42(0x1362) = CONST 
    0xd4a: MSTORE vd3c(0x0), vd3f
    0xd4b: vd4b(0x44) = CONST 
    0xd4e: vd4e = ADD vd24, vd4b(0x44)
    0xd4f: MSTORE vd4e, v408d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000)
    0xd51: vd51 = MLOAD vd21(0x40)
    0xd55: vd55 = SUB vd24, vd51
    0xd56: vd56(0x64) = CONST 
    0xd58: vd58 = ADD vd56(0x64), vd55
    0xd5a: REVERT vd51, vd58
    0x408d6: v408d6(0x73656e646572206973206e6f7420616e2061646d696e00000000000000000000) = CONST 

    Begin block 0xd5b
    prev=[0xd1c], succ=[0xd63]
    =================================
    0xd5c: vd5c(0xd63) = CONST 
    0xd5f: vd5f(0xd03) = CONST 
    0xd62: vd62_0 = CALLPRIVATE vd5f(0xd03), vd5c(0xd63)

    Begin block 0xd63
    prev=[0xd5b], succ=[0xd69, 0xda5]
    =================================
    0xd64: vd64 = ISZERO vd62_0
    0xd65: vd65(0xda5) = CONST 
    0xd68: JUMPI vd65(0xda5), vd64

    Begin block 0xd69
    prev=[0xd63], succ=[]
    =================================
    0xd69: vd69(0x40) = CONST 
    0xd6c: vd6c = MLOAD vd69(0x40)
    0xd6d: vd6d(0x461bcd) = CONST 
    0xd71: vd71(0xe5) = CONST 
    0xd73: vd73(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vd71(0xe5), vd6d(0x461bcd)
    0xd75: MSTORE vd6c, vd73(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xd76: vd76(0x20) = CONST 
    0xd78: vd78(0x4) = CONST 
    0xd7b: vd7b = ADD vd6c, vd78(0x4)
    0xd7c: MSTORE vd7b, vd76(0x20)
    0xd7d: vd7d(0xd) = CONST 
    0xd7f: vd7f(0x24) = CONST 
    0xd82: vd82 = ADD vd6c, vd7f(0x24)
    0xd83: MSTORE vd82, vd7d(0xd)
    0xd84: vd84(0x111053c81a5cc81b1bd8dad959) = CONST 
    0xd92: vd92(0x9a) = CONST 
    0xd94: vd94(0x44414f206973206c6f636b656400000000000000000000000000000000000000) = SHL vd92(0x9a), vd84(0x111053c81a5cc81b1bd8dad959)
    0xd95: vd95(0x44) = CONST 
    0xd98: vd98 = ADD vd6c, vd95(0x44)
    0xd99: MSTORE vd98, vd94(0x44414f206973206c6f636b656400000000000000000000000000000000000000)
    0xd9b: vd9b = MLOAD vd69(0x40)
    0xd9f: vd9f = SUB vd6c, vd9b
    0xda0: vda0(0x64) = CONST 
    0xda2: vda2 = ADD vda0(0x64), vd9f
    0xda4: REVERT vd9b, vda2

    Begin block 0xda5
    prev=[0xd63], succ=[0xb8f2]
    =================================
    0xda6: vda6(0x6) = CONST 
    0xda9: vda9 = SLOAD vda6(0x6)
    0xdaa: vdaa(0x1) = CONST 
    0xdac: vdac(0x1) = CONST 
    0xdae: vdae(0xa0) = CONST 
    0xdb0: vdb0(0x10000000000000000000000000000000000000000) = SHL vdae(0xa0), vdac(0x1)
    0xdb1: vdb1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdb0(0x10000000000000000000000000000000000000000), vdaa(0x1)
    0xdb3: vdb3 = AND v43f, vdb1(0xffffffffffffffffffffffffffffffffffffffff)
    0xdb4: vdb4(0x1) = CONST 
    0xdb6: vdb6(0x1) = CONST 
    0xdb8: vdb8(0xa0) = CONST 
    0xdba: vdba(0x10000000000000000000000000000000000000000) = SHL vdb8(0xa0), vdb6(0x1)
    0xdbb: vdbb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdba(0x10000000000000000000000000000000000000000), vdb4(0x1)
    0xdbc: vdbc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vdbb(0xffffffffffffffffffffffffffffffffffffffff)
    0xdbf: vdbf = AND vda9, vdbc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xdc1: vdc1 = OR vdb3, vdbf
    0xdc4: SSTORE vda6(0x6), vdc1
    0xdc5: vdc5(0x40) = CONST 
    0xdc8: vdc8 = MLOAD vdc5(0x40)
    0xdcb: MSTORE vdc8, vdb3
    0xdcc: vdcc = MLOAD vdc5(0x40)
    0xdcd: vdcd(0xd32c17b277c7e87842861153d758814a267634f4308ec2461f88756df7dd7068) = CONST 
    0xdf1: vdf1 = SUB vdc8, vdcc
    0xdf2: vdf2(0x20) = CONST 
    0xdf4: vdf4 = ADD vdf2(0x20), vdf1
    0xdf6: LOG1 vdcc, vdf4, vdcd(0xd32c17b277c7e87842861153d758814a267634f4308ec2461f88756df7dd7068)
    0xdf8: JUMP v41f(0xb8f2)

    Begin block 0xb8f2
    prev=[0xda5], succ=[]
    =================================
    0xb8f3: STOP 

}

function holderLocked()() public {
    Begin block 0x444
    prev=[], succ=[0x44c, 0x450]
    =================================
    0x445: v445 = CALLVALUE 
    0x447: v447 = ISZERO v445
    0x448: v448(0x450) = CONST 
    0x44b: JUMPI v448(0x450), v447

    Begin block 0x44c
    prev=[0x444], succ=[]
    =================================
    0x44c: v44c(0x0) = CONST 
    0x44f: REVERT v44c(0x0), v44c(0x0)

    Begin block 0x450
    prev=[0x444], succ=[0xb913]
    =================================
    0x452: v452(0xb913) = CONST 
    0x455: v455(0xdf9) = CONST 
    0x458: v458_0 = CALLPRIVATE v455(0xdf9), v452(0xb913)

    Begin block 0xb913
    prev=[0x450], succ=[]
    =================================
    0xb914: vb914(0x40) = CONST 
    0xb917: vb917 = MLOAD vb914(0x40)
    0xb919: vb919 = ISZERO v458_0
    0xb91a: vb91a = ISZERO vb919
    0xb91c: MSTORE vb917, vb91a
    0xb91d: vb91d = MLOAD vb914(0x40)
    0xb921: vb921 = SUB vb917, vb91d
    0xb922: vb922(0x20) = CONST 
    0xb924: vb924 = ADD vb922(0x20), vb921
    0xb926: RETURN vb91d, vb924

}

function 0xa6f(va6farg0) private {
    Begin block 0xa6f
    prev=[], succ=[]
    =================================
    0xa70: va70(0x6) = CONST 
    0xa72: va72 = SLOAD va70(0x6)
    0xa73: va73(0x1) = CONST 
    0xa75: va75(0xb8) = CONST 
    0xa77: va77(0x10000000000000000000000000000000000000000000000) = SHL va75(0xb8), va73(0x1)
    0xa79: va79 = DIV va72, va77(0x10000000000000000000000000000000000000000000000)
    0xa7a: va7a(0xff) = CONST 
    0xa7c: va7c = AND va7a(0xff), va79
    0xa7e: RETURNPRIVATE va6farg0, va7c

}

function 0xa7f(va7farg0) private {
    Begin block 0xa7f
    prev=[], succ=[]
    =================================
    0xa80: va80(0x6) = CONST 
    0xa82: va82 = SLOAD va80(0x6)
    0xa83: va83(0x1) = CONST 
    0xa85: va85(0xa0) = CONST 
    0xa87: va87(0x10000000000000000000000000000000000000000) = SHL va85(0xa0), va83(0x1)
    0xa89: va89 = DIV va82, va87(0x10000000000000000000000000000000000000000)
    0xa8a: va8a(0xff) = CONST 
    0xa8c: va8c = AND va8a(0xff), va89
    0xa8e: RETURNPRIVATE va7farg0, va8c

}

function fallback()() public {
    Begin block 0xb4a0
    prev=[], succ=[]
    =================================
    0xb4a1: STOP 

}

function 0xd03(vd03arg0) private {
    Begin block 0xd03
    prev=[], succ=[]
    =================================
    0xd04: vd04(0x6) = CONST 
    0xd06: vd06 = SLOAD vd04(0x6)
    0xd07: vd07(0x1) = CONST 
    0xd09: vd09(0xb0) = CONST 
    0xd0b: vd0b(0x100000000000000000000000000000000000000000000) = SHL vd09(0xb0), vd07(0x1)
    0xd0d: vd0d = DIV vd06, vd0b(0x100000000000000000000000000000000000000000000)
    0xd0e: vd0e(0xff) = CONST 
    0xd10: vd10 = AND vd0e(0xff), vd0d
    0xd12: RETURNPRIVATE vd03arg0, vd10

}

function 0xdf9(vdf9arg0) private {
    Begin block 0xdf9
    prev=[], succ=[]
    =================================
    0xdfa: vdfa(0x6) = CONST 
    0xdfc: vdfc = SLOAD vdfa(0x6)
    0xdfd: vdfd(0x1) = CONST 
    0xdff: vdff(0xa8) = CONST 
    0xe01: ve01(0x1000000000000000000000000000000000000000000) = SHL vdff(0xa8), vdfd(0x1)
    0xe03: ve03 = DIV vdfc, ve01(0x1000000000000000000000000000000000000000000)
    0xe04: ve04(0xff) = CONST 
    0xe06: ve06 = AND ve04(0xff), ve03
    0xe08: RETURNPRIVATE vdf9arg0, ve06

}

function 0xe09(ve09arg0, ve09arg1) private {
    Begin block 0xe09
    prev=[], succ=[0xe16]
    =================================
    0xe0a: ve0a(0x0) = CONST 
    0xe0c: ve0c(0xe16) = CONST 
    0xe0f: ve0f(0x2) = CONST 
    0xe11: ve11 = SLOAD ve0f(0x2)
    0xe12: ve12(0x108f) = CONST 
    0xe15: ve15_0 = CALLPRIVATE ve12(0x108f), ve11, ve0c(0xe16)

    Begin block 0xe16
    prev=[0xe09], succ=[0xe67, 0xe6b0xe09]
    =================================
    0xe17: ve17(0x1) = CONST 
    0xe19: ve19(0x1) = CONST 
    0xe1b: ve1b(0xa0) = CONST 
    0xe1d: ve1d(0x10000000000000000000000000000000000000000) = SHL ve1b(0xa0), ve19(0x1)
    0xe1e: ve1e(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve1d(0x10000000000000000000000000000000000000000), ve17(0x1)
    0xe1f: ve1f = AND ve1e(0xffffffffffffffffffffffffffffffffffffffff), ve15_0
    0xe20: ve20(0x24d7806c) = CONST 
    0xe26: ve26(0x40) = CONST 
    0xe28: ve28 = MLOAD ve26(0x40)
    0xe2a: ve2a(0xffffffff) = CONST 
    0xe2f: ve2f(0x24d7806c) = AND ve2a(0xffffffff), ve20(0x24d7806c)
    0xe30: ve30(0xe0) = CONST 
    0xe32: ve32(0x24d7806c00000000000000000000000000000000000000000000000000000000) = SHL ve30(0xe0), ve2f(0x24d7806c)
    0xe34: MSTORE ve28, ve32(0x24d7806c00000000000000000000000000000000000000000000000000000000)
    0xe35: ve35(0x4) = CONST 
    0xe37: ve37 = ADD ve35(0x4), ve28
    0xe3a: ve3a(0x1) = CONST 
    0xe3c: ve3c(0x1) = CONST 
    0xe3e: ve3e(0xa0) = CONST 
    0xe40: ve40(0x10000000000000000000000000000000000000000) = SHL ve3e(0xa0), ve3c(0x1)
    0xe41: ve41(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve40(0x10000000000000000000000000000000000000000), ve3a(0x1)
    0xe42: ve42 = AND ve41(0xffffffffffffffffffffffffffffffffffffffff), ve09arg0
    0xe43: ve43(0x1) = CONST 
    0xe45: ve45(0x1) = CONST 
    0xe47: ve47(0xa0) = CONST 
    0xe49: ve49(0x10000000000000000000000000000000000000000) = SHL ve47(0xa0), ve45(0x1)
    0xe4a: ve4a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve49(0x10000000000000000000000000000000000000000), ve43(0x1)
    0xe4b: ve4b = AND ve4a(0xffffffffffffffffffffffffffffffffffffffff), ve42
    0xe4d: MSTORE ve37, ve4b
    0xe4e: ve4e(0x20) = CONST 
    0xe50: ve50 = ADD ve4e(0x20), ve37
    0xe54: ve54(0x20) = CONST 
    0xe56: ve56(0x40) = CONST 
    0xe58: ve58 = MLOAD ve56(0x40)
    0xe5b: ve5b = SUB ve50, ve58
    0xe5f: ve5f = EXTCODESIZE ve1f
    0xe60: ve60 = ISZERO ve5f
    0xe62: ve62 = ISZERO ve60
    0xe63: ve63(0xe6b) = CONST 
    0xe66: JUMPI ve63(0xe6b), ve62

    Begin block 0xe67
    prev=[0xe16], succ=[]
    =================================
    0xe67: ve67(0x0) = CONST 
    0xe6a: REVERT ve67(0x0), ve67(0x0)

    Begin block 0xe6b0xe09
    prev=[0xe16], succ=[0xe7f0xe09, 0xe760xe09]
    =================================
    0xe6d0xe09: ve09e6d = GAS 
    0xe6e0xe09: ve09e6e = STATICCALL ve09e6d, ve1f, ve58, ve5b, ve58, ve54(0x20)
    0xe6f0xe09: ve09e6f = ISZERO ve09e6e
    0xe710xe09: ve09e71 = ISZERO ve09e6f
    0xe720xe09: ve09e72(0xe7f) = CONST 
    0xe750xe09: JUMPI ve09e72(0xe7f), ve09e71

    Begin block 0xe7f0xe09
    prev=[0xe6b0xe09], succ=[0xe950xe09, 0xe910xe09]
    =================================
    0xe840xe09: ve09e84(0x40) = CONST 
    0xe860xe09: ve09e86 = MLOAD ve09e84(0x40)
    0xe870xe09: ve09e87 = RETURNDATASIZE 
    0xe880xe09: ve09e88(0x20) = CONST 
    0xe8b0xe09: ve09e8b = LT ve09e87, ve09e88(0x20)
    0xe8c0xe09: ve09e8c = ISZERO ve09e8b
    0xe8d0xe09: ve09e8d(0xe95) = CONST 
    0xe900xe09: JUMPI ve09e8d(0xe95), ve09e8c

    Begin block 0xe950xe09
    prev=[0xe7f0xe09], succ=[]
    =================================
    0xe970xe09: ve09e97 = MLOAD ve09e86
    0xe9c0xe09: RETURNPRIVATE ve09arg1, ve09e97

    Begin block 0xe910xe09
    prev=[0xe7f0xe09], succ=[]
    =================================
    0xe910xe09: ve09e91(0x0) = CONST 
    0xe940xe09: REVERT ve09e91(0x0), ve09e91(0x0)

    Begin block 0xe760xe09
    prev=[0xe6b0xe09], succ=[]
    =================================
    0xe760xe09: ve09e76 = RETURNDATASIZE 
    0xe770xe09: ve09e77(0x0) = CONST 
    0xe7a0xe09: RETURNDATACOPY ve09e77(0x0), ve09e77(0x0), ve09e76
    0xe7b0xe09: ve09e7b = RETURNDATASIZE 
    0xe7c0xe09: ve09e7c(0x0) = CONST 
    0xe7e0xe09: REVERT ve09e7c(0x0), ve09e7b

}

function 0xe9d(ve9darg0, ve9darg1, ve9darg2, ve9darg3, ve9darg4) private {
    Begin block 0xe9d
    prev=[], succ=[0xb946]
    =================================
    0xe9e: ve9e(0x40) = CONST 
    0xea1: vea1 = MLOAD ve9e(0x40)
    0xea2: vea2(0x1) = CONST 
    0xea4: vea4(0x1) = CONST 
    0xea6: vea6(0xa0) = CONST 
    0xea8: vea8(0x10000000000000000000000000000000000000000) = SHL vea6(0xa0), vea4(0x1)
    0xea9: vea9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vea8(0x10000000000000000000000000000000000000000), vea2(0x1)
    0xeac: veac = AND vea9(0xffffffffffffffffffffffffffffffffffffffff), ve9darg2
    0xead: vead(0x24) = CONST 
    0xeb0: veb0 = ADD vea1, vead(0x24)
    0xeb1: MSTORE veb0, veac
    0xeb3: veb3 = AND ve9darg1, vea9(0xffffffffffffffffffffffffffffffffffffffff)
    0xeb4: veb4(0x44) = CONST 
    0xeb7: veb7 = ADD vea1, veb4(0x44)
    0xeb8: MSTORE veb7, veb3
    0xeb9: veb9(0x64) = CONST 
    0xebd: vebd = ADD vea1, veb9(0x64)
    0xec0: MSTORE vebd, ve9darg0
    0xec2: vec2 = MLOAD ve9e(0x40)
    0xec5: vec5 = SUB vea1, vec2
    0xec8: vec8 = ADD veb9(0x64), vec5
    0xeca: MSTORE vec2, vec8
    0xecb: vecb(0x84) = CONST 
    0xecf: vecf = ADD vea1, vecb(0x84)
    0xed2: MSTORE ve9e(0x40), vecf
    0xed3: ved3(0x20) = CONST 
    0xed6: ved6 = ADD vec2, ved3(0x20)
    0xed8: ved8 = MLOAD ved6
    0xed9: ved9(0x1) = CONST 
    0xedb: vedb(0x1) = CONST 
    0xedd: vedd(0xe0) = CONST 
    0xedf: vedf(0x100000000000000000000000000000000000000000000000000000000) = SHL vedd(0xe0), vedb(0x1)
    0xee0: vee0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB vedf(0x100000000000000000000000000000000000000000000000000000000), ved9(0x1)
    0xee1: vee1 = AND vee0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff), ved8
    0xee2: vee2(0x23b872dd) = CONST 
    0xee7: vee7(0xe0) = CONST 
    0xee9: vee9(0x23b872dd00000000000000000000000000000000000000000000000000000000) = SHL vee7(0xe0), vee2(0x23b872dd)
    0xeea: veea = OR vee9(0x23b872dd00000000000000000000000000000000000000000000000000000000), vee1
    0xeec: MSTORE ved6, veea
    0xeed: veed(0xb946) = CONST 
    0xef3: vef3(0x1151) = CONST 
    0xef6: CALLPRIVATE vef3(0x1151), vec2, ve9darg3, veed(0xb946)

    Begin block 0xb946
    prev=[0xe9d], succ=[]
    =================================
    0xb94b: RETURNPRIVATE ve9darg4

}

function 0xefd(vefdarg0, vefdarg1, vefdarg2) private {
    Begin block 0xefd
    prev=[], succ=[0xf05, 0xf0c]
    =================================
    0xefe: vefe(0x0) = CONST 
    0xf01: vf01(0xf0c) = CONST 
    0xf04: JUMPI vf01(0xf0c), vefdarg1

    Begin block 0xf05
    prev=[0xefd], succ=[0xb96b]
    =================================
    0xf06: vf06(0x0) = CONST 
    0xf08: vf08(0xb96b) = CONST 
    0xf0b: JUMP vf08(0xb96b)

    Begin block 0xb96b
    prev=[0xf05], succ=[]
    =================================
    0xb970: RETURNPRIVATE vefdarg2, vf06(0x0)

    Begin block 0xf0c
    prev=[0xefd], succ=[0xf18, 0xf19]
    =================================
    0xf0f: vf0f = MUL vefdarg0, vefdarg1
    0xf14: vf14(0xf19) = CONST 
    0xf17: JUMPI vf14(0xf19), vefdarg1

    Begin block 0xf18
    prev=[0xf0c], succ=[]
    =================================
    0xf18: THROW 

    Begin block 0xf19
    prev=[0xf0c], succ=[0xf20, 0xf56]
    =================================
    0xf1a: vf1a = DIV vf0f, vefdarg1
    0xf1b: vf1b = EQ vf1a, vefdarg0
    0xf1c: vf1c(0xf56) = CONST 
    0xf1f: JUMPI vf1c(0xf56), vf1b

    Begin block 0xf20
    prev=[0xf19], succ=[]
    =================================
    0xf20: vf20(0x40) = CONST 
    0xf22: vf22 = MLOAD vf20(0x40)
    0xf23: vf23(0x461bcd) = CONST 
    0xf27: vf27(0xe5) = CONST 
    0xf29: vf29(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vf27(0xe5), vf23(0x461bcd)
    0xf2b: MSTORE vf22, vf29(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xf2c: vf2c(0x4) = CONST 
    0xf2e: vf2e = ADD vf2c(0x4), vf22
    0xf31: vf31(0x20) = CONST 
    0xf33: vf33 = ADD vf31(0x20), vf2e
    0xf36: vf36 = SUB vf33, vf2e
    0xf38: MSTORE vf2e, vf36
    0xf39: vf39(0x21) = CONST 
    0xf3c: MSTORE vf33, vf39(0x21)
    0xf3d: vf3d(0x20) = CONST 
    0xf3f: vf3f = ADD vf3d(0x20), vf33
    0xf41: vf41(0x1382) = CONST 
    0xf44: vf44(0x21) = CONST 
    0xf47: CODECOPY vf3f, vf41(0x1382), vf44(0x21)
    0xf48: vf48(0x40) = CONST 
    0xf4a: vf4a = ADD vf48(0x40), vf3f
    0xf4e: vf4e(0x40) = CONST 
    0xf50: vf50 = MLOAD vf4e(0x40)
    0xf53: vf53 = SUB vf4a, vf50
    0xf55: REVERT vf50, vf53

    Begin block 0xf56
    prev=[0xf19], succ=[0xba46]
    =================================
    0x4620: v4620(0xba46) = CONST 
    0x4640: JUMP v4620(0xba46)

    Begin block 0xba46
    prev=[0xf56], succ=[]
    =================================
    0xba4b: RETURNPRIVATE vefdarg2, vf0f

}

