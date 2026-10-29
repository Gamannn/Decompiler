# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  icoStartBlock is uint256 at storage 1
  icoStartTime is uint256 at storage 2
  crowdSaleAddress is address at storage 3
  executorAddress is address at storage 4
  purchaseCap is uint256 at storage 5
  minimumContribution is uint256 at storage 6

def icoStartBlock(): # not payable
  return icoStartBlock

def crowdSale(): # not payable
  return crowdSaleAddress

def owner(): # not payable
  return owner

def minimumContribution(): # not payable
  return minimumContribution

def icoStartTime(): # not payable
  return icoStartTime

def purchaseCap(): # not payable
  return purchaseCap

def executor(): # not payable
  return executorAddress

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  require owner == caller
  if newOwner:
      owner = newOwner

def _fallback(?) payable: # default function
  log EtherReceived(
        address sender=call.value,
        uint256 amount=caller)

def changeExecutor(address _executor): # not payable
  require owner == caller
  executorAddress = _executor
  log ExecutorChanged(address _executor=_executor)

def changeCrowdSale(address _crowdSale): # not payable
  if executorAddress != caller:
      require owner == caller
  crowdSaleAddress = _crowdSale
  log CrowdSaleChanged(address _crowdSale=_crowdSale)

def changePurchaseCap(uint256 _purchaseCap): # not payable
  if executorAddress != caller:
      require owner == caller
  purchaseCap = _purchaseCap
  log PurchaseCapChanged(uint256 _purchaseCap=_purchaseCap)

def changeICOStartTime(uint256 _icoStartTime): # not payable
  if executorAddress != caller:
      require owner == caller
  icoStartTime = _icoStartTime
  log ICOStartTimeChanged(uint256 _icoStartTime=_icoStartTime)

def changeICOStartBlock(uint256 _icoStartBlock): # not payable
  if executorAddress != caller:
      require owner == caller
  icoStartBlock = _icoStartBlock
  log ICOStartBlockChanged(uint256 _icoStartBlock=_icoStartBlock)

def changeMinimumContribution(uint256 minContribution): # not payable
  if executorAddress != caller:
      require owner == caller
  minimumContribution = minContribution
  log MinimumContributionChanged(uint256 _minimumContribution=minContribution)

def withdrawEther(): # not payable
  require owner == caller
  require eth.balance(this.address)
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  log EtherWithdrawn(uint256 _amount=eth.balance(this.address))

def withdrawTokens(address token): # not payable
  require owner == caller
  require ext_code.size(token)
  call token.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0]
  require ext_code.size(token)
  call token.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args owner, ext_call.return_data[0]
  require ext_call.success
  require ext_call.return_data[0]
  log TokensWithdrawn(uint256 amount=ext_call.return_data[0])

def buyICO(): # not payable
  if not icoStartBlock:
      if not icoStartTime:
          if eth.balance(this.address) >= minimumContribution:
              if eth.balance(this.address) < purchaseCap:
                  call crowdSaleAddress with:
                     value eth.balance(this.address) wei
                       gas gas_remaining - 34710 wei
                  require ext_call.success
                  log ICOPurchased(uint256 _amount=eth.balance(this.address))
              else:
                  call crowdSaleAddress with:
                     value purchaseCap wei
                       gas gas_remaining - 34710 wei
                  require ext_call.success
                  log ICOPurchased(uint256 _amount=purchaseCap)
      else:
          if block.timestamp >= icoStartTime:
              if eth.balance(this.address) >= minimumContribution:
                  if eth.balance(this.address) < purchaseCap:
                      call crowdSaleAddress with:
                         value eth.balance(this.address) wei
                           gas gas_remaining - 34710 wei
                      require ext_call.success
                      log ICOPurchased(uint256 _amount=eth.balance(this.address))
                  else:
                      call crowdSaleAddress with:
                         value purchaseCap wei
                           gas gas_remaining - 34710 wei
                      require ext_call.success
                      log ICOPurchased(uint256 _amount=purchaseCap)
  else:
      if block.number >= icoStartBlock:
          if not icoStartTime:
              if eth.balance(this.address) >= minimumContribution:
                  if eth.balance(this.address) < purchaseCap:
                      call crowdSaleAddress with:
                         value eth.balance(this.address) wei
                           gas gas_remaining - 34710 wei
                      require ext_call.success
                      log ICOPurchased(uint256 _amount=eth.balance(this.address))
                  else:
                      call crowdSaleAddress with:
                         value purchaseCap wei
                           gas gas_remaining - 34710 wei
                      require ext_call.success
                      log ICOPurchased(uint256 _amount=purchaseCap)
          else:
              if block.timestamp >= icoStartTime:
                  if eth.balance(this.address) >= minimumContribution:
                      if eth.balance(this.address) < purchaseCap:
                          call crowdSaleAddress with:
                             value eth.balance(this.address) wei
                               gas gas_remaining - 34710 wei
                          require ext_call.success
                          log ICOPurchased(uint256 _amount=eth.balance(this.address))
                      else:
                          call crowdSaleAddress with:
                             value purchaseCap wei
                               gas gas_remaining - 34710 wei
                          require ext_call.success
                          log ICOPurchased(uint256 _amount=purchaseCap)


