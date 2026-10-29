# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  latestBidderAddress is address at storage 1
  latestWinnerAddress is address at storage 2
  endTime is uint256 at storage 3
  addTime is uint256 at storage 4

def latestWinner(): # not payable
  return latestWinnerAddress

def endTime(): # not payable
  return endTime

def latestBidder(): # not payable
  return latestBidderAddress

def addTime(): # not payable
  return addTime

def owner(): # not payable
  return owner

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def bid() payable: 
  require call.value == 5 * 10^15
  if not endTime:
      endTime = block.timestamp + addTime
  else:
      if endTime > block.timestamp:
          addTime -= 10
          endTime = block.timestamp + addTime
          latestBidderAddress = caller
          log Bid(
                address account=latestBidderAddress,
                uint256 value=endTime,
                uint256 auctionId=addTime,
                uint256 time=eth.balance(this.address))
  if not addTime:
      latestWinnerAddress = latestBidderAddress
      addTime = 2 * 3600
      endTime = block.timestamp + addTime
      latestBidderAddress = caller
      log Bid(
            address account=latestBidderAddress,
            uint256 value=endTime,
            uint256 auctionId=addTime,
            uint256 time=(17 * eth.balance(this.address) / 20) + 5 * 10^15)
      call owner with:
         value eth.balance(this.address) / 20 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      call latestWinnerAddress with:
         value 8 * eth.balance(this.address) - 5 * 10^15 / 10 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
  else:
      if endTime <= block.timestamp:
          latestWinnerAddress = latestBidderAddress
          addTime = 2 * 3600
          endTime = block.timestamp + addTime
          latestBidderAddress = caller
          log Bid(
                address account=latestBidderAddress,
                uint256 value=endTime,
                uint256 auctionId=addTime,
                uint256 time=(17 * eth.balance(this.address) / 20) + 5 * 10^15)
          call owner with:
             value eth.balance(this.address) / 20 wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          call latestWinnerAddress with:
             value 8 * eth.balance(this.address) - 5 * 10^15 / 10 wei
               gas 2300 * is_zero(value) wei
          require ext_call.success


