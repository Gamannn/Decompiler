# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  invested is mapping of struct at storage 0
  lastInvest is mapping of uint256 at storage 1
  affiliateCommision is mapping of uint256 at storage 2
  stor3 is address at storage 3
  stor4 is address at storage 4

def getAffiliateCommision(): # not payable
  return affiliateCommision[caller]

def affiliateCommision(address _param1): # not payable
  return affiliateCommision[_param1]

def lastInvest(address _param1): # not payable
  return lastInvest[_param1]

def getInvested(): # not payable
  return invested[caller].field_0

def investedETH(address _param1): # not payable
  return invested[_param1].field_0

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def withdrawAffiliateCommision(): # not payable
  require affiliateCommision[caller] > 0
  affiliateCommision[caller] = 0
  call caller with:
     value affiliateCommision[caller] wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def getProfitFromSender(): # not payable
  require lastInvest[caller] <= block.timestamp
  if not block.timestamp - lastInvest[caller]:
      return 0
  require (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / block.timestamp - lastInvest[caller] == invested[caller].field_0
  return ((block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600)

def withdraw(): # not payable
  require lastInvest[caller] <= block.timestamp
  require block.timestamp - lastInvest[caller]
  require (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / block.timestamp - lastInvest[caller] == invested[caller].field_0
  require (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600 > 0
  lastInvest[caller] = block.timestamp
  call caller with:
     value (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600 wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def getProfit(address customer): # not payable
  require lastInvest[address(customer)] <= block.timestamp
  if not block.timestamp - lastInvest[address(customer)]:
      return 0
  require (block.timestamp * invested[address(customer)].field_0) - (lastInvest[address(customer)] * invested[address(customer)].field_0) / block.timestamp - lastInvest[address(customer)] == invested[address(customer)].field_0
  return ((block.timestamp * invested[address(customer)].field_0) - (lastInvest[address(customer)] * invested[address(customer)].field_0) / 720 * 24 * 3600)

def reinvestProfit(): # not payable
  require lastInvest[caller] <= block.timestamp
  require block.timestamp - lastInvest[caller]
  require (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / block.timestamp - lastInvest[caller] == invested[caller].field_0
  require (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600 > 0
  lastInvest[caller] = block.timestamp
  require ((block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600) + invested[caller].field_0 >= invested[caller].field_0
  invested[caller].field_0 += (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600

def divestETH(): # not payable
  require lastInvest[caller] <= block.timestamp
  if not block.timestamp - lastInvest[caller]:
      lastInvest[caller] = block.timestamp
      require invested[caller].field_1 <= invested[caller].field_0
      require invested[caller].field_0 - invested[caller].field_1 > 0
      invested[caller].field_0 = 0
      call caller with:
         value invested[caller].field_0 - invested[caller].field_1 wei
           gas 2300 * is_zero(value) wei
  else:
      require (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / block.timestamp - lastInvest[caller] == invested[caller].field_0
      lastInvest[caller] = block.timestamp
      require invested[caller].field_1 <= invested[caller].field_0
      require (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600 >= 0
      require ((block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600) + invested[caller].field_0 - invested[caller].field_1 > 0
      invested[caller].field_0 = 0
      call caller with:
         value ((block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600) + invested[caller].field_0 - invested[caller].field_1 wei
           gas 2300 * is_zero(value) wei
  require ext_call.success

def investETH(address referral) payable: 
  require call.value >= 10^16
  require lastInvest[caller] <= block.timestamp
  if block.timestamp - lastInvest[caller]:
      require (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / block.timestamp - lastInvest[caller] == invested[caller].field_0
      if (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600 > 0:
          require lastInvest[caller] <= block.timestamp
          if not block.timestamp - lastInvest[caller]:
              lastInvest[caller] = block.timestamp
              call caller with:
                   gas 2300 wei
          else:
              require (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / block.timestamp - lastInvest[caller] == invested[caller].field_0
              lastInvest[caller] = block.timestamp
              call caller with:
                 value (block.timestamp * invested[caller].field_0) - (lastInvest[caller] * invested[caller].field_0) / 720 * 24 * 3600 wei
                   gas 2300 * is_zero(value) wei
          require ext_call.success
  if referral != caller:
      if referral != 1:
          if stor3 != referral:
              if stor4 != referral:
                  require (call.value / 10) + affiliateCommision[address(referral)] >= affiliateCommision[address(referral)]
                  affiliateCommision[address(referral)] += call.value / 10
  affiliateCommision[stor3] = call.value / 40
  affiliateCommision[stor4] = call.value / 40
  require call.value + invested[caller].field_0 >= invested[caller].field_0
  invested[caller].field_0 += call.value
  lastInvest[caller] = block.timestamp


