# Palkeoramix decompiler. 

def storage:
  stor0 is uint256 at storage 0
  stor1 is uint256 at storage 1
  currentJackpotInWei is uint256 at storage 2
  stor3 is uint256 at storage 3
  stor4 is array of address at storage 4
  ourLastWinnerAddress is address at storage 5
  ourLastJackpotWinnerAddress is address at storage 6
  stor7 is mapping of uint8 at storage 7

def ourLastJackpotWinner(): # not payable
  return ourLastJackpotWinnerAddress

def currentJackpotInWei(): # not payable
  return currentJackpotInWei

def amountOfRegisters(): # not payable
  return stor4.length

def ourLastWinner(): # not payable
  return ourLastWinnerAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  log LotteryLog(
        address adrs=caller,
        string message=Array(len=21, data='Received new funds...'))
  if call.value < 5 * 10^15:
      call caller with:
         value call.value wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log LotteryLog(
            address adrs=caller,
            string message=Array(len=61, data='Failed: not enough Ether sent! S', 'ending back received ether...'))
  else:
      if stor7[caller]:
          call caller with:
             value call.value wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          log LotteryLog(
                address adrs=caller,
                string message=Array(len=54, data='Failed: already joined! Sending ', 'back received ether...'))
      else:
          stor7[caller] = 1
          stor4.length++
          if not stor4.length <= stor4.length + 1:
              idx = stor4.length + 1
              while stor4.length > idx:
                  uint256(stor4[idx]) = 0
                  idx = idx + 1
                  continue 
          address(stor4[stor4.length]) = caller
          stor0++
          require stor4.length
          stor1 = sha3(caller + block.timestamp + block.number + stor0 + 1) % stor4.length
          require sha3(caller + block.timestamp + block.number + stor0 + 1) % stor4.length < stor4.length
          ourLastWinnerAddress = address(stor4[sha3(caller + block.timestamp + block.number + stor0 + 1) % stor4.length])
          stor3 = sha3(block.number + block.timestamp + stor1) % 100
          if sha3(block.number + block.timestamp + stor1) % 100 >= 2:
              currentJackpotInWei += 2 * 10^15
              call ourLastWinnerAddress with:
                 value call.value - 2 * 10^15 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              log LotteryLog(
                    address adrs=ourLastWinnerAddress,
                    string message=Array(len=17, data='We have a Winner!'))
          else:
              ourLastJackpotWinnerAddress = ourLastWinnerAddress
              call ourLastWinnerAddress with:
                 value call.value + currentJackpotInWei wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              currentJackpotInWei = 0
              log LotteryLog(
                    address adrs=ourLastJackpotWinnerAddress,
                    string message=Array(len=15, data='Jackpot is hit!'))


