# Palkeoramix decompiler. 

def storage:
  beneficiaryAddress is address at storage 0
  auctionStart is uint256 at storage 1
  biddingTime is uint256 at storage 2
  highestBidderAddress is address at storage 3
  highestBid is uint256 at storage 4
  stor5 is mapping of uint256 at storage 5
  stor6 is uint8 at storage 6

def beneficiary(): # not payable
  return beneficiaryAddress

def auctionStart(): # not payable
  return auctionStart

def highestBidder(): # not payable
  return highestBidderAddress

def biddingTime(): # not payable
  return biddingTime

def highestBid(): # not payable
  return highestBid

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def auctionEndTime(): # not payable
  return (auctionStart + biddingTime)

def withdraw(): # not payable
  if stor5[caller] <= 0:
      return 1
  stor5[caller] = 0
  call caller with:
     value stor5[caller] wei
       gas 2300 * is_zero(value) wei
  if ext_call.success:
      return 1
  else:
      return 0

def auctionEnd(): # not payable
  require block.timestamp >= auctionStart + biddingTime
  require not stor6
  stor6 = 1
  log AuctionEnded(
        address winner=highestBidderAddress,
        uint256 amount=highestBid)
  call beneficiaryAddress with:
     value highestBid wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def bid() payable: 
  require block.timestamp <= auctionStart + biddingTime
  require call.value > highestBid
  if highestBidderAddress:
      stor5[stor3] += highestBid
  highestBidderAddress = caller
  highestBid = call.value
  log HighestBidIncreased(
        address bidder=caller,
        uint256 amount=call.value)


