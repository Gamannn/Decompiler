# Palkeoramix decompiler. 

def storage:
  isPayable is uint8 at storage 0 offset 160
  implementationAddress is address at storage 0

def implementation(): # not payable
  return implementationAddress

def isPayable(): # not payable
  return bool(isPayable)

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def drain(): # not payable
  if implementationAddress != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  56,
                  0xfe4f6e6c792074686520636f6e747261637420696d706c656d656e746174696f6e206d617920706572666f726d207468697320616374696f,
                  mem[220 len 8]
  call caller with:
     value eth.balance(this.address) wei
       gas gas_remaining wei


