# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  hodlers is array of struct at storage 1
  indexOfHodler is mapping of uint256 at storage 2
  balanceOf is mapping of uint256 at storage 3
  lockedUntil is mapping of uint256 at storage 4
  lockedFor is mapping of uint256 at storage 5

def hodlersCount(): # not payable
  return hodlers.length

def indexOfHodler(address _param1): # not payable
  return indexOfHodler[_param1]

def balanceOf(address account): # not payable
  return balanceOf[account]

def hodlers(uint256 _param1): # not payable
  require _param1 < hodlers.length
  return hodlers[_param1].field_0

def owner(): # not payable
  return owner

def lockedUntil(address account): # not payable
  return lockedUntil[account]

def lockedFor(address _param1): # not payable
  return lockedFor[_param1]

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  require owner == caller
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def get1(uint256 index): # not payable
  require index < hodlers.length
  return hodlers[index].field_0, 
         balanceOf[stor1[index].field_0],
         lockedUntil[stor1[index].field_0],
         lockedFor[stor1[index].field_0]

def reclaimToken(address token): # not payable
  require owner == caller
  require ext_code.size(token)
  call token.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_code.size(token)
  call token.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args owner, ext_call.return_data[0]
  require ext_call.success

def get2(uint256 index): # not payable
  require index < hodlers.length
  require index + 1 < hodlers.length
  return hodlers[index].field_0, 
         balanceOf[stor1[index].field_0],
         lockedUntil[stor1[index].field_0],
         lockedFor[stor1[index].field_0],
         hodlers[index].field_256,
         balanceOf[stor1[index].field_256],
         lockedUntil[stor1[index].field_256],
         lockedFor[stor1[index].field_256]

def hodlFor1y() payable: 
  if not indexOfHodler[caller]:
      hodlers.length++
      if not hodlers.length <= hodlers.length + 1:
          idx = hodlers.length + 1
          while hodlers.length > idx:
              hodlers[idx].field_0 = 0
              idx = idx + 1
              continue 
      hodlers[hodlers.length].field_0 = caller
      indexOfHodler[caller] = hodlers.length
  balanceOf[caller] += call.value
  require lockedUntil[caller] < block.timestamp + (8760 * 24 * 3600)
  lockedUntil[caller] = block.timestamp + (8760 * 24 * 3600)
  lockedFor[caller] = 8760 * 24 * 3600
  log Hodl(
        address hodler=lockedUntil[caller],
        uint256 amount=lockedFor[caller],
        uint256 untilTime=caller,
        uint256 duration=call.value)

def hodlFor3y() payable: 
  if not indexOfHodler[caller]:
      hodlers.length++
      if not hodlers.length <= hodlers.length + 1:
          idx = hodlers.length + 1
          while hodlers.length > idx:
              hodlers[idx].field_0 = 0
              idx = idx + 1
              continue 
      hodlers[hodlers.length].field_0 = caller
      indexOfHodler[caller] = hodlers.length
  balanceOf[caller] += call.value
  require lockedUntil[caller] < block.timestamp + (26280 * 24 * 3600)
  lockedUntil[caller] = block.timestamp + (26280 * 24 * 3600)
  lockedFor[caller] = 26280 * 24 * 3600
  log Hodl(
        address hodler=lockedUntil[caller],
        uint256 amount=lockedFor[caller],
        uint256 untilTime=caller,
        uint256 duration=call.value)

def hodlFor2y() payable: 
  if not indexOfHodler[caller]:
      hodlers.length++
      if not hodlers.length <= hodlers.length + 1:
          idx = hodlers.length + 1
          while hodlers.length > idx:
              hodlers[idx].field_0 = 0
              idx = idx + 1
              continue 
      hodlers[hodlers.length].field_0 = caller
      indexOfHodler[caller] = hodlers.length
  balanceOf[caller] += call.value
  require lockedUntil[caller] < block.timestamp + (17520 * 24 * 3600)
  lockedUntil[caller] = block.timestamp + (17520 * 24 * 3600)
  lockedFor[caller] = 17520 * 24 * 3600
  log Hodl(
        address hodler=lockedUntil[caller],
        uint256 amount=lockedFor[caller],
        uint256 untilTime=caller,
        uint256 duration=call.value)

def get3(uint256 index): # not payable
  require index < hodlers.length
  require index + 1 < hodlers.length
  require index + 2 < hodlers.length
  return hodlers[index].field_0, 
         balanceOf[stor1[index].field_0],
         lockedUntil[stor1[index].field_0],
         lockedFor[stor1[index].field_0],
         hodlers[index].field_256,
         balanceOf[stor1[index].field_256],
         lockedUntil[stor1[index].field_256],
         lockedFor[stor1[index].field_256],
         hodlers[index].field_512,
         balanceOf[stor1[index].field_512],
         lockedUntil[stor1[index].field_512],
         lockedFor[stor1[index].field_512]

def _fallback(?) payable: # default function
  if balanceOf[caller] > 0:
      if not indexOfHodler[caller]:
          hodlers.length++
          if not hodlers.length <= hodlers.length + 1:
              idx = hodlers.length + 1
              while hodlers.length > idx:
                  hodlers[idx].field_0 = 0
                  idx = idx + 1
                  continue 
          hodlers[hodlers.length].field_0 = caller
          indexOfHodler[caller] = hodlers.length
      balanceOf[caller] += call.value
  else:
      if not indexOfHodler[caller]:
          hodlers.length++
          if not hodlers.length <= hodlers.length + 1:
              idx = hodlers.length + 1
              while hodlers.length > idx:
                  hodlers[idx].field_0 = 0
                  idx = idx + 1
                  continue 
          hodlers[hodlers.length].field_0 = caller
          indexOfHodler[caller] = hodlers.length
      balanceOf[caller] += call.value
      require lockedUntil[caller] < block.timestamp + (8760 * 24 * 3600)
      lockedUntil[caller] = block.timestamp + (8760 * 24 * 3600)
      lockedFor[caller] = 8760 * 24 * 3600
  log Hodl(
        address hodler=lockedUntil[caller],
        uint256 amount=lockedFor[caller],
        uint256 untilTime=caller,
        uint256 duration=call.value)

def party(): # not payable
  require balanceOf[caller] > 0
  balanceOf[caller] = 0
  if block.timestamp >= lockedUntil[caller]:
      call caller with:
         value balanceOf[caller] wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Party(
            address hodler=lockedFor[caller],
            uint256 amount=caller,
            uint256 duration=balanceOf[caller])
  else:
      require caller == caller
      call owner with:
         value 10 * balanceOf[caller] / 100 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Fee(
            address hodler=(lockedUntil[caller] - block.timestamp),
            uint256 amount=caller,
            uint256 elapsed=10 * balanceOf[caller] / 100)
      call caller with:
         value balanceOf[caller] - (10 * balanceOf[caller] / 100) wei
           gas 2300 * is_zero(value) wei
      log Party(
            address hodler=lockedFor[caller],
            uint256 amount=caller,
            uint256 duration=balanceOf[caller] - (10 * balanceOf[caller] / 100))
  require indexOfHodler[caller] > 0
  if indexOfHodler[caller] + 1 < hodlers.length:
      require hodlers.length - 1 < hodlers.length
      require indexOfHodler[caller] - 1 < hodlers.length
      hodlers[stor2[caller]].field_0 = hodlers[hodlers.length].field_0
      require indexOfHodler[caller] - 1 < hodlers.length
      indexOfHodler[stor1[indexOfHodler[caller]].field_0] = indexOfHodler[caller]
  hodlers.length--
  if not hodlers.length <= hodlers.length - 1:
      idx = hodlers.length - 1
      while hodlers.length > idx:
          hodlers[idx].field_0 = 0
          idx = idx + 1
          continue 
  balanceOf[caller] = 0
  lockedUntil[caller] = 0
  lockedFor[caller] = 0
  indexOfHodler[caller] = 0

def partyTo(address hodler): # not payable
  require balanceOf[address(hodler)] > 0
  balanceOf[address(hodler)] = 0
  if block.timestamp >= lockedUntil[address(hodler)]:
      call hodler with:
         value balanceOf[address(hodler)] wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Party(
            address hodler=lockedFor[address(hodler)],
            uint256 amount=hodler,
            uint256 duration=balanceOf[address(hodler)])
  else:
      require caller == hodler
      call owner with:
         value 10 * balanceOf[address(hodler)] / 100 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Fee(
            address hodler=(lockedUntil[address(hodler)] - block.timestamp),
            uint256 amount=hodler,
            uint256 elapsed=10 * balanceOf[address(hodler)] / 100)
      call hodler with:
         value balanceOf[address(hodler)] - (10 * balanceOf[address(hodler)] / 100) wei
           gas 2300 * is_zero(value) wei
      log Party(
            address hodler=lockedFor[address(hodler)],
            uint256 amount=hodler,
            uint256 duration=balanceOf[address(hodler)] - (10 * balanceOf[address(hodler)] / 100))
  require indexOfHodler[address(hodler)] > 0
  if indexOfHodler[address(hodler)] + 1 < hodlers.length:
      require hodlers.length - 1 < hodlers.length
      require indexOfHodler[address(hodler)] - 1 < hodlers.length
      hodlers[stor2[address(hodler)]].field_0 = hodlers[hodlers.length].field_0
      require indexOfHodler[address(hodler)] - 1 < hodlers.length
      indexOfHodler[stor1[indexOfHodler[address(hodler)]].field_0] = indexOfHodler[address(hodler)]
  hodlers.length--
  if not hodlers.length <= hodlers.length - 1:
      idx = hodlers.length - 1
      while hodlers.length > idx:
          hodlers[idx].field_0 = 0
          idx = idx + 1
          continue 
  balanceOf[address(hodler)] = 0
  lockedUntil[address(hodler)] = 0
  lockedFor[address(hodler)] = 0
  indexOfHodler[address(hodler)] = 0


