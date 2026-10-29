# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  stor1 is array of struct at storage 1
  startingPriceOf is mapping of uint256 at storage 2
  priceOf is mapping of uint256 at storage 3
  owner is mapping of address at storage 4
  stor5 is array of struct at storage 5
  stor6 is uint256 at storage 6

def getNumberOfScams(): # not payable
  return stor1.length

def owner(): # not payable
  return owner

def startingPriceOf(uint256 _itemId): # not payable
  return startingPriceOf[_itemId]

def priceOf(uint256 _tokenId): # not payable
  return priceOf[_tokenId]

def getOwner(uint256 ownerIndex): # not payable
  return owner[ownerIndex]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def setOwner(address _newOwner): # not payable
  require owner == caller
  owner = _newOwner

def setCut(uint256 newCut): # not payable
  require owner == caller
  require newCut >= 0
  require newCut <= 10
  stor6 = newCut

def withdraw(): # not payable
  require owner == caller
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def calculateNextPrice(uint256 _price): # not payable
  if not _price:
      return 0
  require 125 * _price / _price == 125
  return (125 * _price / 100)

def nextPriceOf(uint256 _itemId): # not payable
  if not priceOf[_itemId]:
      return 0
  require 125 * priceOf[_itemId] / priceOf[_itemId] == 125
  return (125 * priceOf[_itemId] / 100)

def getScam(uint256 _scamId): # not payable
  mem[160] = stor5[_scamId].field_0
  idx = 160
  s = 0
  while stor5[_scamId].length + 128 > idx:
      mem[idx + 32] = stor5[_scamId][s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  return owner[_scamId], priceOf[_scamId], Array(len=stor5[_scamId].length, data=mem[160 len stor5[_scamId].length])

def listScam(uint256 _scamId, string _name, uint256 _price): # not payable
  require owner == caller
  require _price > 0
  require not priceOf[_scamId]
  require not owner[_scamId]
  owner[_scamId] = owner
  priceOf[_scamId] = _price
  startingPriceOf[_scamId] = _price
  stor5[_scamId][].field_0 = Array(len=_name.length, data=_name[all])
  stor1.length++
  if not stor1.length <= stor1.length + 1:
      idx = stor1.length + 1
      while stor1.length > idx:
          stor1[idx].field_0 = 0
          idx = idx + 1
          continue 
  stor1[stor1.length].field_0 = _scamId

def allScamsForSale(): # not payable
  if not stor1.length:
      mem[(32 * stor1.length) + 160] = 32
      mem[(32 * stor1.length) + 192] = stor1.length
      mem[(32 * stor1.length) + 224 len floor32(stor1.length)] = mem[160 len floor32(stor1.length)]
      return memory
        from (32 * stor1.length) + 160
         len (96 * stor1.length) + 64
  mem[160] = uint256(stor1.field_0)
  idx = 160
  s = 0
  while (32 * stor1.length) + 128 > idx:
      mem[idx + 32] = stor1[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  mem[(32 * stor1.length) + 224 len floor32(stor1.length)] = mem[160 len floor32(stor1.length)]
  return Array(len=stor1.length, data=mem[160 len floor32(stor1.length)], mem[(32 * stor1.length) + floor32(stor1.length) + 224 len (32 * stor1.length) - floor32(stor1.length)]), 

def buy(uint256 amount) payable: 
  require ext_code.size(caller) <= 0
  require priceOf[amount] > 0
  require owner[amount]
  require call.value == priceOf[amount]
  require owner[amount] != caller
  owner[amount] = caller
  if not priceOf[amount]:
      priceOf[amount] = 0
  else:
      require 125 * priceOf[amount] / priceOf[amount] == 125
      priceOf[amount] = 125 * priceOf[amount] / 100
  log Bought(
        uint256 _itemId=priceOf[amount],
        address _owner=amount,
        uint256 _price=caller)
  log Sold(
        uint256 _itemId=priceOf[amount],
        address _owner=amount,
        uint256 _price=owner[amount])
  if not priceOf[amount]:
      call owner[amount] with:
         value priceOf[amount] wei
           gas 2300 * is_zero(value) wei
  else:
      require stor6 * priceOf[amount] / priceOf[amount] == stor6
      call owner[amount] with:
         value priceOf[amount] - (stor6 * priceOf[amount] / 100) wei
           gas 2300 * is_zero(value) wei
  require ext_call.success


