# Palkeoramix decompiler. 

def storage:
  result is uint8 at storage 0
  finished is uint8 at storage 0 offset 8
  rouletteOwner is address at storage 0 offset 16
  stor0 is uint256 at storage 0 offset 8

def rouletteOwner(): # not payable
  return rouletteOwner

def result(): # not payable
  return result

def finished(): # not payable
  return bool(finished)

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def StartRoulette(uint8 _number) payable: 
  if not result:
      result = _number
      rouletteOwner = caller

def StopGame(uint8 _number) payable: 
  require caller == rouletteOwner
  stor0 = 1
  result = _number
  if call.value > 10^15:
      call caller with:
         value eth.balance(this.address) wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]

def Play(uint8 _number) payable: 
  require caller == tx.origin
  if result == _number:
      if call.value > 10^15:
          if not finished:
              call caller with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              stor0 = 1


