# Palkeoramix decompiler. 

const name = 'crypto-youCollect'
const implementsERC721 = 1
const symbol = 'CYC'
const NAME = 'crypto-youCollect'
const SYMBOL = 'CYC'

def storage:
  totalSupply is uint256 at storage 0
  stor1 is uint256 at storage 1
  stor2 is uint256 at storage 2
  stor3 is uint256 at storage 3
  collectibleIndexToOwner is mapping of address at storage 4
  balanceOf is mapping of uint256 at storage 5
  collectibleIndexToApproved is mapping of address at storage 6
  stor7 is mapping of uint256 at storage 7
  ceoAddress is address at storage 8
  cooAddress is address at storage 9
  promoCreatedCount is uint256 at storage 10

def promoCreatedCount(): # not payable
  return promoCreatedCount

def ceoAddress(): # not payable
  return ceoAddress

def totalSupply(): # not payable
  return totalSupply

def collectibleIndexToApproved(uint256 _param1): # not payable
  return collectibleIndexToApproved[_param1]

def ownerOf(uint256 tokenId): # not payable
  require collectibleIndexToOwner[tokenId]
  return collectibleIndexToOwner[tokenId]

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def cooAddress(): # not payable
  return cooAddress

def collectibleIndexToOwner(uint256 _param1): # not payable
  return collectibleIndexToOwner[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def setCEO(address _newCEO): # not payable
  require caller == ceoAddress
  require _newCEO
  ceoAddress = _newCEO

def setCOO(address _newCOO): # not payable
  require caller == ceoAddress
  require _newCOO
  cooAddress = _newCOO

def priceOf(uint256 _tokenId): # not payable
  if stor7[_tokenId]:
      return stor7[_tokenId]
  return stor1

def approve(address spender, uint256 amount): # not payable
  require caller == collectibleIndexToOwner[amount]
  collectibleIndexToApproved[amount] = spender
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)

def payout(address _to): # not payable
  if ceoAddress != caller:
      require caller == cooAddress
  if _to:
      call _to with:
         value eth.balance(this.address) wei
           gas 2300 * is_zero(value) wei
  else:
      call ceoAddress with:
         value eth.balance(this.address) wei
           gas 2300 * is_zero(value) wei
  require ext_call.success

def transfer(address recipient, uint256 amount): # not payable
  require caller == collectibleIndexToOwner[amount]
  require recipient
  balanceOf[address(recipient)]++
  collectibleIndexToOwner[amount] = recipient
  if caller:
      balanceOf[caller]--
      collectibleIndexToApproved[amount] = 0
  log Transfer(
        address from=caller,
        address to=address(recipient),
        uint256 value=amount)

def takeOwnership(uint256 _tokenId): # not payable
  require caller
  require collectibleIndexToApproved[_tokenId] == caller
  balanceOf[caller]++
  collectibleIndexToOwner[_tokenId] = caller
  if collectibleIndexToOwner[_tokenId]:
      balanceOf[stor4[_tokenId]]--
      collectibleIndexToApproved[_tokenId] = 0
  log Transfer(
        address from=collectibleIndexToOwner[_tokenId],
        address to=caller,
        uint256 value=_tokenId)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require sender == collectibleIndexToOwner[amount]
  require collectibleIndexToApproved[amount] == recipient
  require recipient
  balanceOf[address(recipient)]++
  collectibleIndexToOwner[amount] = recipient
  if sender:
      balanceOf[address(sender)]--
      collectibleIndexToApproved[amount] = 0
  log Transfer(
        address from=address(sender),
        address to=address(recipient),
        uint256 value=amount)

def createPromoCollectible(uint256 tokenId, address _owner, uint256 _price): # not payable
  require caller == cooAddress
  require not collectibleIndexToOwner[tokenId]
  require promoCreatedCount < 5000
  promoCreatedCount++
  if _price > 0:
      stor7[tokenId] = _price
      totalSupply++
      log Birth(
            uint256 tokenId=tokenId,
            uint256 startPrice=_price,
            uint256 totalSupply=totalSupply)
  else:
      stor7[tokenId] = stor1
      totalSupply++
      log Birth(
            uint256 tokenId=tokenId,
            uint256 startPrice=stor1,
            uint256 totalSupply=totalSupply)
  if _owner:
      balanceOf[address(_owner)]++
      collectibleIndexToOwner[tokenId] = _owner
      log Transfer(
            address from=0,
            address to=address(_owner),
            uint256 value=tokenId)
  else:
      balanceOf[stor9]++
      collectibleIndexToOwner[tokenId] = cooAddress
      log Transfer(
            address from=0,
            address to=cooAddress,
            uint256 value=tokenId)

def getCollectible(uint256 _tokenId): # not payable
  if stor7[_tokenId]:
      if not stor7[_tokenId]:
          return _tokenId, stor7[_tokenId], collectibleIndexToOwner[_tokenId], 0
      if stor7[_tokenId] < stor2:
          if stor7[_tokenId]:
              if 200 * stor7[_tokenId] / stor7[_tokenId] == 200:
                  return _tokenId, stor7[_tokenId], collectibleIndexToOwner[_tokenId], 200 * stor7[_tokenId] / 94
      else:
          if stor7[_tokenId] >= stor3:
              if stor7[_tokenId]:
                  if 115 * stor7[_tokenId] / stor7[_tokenId] == 115:
                      return _tokenId, stor7[_tokenId], collectibleIndexToOwner[_tokenId], 115 * stor7[_tokenId] / 94
          else:
              if stor7[_tokenId]:
                  if 120 * stor7[_tokenId] / stor7[_tokenId] == 120:
                      return _tokenId, stor7[_tokenId], collectibleIndexToOwner[_tokenId], 120 * stor7[_tokenId] / 94
  else:
      if not stor1:
          return _tokenId, stor1, collectibleIndexToOwner[_tokenId], 0
      if stor1 < stor2:
          if stor1:
              if 200 * stor1 / stor1 == 200:
                  return _tokenId, stor1, collectibleIndexToOwner[_tokenId], 200 * stor1 / 94
      else:
          if stor1 >= stor3:
              if stor1:
                  if 115 * stor1 / stor1 == 115:
                      return _tokenId, stor1, collectibleIndexToOwner[_tokenId], 115 * stor1 / 94
          else:
              if stor1:
                  if 120 * stor1 / stor1 == 120:
                      return _tokenId, stor1, collectibleIndexToOwner[_tokenId], 120 * stor1 / 94
  revert

def purchase(uint256 _tokenId) payable: 
  if stor7[_tokenId]:
      require caller
      require call.value >= stor7[_tokenId]
      if not stor7[_tokenId]:
          require stor7[_tokenId] <= call.value
          if stor7[_tokenId] < stor2:
              if not stor7[_tokenId]:
                  stor7[_tokenId] = 0
              else:
                  require stor7[_tokenId]
                  require 200 * stor7[_tokenId] / stor7[_tokenId] == 200
                  stor7[_tokenId] = 200 * stor7[_tokenId] / 94
          else:
              if stor7[_tokenId] >= stor3:
                  if not stor7[_tokenId]:
                      stor7[_tokenId] = 0
                  else:
                      require stor7[_tokenId]
                      require 115 * stor7[_tokenId] / stor7[_tokenId] == 115
                      stor7[_tokenId] = 115 * stor7[_tokenId] / 94
              else:
                  if not stor7[_tokenId]:
                      stor7[_tokenId] = 0
                  else:
                      require stor7[_tokenId]
                      require 120 * stor7[_tokenId] / stor7[_tokenId] == 120
                      stor7[_tokenId] = 120 * stor7[_tokenId] / 94
          balanceOf[caller]++
          collectibleIndexToOwner[_tokenId] = caller
          if collectibleIndexToOwner[_tokenId]:
              balanceOf[stor4[_tokenId]]--
              collectibleIndexToApproved[_tokenId] = 0
          log Transfer(
                address from=collectibleIndexToOwner[_tokenId],
                address to=caller,
                uint256 value=_tokenId)
          log TokenSold(
                uint256 tokenId=_tokenId,
                uint256 oldPrice=stor7[_tokenId],
                uint256 newPrice=stor7[_tokenId],
                address prevOwner=collectibleIndexToOwner[_tokenId],
                address winner=caller)
          if collectibleIndexToOwner[_tokenId] == this.address:
              call caller with:
                 value call.value - stor7[_tokenId] wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
          else:
              if not collectibleIndexToOwner[_tokenId]:
                  call caller with:
                     value call.value - stor7[_tokenId] wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
              else:
                  call collectibleIndexToOwner[_tokenId] with:
                       gas 2300 wei
                  require ext_call.success
                  call caller with:
                     value call.value - stor7[_tokenId] wei
                       gas 2300 * is_zero(value) wei
      else:
          require stor7[_tokenId]
          require 94 * stor7[_tokenId] / stor7[_tokenId] == 94
          require stor7[_tokenId] <= call.value
          if stor7[_tokenId] < stor2:
              if not stor7[_tokenId]:
                  stor7[_tokenId] = 0
              else:
                  require stor7[_tokenId]
                  require 200 * stor7[_tokenId] / stor7[_tokenId] == 200
                  stor7[_tokenId] = 200 * stor7[_tokenId] / 94
          else:
              if stor7[_tokenId] >= stor3:
                  if not stor7[_tokenId]:
                      stor7[_tokenId] = 0
                  else:
                      require stor7[_tokenId]
                      require 115 * stor7[_tokenId] / stor7[_tokenId] == 115
                      stor7[_tokenId] = 115 * stor7[_tokenId] / 94
              else:
                  if not stor7[_tokenId]:
                      stor7[_tokenId] = 0
                  else:
                      require stor7[_tokenId]
                      require 120 * stor7[_tokenId] / stor7[_tokenId] == 120
                      stor7[_tokenId] = 120 * stor7[_tokenId] / 94
          balanceOf[caller]++
          collectibleIndexToOwner[_tokenId] = caller
          if collectibleIndexToOwner[_tokenId]:
              balanceOf[stor4[_tokenId]]--
              collectibleIndexToApproved[_tokenId] = 0
          log Transfer(
                address from=collectibleIndexToOwner[_tokenId],
                address to=caller,
                uint256 value=_tokenId)
          log TokenSold(
                uint256 tokenId=_tokenId,
                uint256 oldPrice=stor7[_tokenId],
                uint256 newPrice=stor7[_tokenId],
                address prevOwner=collectibleIndexToOwner[_tokenId],
                address winner=caller)
          if collectibleIndexToOwner[_tokenId] == this.address:
              call caller with:
                 value call.value - stor7[_tokenId] wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
          else:
              if not collectibleIndexToOwner[_tokenId]:
                  call caller with:
                     value call.value - stor7[_tokenId] wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
              else:
                  call collectibleIndexToOwner[_tokenId] with:
                     value 94 * stor7[_tokenId] / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  call caller with:
                     value call.value - stor7[_tokenId] wei
                       gas 2300 * is_zero(value) wei
  else:
      stor7[_tokenId] = stor1
      totalSupply++
      log Birth(
            uint256 tokenId=_tokenId,
            uint256 startPrice=stor1,
            uint256 totalSupply=totalSupply)
      require caller
      require call.value >= stor1
      if not stor1:
          require stor1 <= call.value
          if stor1 < stor2:
              if not stor1:
                  stor7[_tokenId] = 0
              else:
                  require stor1
                  require 200 * stor1 / stor1 == 200
                  stor7[_tokenId] = 200 * stor1 / 94
          else:
              if stor1 >= stor3:
                  if not stor1:
                      stor7[_tokenId] = 0
                  else:
                      require stor1
                      require 115 * stor1 / stor1 == 115
                      stor7[_tokenId] = 115 * stor1 / 94
              else:
                  if not stor1:
                      stor7[_tokenId] = 0
                  else:
                      require stor1
                      require 120 * stor1 / stor1 == 120
                      stor7[_tokenId] = 120 * stor1 / 94
          balanceOf[caller]++
          collectibleIndexToOwner[_tokenId] = caller
          if collectibleIndexToOwner[_tokenId]:
              balanceOf[stor4[_tokenId]]--
              collectibleIndexToApproved[_tokenId] = 0
          log Transfer(
                address from=collectibleIndexToOwner[_tokenId],
                address to=caller,
                uint256 value=_tokenId)
          log TokenSold(
                uint256 tokenId=_tokenId,
                uint256 oldPrice=stor1,
                uint256 newPrice=stor7[_tokenId],
                address prevOwner=collectibleIndexToOwner[_tokenId],
                address winner=caller)
          if collectibleIndexToOwner[_tokenId] == this.address:
              call caller with:
                 value call.value - stor1 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
          else:
              if not collectibleIndexToOwner[_tokenId]:
                  call caller with:
                     value call.value - stor1 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
              else:
                  call collectibleIndexToOwner[_tokenId] with:
                       gas 2300 wei
                  require ext_call.success
                  call caller with:
                     value call.value - stor1 wei
                       gas 2300 * is_zero(value) wei
      else:
          require stor1
          require 94 * stor1 / stor1 == 94
          require stor1 <= call.value
          if stor1 < stor2:
              if not stor1:
                  stor7[_tokenId] = 0
              else:
                  require stor1
                  require 200 * stor1 / stor1 == 200
                  stor7[_tokenId] = 200 * stor1 / 94
          else:
              if stor1 >= stor3:
                  if not stor1:
                      stor7[_tokenId] = 0
                  else:
                      require stor1
                      require 115 * stor1 / stor1 == 115
                      stor7[_tokenId] = 115 * stor1 / 94
              else:
                  if not stor1:
                      stor7[_tokenId] = 0
                  else:
                      require stor1
                      require 120 * stor1 / stor1 == 120
                      stor7[_tokenId] = 120 * stor1 / 94
          balanceOf[caller]++
          collectibleIndexToOwner[_tokenId] = caller
          if collectibleIndexToOwner[_tokenId]:
              balanceOf[stor4[_tokenId]]--
              collectibleIndexToApproved[_tokenId] = 0
          log Transfer(
                address from=collectibleIndexToOwner[_tokenId],
                address to=caller,
                uint256 value=_tokenId)
          log TokenSold(
                uint256 tokenId=_tokenId,
                uint256 oldPrice=stor1,
                uint256 newPrice=stor7[_tokenId],
                address prevOwner=collectibleIndexToOwner[_tokenId],
                address winner=caller)
          if collectibleIndexToOwner[_tokenId] == this.address:
              call caller with:
                 value call.value - stor1 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
          else:
              if not collectibleIndexToOwner[_tokenId]:
                  call caller with:
                     value call.value - stor1 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
              else:
                  call collectibleIndexToOwner[_tokenId] with:
                     value 94 * stor1 / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  call caller with:
                     value call.value - stor1 wei
                       gas 2300 * is_zero(value) wei


