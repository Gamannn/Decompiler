# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  invested is mapping of uint256 at storage 0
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
  return invested[caller]

def investedETH(address _param1): # not payable
  return invested[_param1]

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
  require (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / block.timestamp - lastInvest[caller] == invested[caller]
  return ((block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600)

def withdraw(): # not payable
  require lastInvest[caller] <= block.timestamp
  require block.timestamp - lastInvest[caller]
  require (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / block.timestamp - lastInvest[caller] == invested[caller]
  require (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600 > 0
  lastInvest[caller] = block.timestamp
  call caller with:
     value (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600 wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def getProfit(address customer): # not payable
  require lastInvest[address(customer)] <= block.timestamp
  if not block.timestamp - lastInvest[address(customer)]:
      return 0
  require (block.timestamp * invested[address(customer)]) - (lastInvest[address(customer)] * invested[address(customer)]) / block.timestamp - lastInvest[address(customer)] == invested[address(customer)]
  return ((block.timestamp * invested[address(customer)]) - (lastInvest[address(customer)] * invested[address(customer)]) / 1200 * 24 * 3600)

def reinvestProfit(): # not payable
  require lastInvest[caller] <= block.timestamp
  require block.timestamp - lastInvest[caller]
  require (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / block.timestamp - lastInvest[caller] == invested[caller]
  require (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600 > 0
  lastInvest[caller] = block.timestamp
  require ((block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600) + invested[caller] >= invested[caller]
  invested[caller] += (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600

def divestETH(): # not payable
  require lastInvest[caller] <= block.timestamp
  if not block.timestamp - lastInvest[caller]:
      lastInvest[caller] = block.timestamp
      require invested[caller] / 5 <= invested[caller]
      require invested[caller] - (invested[caller] / 5) > 0
      invested[caller] = 0
      call caller with:
         value invested[caller] - (invested[caller] / 5) wei
           gas 2300 * is_zero(value) wei
  else:
      require (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / block.timestamp - lastInvest[caller] == invested[caller]
      lastInvest[caller] = block.timestamp
      require invested[caller] / 5 <= invested[caller]
      require (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600 >= 0
      require ((block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600) + invested[caller] - (invested[caller] / 5) > 0
      invested[caller] = 0
      call caller with:
         value ((block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600) + invested[caller] - (invested[caller] / 5) wei
           gas 2300 * is_zero(value) wei
  require ext_call.success

def investETH(address referral) payable: 
  require call.value >= 10^16
  require lastInvest[caller] <= block.timestamp
  if block.timestamp - lastInvest[caller]:
      require (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / block.timestamp - lastInvest[caller] == invested[caller]
      if (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600 > 0:
          require lastInvest[caller] <= block.timestamp
          if not block.timestamp - lastInvest[caller]:
              lastInvest[caller] = block.timestamp
              call caller with:
                   gas 2300 wei
          else:
              require (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / block.timestamp - lastInvest[caller] == invested[caller]
              lastInvest[caller] = block.timestamp
              call caller with:
                 value (block.timestamp * invested[caller]) - (lastInvest[caller] * invested[caller]) / 1200 * 24 * 3600 wei
                   gas 2300 * is_zero(value) wei
          require ext_call.success
  if referral != caller:
      if referral != 1:
          if stor3 != referral:
              if stor4 != referral:
                  require (call.value / 20) + affiliateCommision[address(referral)] >= affiliateCommision[address(referral)]
                  affiliateCommision[address(referral)] += call.value / 20
  require (call.value / 20) + affiliateCommision[stor3] >= affiliateCommision[stor3]
  affiliateCommision[stor3] += call.value / 20
  require (call.value / 20) + affiliateCommision[stor4] >= affiliateCommision[stor4]
  affiliateCommision[stor4] += call.value / 20
  require call.value + invested[caller] >= invested[caller]
  invested[caller] += call.value
  lastInvest[caller] = block.timestamp


