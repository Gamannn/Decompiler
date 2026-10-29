# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  price is uint256 at storage 1
  stor2 is uint256 at storage 2
  messages is array of uint256 at storage 4
  messageCount is uint256 at storage 5
  ownerAccount is uint256 at storage 6
  storage_ is array of uint256 at storage 7
  stor8 is address at storage 8

def messageCount(): # not payable
  return messageCount

def price(): # not payable
  return price

def getMessages(uint256 _index): # not payable
  return messages[_index][0 len messages[_index].length]

def storage_(): # not payable
  return storage_[0 len storage_.length]

def ownerAccount(): # not payable
  return ownerAccount

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def ownerWithdraw(): # not payable
  require caller == stor8
  ownerAccount = 0
  call stor8 with:
     value ownerAccount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log stillKicking(uint256 amount=ownerAccount)

def buyMessage(string s) payable: 
  require call.value >= price
  require stor2 <= price
  if price <= 10^16:
      require ownerAccount + price - stor2 >= ownerAccount
      ownerAccount = ownerAccount + price - stor2
      if price > 10^16:
          call stor0 with:
             value stor2 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
  else:
      if price - stor2:
          require price - stor2
          require (50 * price) - (50 * stor2) / price - stor2 == 50
      require ownerAccount + ((50 * price) - (50 * stor2) / 100) >= ownerAccount
      ownerAccount += (50 * price) - (50 * stor2) / 100
      if price > 10^16:
          call stor0 with:
             value ((50 * price) - (50 * stor2) / 100) + stor2 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
  stor2 = price
  require 125 * price / 125 == price
  price = 125 * price / 100
  stor0 = caller
  storage_[] = Array(len=s.length, data=s[all])
  messages[stor5][] = Array(len=s.length, data=s[all])
  messageCount++


