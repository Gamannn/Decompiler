# Palkeoramix decompiler. 

def storage:
  stor0 is uint256 at storage 0
  ticketPrice is uint256 at storage 1
  lottoIndex is uint256 at storage 2
  lastTicketTime is uint256 at storage 3
  stor4 is uint8 at storage 4
  stor5 is uint256 at storage 5
  stor6 is uint256 at storage 6
  stor7 is address at storage 7

def ticketPrice(): # not payable
  return ticketPrice

def getLastTicketTime(): # not payable
  return lastTicketTime

def lottoIndex(): # not payable
  return lottoIndex

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def getBalance(): # not payable
  if stor7 != caller:
      return 0
  return eth.balance(this.address)

def withdraw(): # not payable
  require stor7 == caller
  lottoIndex++
  stor5 = 0
  stor6 = 0
  call stor7 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def AddTicket() payable: 
  require call.value == ticketPrice
  require stor5 < stor0
  lastTicketTime = block.timestamp
  stor5++
  stor6 += ticketPrice
  log NewTicket(
        address fromAddress=(stor5 == stor0),
        bool success=caller)
  if stor5 == stor0:
      log LottoComplete(
            address fromAddress=(stor6 - (6 * stor6 / 100)),
            uint256 lottoIndex=caller,
            uint256 reward=lottoIndex)
      lottoIndex++
      stor5 = 0
      stor6 = 0
      if not stor4:
          if stor0 < 20:
              stor0++
      if stor4 == 1:
          if stor0 > 10:
              stor0--
      if not stor4:
          if stor0 == 20:
              stor4 = 1
      if stor4 == 1:
          if stor0 == 10:
              stor4 = 0
      call stor7 with:
         value 6 * stor6 / 100 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      call caller with:
         value stor6 - (6 * stor6 / 100) wei
           gas 2300 * is_zero(value) wei


